"""Build the C1 Task B feature snapshot with verified join grains."""
from contextlib import ExitStack
import hashlib
import json
from math import cos, radians
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"audit"))
from common import RAW, WORK, polygons, save
from tables import db, query, stage

import numpy as np
import rasterio
from rasterio.windows import Window, from_bounds
from shapely.geometry import Point

OUT=WORK/"data/processed"
SOURCE=RAW/"groundwater/nwic/gwl_tel_6_hourly_upgw_up_2021_2025.csv"


def sql(name):
    return (HERE/f"{name}.sql").read_text(encoding="utf-8-sig")


def assert_key(table, keys):
    n, unique=db.execute(f"SELECT count(*),count(DISTINCT ({keys})) FROM {table}").fetchone()
    if n != unique:
        raise ValueError(f"{table} has {n-unique} repeated keys")
    return n


def buffered_samples(src, lat, lon, radius=250):
    """Return cell centres within the radius if the enclosing box fits in the tile."""
    dx,dy=radius/(111320*cos(radians(lat))),radius/111320
    b=src.bounds
    if not (b.left<=lon-dx and lon+dx<=b.right and b.bottom<=lat-dy and lat+dy<=b.top):
        return None
    bounds=from_bounds(lon-dx,lat-dy,lon+dx,lat+dy,src.transform)
    x,y=int(np.floor(bounds.col_off)),int(np.floor(bounds.row_off))
    w=Window(x,y,int(np.ceil(bounds.col_off+bounds.width))-x,int(np.ceil(bounds.row_off+bounds.height))-y)
    values=src.read(1,window=w,masked=True)
    tr=src.window_transform(w)
    yy,xx=np.indices(values.shape)
    east=(tr.c+tr.a*(xx+.5)-lon)*111320*cos(radians(lat))
    north=(tr.f+tr.e*(yy+.5)-lat)*111320
    mask=east**2+north**2<=radius**2
    valid=mask & ~np.ma.getmaskarray(values) & np.isfinite(values.data)
    if not mask.any() or valid.sum()/mask.sum()<.90:
        return None
    return values.data[valid],east[valid],north[valid]


def static_covariates():
    db.execute("""CREATE TEMP TABLE static(station_key VARCHAR,dem_m DOUBLE,slope_deg DOUBLE,
      built_fraction DOUBLE,crop_fraction DOUBLE,clay_raw DOUBLE,sand_raw DOUBLE,silt_raw DOUBLE,
      bulk_density_raw DOUBLE)""")
    with ExitStack() as stack:
        def opened(pattern):
            return [stack.enter_context(rasterio.open(p)) for p in sorted(RAW.glob(pattern))]
        dem,land=opened("dem/*.tif"),opened("landcover/*.tif")
        soils=[opened(f"hydrogeology/soilgrids/soilgrids_{var}_100-200cm*") for var in ("clay","sand","silt","bdod")]
        if any(src.crs.to_epsg()!=4326 for src in dem+land+[s for group in soils for s in group]):
            raise ValueError("Buffer sampler expects EPSG:4326 tiles")
        rows=[]
        for key,lat,lon in db.execute("SELECT station_key,lat,lon FROM stations").fetchall():
            def tile(group):
                return next((sample for src in group if (sample:=buffered_samples(src,lat,lon)) is not None),None)
            elev=tile(dem)
            z=slope=None
            if elev is not None:
                vals,e,n=elev
                z=float(np.mean(vals))
                if vals.size>=3:
                    a,b,_=np.linalg.lstsq(np.column_stack([e,n,np.ones_like(e)]), vals,rcond=None)[0]
                    slope=float(np.degrees(np.arctan(np.hypot(a,b))))
            cover=tile(land)
            fractions=(None,None) if cover is None else tuple(float(np.mean(cover[0]==k)) for k in (50,40))
            texture=[None if (result:=tile(group)) is None else float(np.mean(result[0])) for group in soils]
            rows.append((key,z,slope,*fractions,*texture))
        db.executemany("INSERT INTO static VALUES (?,?,?,?,?,?,?,?,?)",rows)
    assert_key("static","station_key")


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    _,rejects=stage(SOURCE,"telemetry")
    if rejects:
        raise ValueError(f"Telemetry rejected rows: {rejects}")
    areas,_=polygons()
    approved=[(d,a,s,lat,lon) for d,a,s,lat,lon in db.execute("""SELECT DISTINCT district,agency,station,lat,lon
              FROM telemetry WHERE lat IS NOT NULL AND lon IS NOT NULL AND station IS NOT NULL AND station<>''""").fetchall()
              if areas[d].covers(Point(lon,lat))]
    db.execute("CREATE TEMP TABLE approved(district VARCHAR,agency VARCHAR,station VARCHAR,lat DOUBLE,lon DOUBLE)")
    db.executemany("INSERT INTO approved VALUES (?,?,?,?,?)",approved)
    db.execute("""CREATE TEMP TABLE stations AS SELECT district,agency,station,lat,lon,
       sha256(to_json(struct_pack(d:=district,a:=agency,s:=station,y:=lat,x:=lon))) AS station_key FROM approved""")
    assert_key("stations","station_key")
    db.execute("CREATE TEMP TABLE monthly AS SELECT s.station_key,m.* FROM ("+sql("monthly")+
               ") m JOIN stations s USING(district,agency,station,lat,lon)")
    n_monthly=assert_key("monthly","station_key,period")
    db.execute("CREATE TEMP TABLE base_features AS "+sql("features"))
    base=assert_key("base_features","station_key,period")
    imd=RAW/"climate/imd/imd_rain_025_up_14_districts_monthly.csv"
    power=RAW/"climate/nasa_power_up_14_districts_2004_2025.csv"
    db.execute("CREATE TEMP TABLE climate AS "+sql("climate"),{"imd":str(imd),"power":str(power)})
    assert_key("climate","district,period")
    static_covariates()
    db.execute("""CREATE TEMP TABLE forecast AS
      SELECT f.*,s.lat,s.lon,c.* EXCLUDE(district,period),t.* EXCLUDE(station_key),
             c.period AS climate_period
      FROM base_features f JOIN stations s USING(station_key)
      LEFT JOIN climate c ON f.district=c.district AND c.period=f.period-INTERVAL '1 month'
      LEFT JOIN static t USING(station_key)""")
    n=assert_key("forecast","station_key,period")
    if n!=base or db.execute("""SELECT count(*) FROM forecast
        WHERE label_month<>period+INTERVAL '1 month' OR climate_period>=period OR drawdown_m IS NULL""").fetchone()[0]:
        raise ValueError("Forecast joins or date boundaries failed")
    for table in ("monthly","forecast"):
        output=(OUT/f"c1_upgw_{table}_v1.parquet").as_posix()
        db.execute(f"COPY (SELECT * FROM {table} ORDER BY station_key,period) TO ? (FORMAT PARQUET)",[output])
    save("task_b_etl.json",{"monthly":n_monthly,"forecast":n,"join_delta":n-base,"inputs":{
        p.name:hashlib.file_digest(p.open("rb"),"sha256").hexdigest() for p in (SOURCE,imd,power)},
        "slices":query("""SELECT year(label_month) AS label_year,district,count(*) AS cases,
        count(DISTINCT station_key) AS sites,count(dem_m) AS dem,count(crop_fraction) AS cover,
        count(clay_raw) AS soil,count(rain_1m) AS climate FROM forecast GROUP BY ALL ORDER BY 1,2""")})


if __name__=="__main__":
    main()

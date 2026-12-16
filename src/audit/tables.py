"""Audit C1 groundwater and climate exports with bounded DuckDB scans."""
from common import RAW, WORK, OUT, C1, polygons, save
import csv
from math import isfinite
import duckdb
from shapely.geometry import Point

db = duckdb.connect()
db.execute("SET memory_limit='768MB'; SET threads=2; SET preserve_insertion_order=false")
db.execute(f"SET temp_directory='{(WORK/'duckdb-temp').as_posix()}'")
OUT.mkdir(parents=True, exist_ok=True)
DISTRICTS = ", ".join(repr(d) for d in C1)


def query(sql, params=None):
    cursor = db.execute(sql, params or [])
    keys = [col[0] for col in cursor.description]
    return [{key: None if isinstance(val,float) and not isfinite(val) else val
             for key,val in zip(keys,row)} for row in cursor.fetchall()]


def header(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return next(csv.reader(handle))


def fields(path):
    columns = header(path)
    name = "Station Name" if "Station Name" in columns else "Station"
    measure = next(c for c in columns if c.startswith(("Ground Water Level", "Groundwater Level")) or "Rainfall (" in c)
    return columns, name, measure


def stage(path, table):
    cols, name, value = fields(path)
    rl = 'try_cast("RL_MSL" AS DOUBLE)' if 'RL_MSL' in cols else 'NULL::DOUBLE'
    wd = 'try_cast(well_depth AS DOUBLE)' if 'well_depth' in cols else 'NULL::DOUBLE'
    aq = '"Aquifer Type"' if 'Aquifer Type' in cols else 'NULL::VARCHAR'
    wt = '"Well Type"' if 'Well Type' in cols else 'NULL::VARCHAR'
    db.execute(f"""CREATE OR REPLACE TEMP TABLE {table} AS
    SELECT upper(trim(District)) district, upper(trim(Agency)) agency,
           regexp_replace(lower(trim("{name}")), '\\s+', ' ', 'g') station,
           CASE WHEN isfinite(try_cast(latitude AS DOUBLE)) THEN try_cast(latitude AS DOUBLE) END lat,
           CASE WHEN isfinite(try_cast(longitude AS DOUBLE)) THEN try_cast(longitude AS DOUBLE) END lon,
           try_strptime("Data Acquisition Time", ['%d-%m-%Y %H:%M:%S','%d-%m-%Y %H:%M']) ts,
           try_cast("{value}" AS DOUBLE) value, {rl} rl, {wd} well_depth, {aq} aquifer, {wt} well_type
    FROM read_csv(?, all_varchar=true, header=true, strict_mode=true, delim=',', quote='"', store_rejects=true)
    WHERE upper(trim(District)) IN ({DISTRICTS})""", [str(path)])
    rejected = query("SELECT count(DISTINCT line) AS rejected FROM reject_errors")[0]["rejected"]
    db.execute("DROP TABLE reject_errors; DROP TABLE reject_scans")
    return cols, rejected


def groundwater():
    areas, c1 = polygons()
    profiles, joins, tables = {}, {}, {}
    for i, path in enumerate(sorted((RAW / "groundwater/nwic").glob("*.csv"))):
        table = f"gw{i}"
        cols, rejected = stage(path, table)
        tables[path.name] = table
        stats = query(f"""SELECT count(*) AS records,
        count(DISTINCT (agency,district,station,lat,lon)) sites,
        min(ts) date_min,max(ts) date_max,
        count(*) FILTER(WHERE ts IS NULL) bad_time,
        count(*) FILTER(WHERE value IS NULL OR NOT isfinite(value)) invalid_value,
        count(*) FILTER(WHERE abs(value)>200) extreme_magnitude,
        count(*) FILTER(WHERE value<0) negative,
        count(*) FILTER(WHERE value=0) zero_values,
        count(rl) datum_present,count(well_depth) well_depth_present,
        count(aquifer) aquifer_present,count(well_type) well_type_present,
        count(*) FILTER(WHERE abs(value)>well_depth AND well_depth>0) exceeds_well_depth,
        min(value) FILTER(WHERE isfinite(value)) minimum,max(value) FILTER(WHERE isfinite(value)) maximum FROM {table}""")[0]
        sites = query(f"SELECT district,lat,lon,count(*) records FROM {table} GROUP BY ALL")
        outside = [s for s in sites if s["lat"] is not None and s["lon"] is not None
                   and not areas[s["district"]].covers(Point(s["lon"],s["lat"]))]
        stats.update(outside_district_rows=sum(s["records"] for s in outside),
                     outside_coordinate_groups=len(outside),
                     outside_c1_rows=sum(s["records"] for s in outside
                                        if not c1.covers(Point(s["lon"],s["lat"]))),
                     missing_coord_rows=sum(s["records"] for s in sites if s["lat"] is None or s["lon"] is None))
        db.execute(f"""CREATE OR REPLACE TEMP TABLE {table}_key AS SELECT agency,district,station,
        round(lat,4) lat,round(lon,4) lon,ts,count(*) copies,
        count(DISTINCT value) variants, min(value) value FROM {table}
        WHERE ts IS NOT NULL AND station IS NOT NULL AND station <> '' AND lat IS NOT NULL AND lon IS NOT NULL
        GROUP BY ALL""")
        stats.update(query(f"""SELECT coalesce(sum(copies-1),0) duplicate_rows,
        count(*) FILTER(WHERE variants>1) conflicting_keys,
        count(*) FILTER(WHERE variants=1 AND copies>1) repeated_equal_keys
        FROM {table}_key""")[0])
        stats.update(query(f"""WITH lagged AS (
        SELECT *,lag(value) OVER w prev,lag(ts) OVER w prior FROM {table}_key
        WHERE variants=1 AND isfinite(value)
        WINDOW w AS (PARTITION BY agency,district,station,lat,lon ORDER BY ts)
        ), runs AS (SELECT *,sum(CASE WHEN value=prev AND ts-prior=INTERVAL '6 hours'
        THEN 0 ELSE 1 END) OVER (PARTITION BY agency,district,station,lat,lon ORDER BY ts) run FROM lagged)
        SELECT (SELECT count(*) FROM runs WHERE abs(value-prev)>5 AND ts-prior=INTERVAL '6 hours') spikes_5m_6h,
        (SELECT count(*) FROM (SELECT count(*) n FROM runs GROUP BY agency,district,station,lat,lon,run HAVING n>=29)) flatlines_7d""")[0])
        profiles[path.name] = {"columns":cols,"rejected_source_rows":rejected,"total":stats,"districts":query(f"SELECT district,count(*) records FROM {table} GROUP BY district")}
        save("groundwater.json",profiles)
    pairs = [
        ("gwl_tel_6_hourly_upgw_up_2021_2025.csv", "ground_water_level_telemetry_6_hourly_uttar_pradesh_2025.csv"),
        ("gwl_tel_6_hourly_upgw_up_2021_2025.csv", "ground_water_level_telemetry_6_hourly_uttar_pradesh_2026.csv"),
        ("gwl_tel_6_hourly_cgwb_up_2021_2025.csv", "gwl_manual_quarterly_cgwb_up_2021_2025.csv"),
        ("gwl_tel_6_hourly_upgw_up_1991_2020.csv", "gwl_manual_quarterly_upgw_up_1991_2020.csv")]
    for a,b in pairs:
        left,right = tables[a]+"_key",tables[b]+"_key"
        keys = "agency,district,station,lat,lon"
        joins[a+" | "+b] = query(f"""WITH
        ls AS (SELECT DISTINCT {keys} FROM {left}), rs AS (SELECT DISTINCT {keys} FROM {right}),
        matched AS (SELECT l.value a,r.value b FROM {left} l JOIN {right} r USING ({keys},ts)
        WHERE l.variants=1 AND r.variants=1 AND isfinite(l.value) AND isfinite(r.value))
        SELECT (SELECT count(*) FROM ls) left_sites,(SELECT count(*) FROM rs) right_sites,
        (SELECT count(*) FROM ls JOIN rs USING ({keys})) shared_sites,count(*) matched_keys,
        count(*) FILTER(WHERE abs(a-b)<=0.01) same_sign_within_cm,
        count(*) FILTER(WHERE abs(a+b)<=0.01) opposite_sign_within_cm,
        median(a-b) median_signed_difference,median(abs(a+b)) median_opposite_sign_error FROM matched""")[0]
        # Match names that changed across releases only at unique, mutual nearby
        # coordinates in the same agency and district. This is a diagnostic, not a crosswalk.
        joins[a+" | "+b]["coordinate_diagnostic"] = query(f"""WITH
        l AS (SELECT DISTINCT {keys} FROM {left}), r AS (SELECT DISTINCT {keys} FROM {right}),
        candidates AS (
          SELECT l AS lhs,r AS rhs,count(*) OVER(PARTITION BY l) nl,count(*) OVER(PARTITION BY r) nr
          FROM l JOIN r ON l.agency=r.agency AND l.district=r.district
          AND pow((l.lat-r.lat)*111200,2)+pow((l.lon-r.lon)*96900,2)<=10000
        ), pairs AS (SELECT lhs,rhs FROM candidates WHERE nl=1 AND nr=1),
        matched AS (SELECT x.value a,y.value b FROM pairs
          JOIN {left} x ON (x.agency,x.district,x.station,x.lat,x.lon) =
            (lhs.agency,lhs.district,lhs.station,lhs.lat,lhs.lon)
          JOIN {right} y ON (y.agency,y.district,y.station,y.lat,y.lon,y.ts) =
            (rhs.agency,rhs.district,rhs.station,rhs.lat,rhs.lon,x.ts)
          WHERE x.variants=1 AND y.variants=1 AND isfinite(x.value) AND isfinite(y.value))
        SELECT (SELECT count(*) FROM pairs) mutual_sites,
        (SELECT count(*) FROM candidates WHERE nl>1 OR nr>1) ambiguous_candidate_pairs,
        count(*) matched_timestamps,count(*) FILTER(WHERE abs(a-b)<=.01) same_sign_within_cm,
        count(*) FILTER(WHERE abs(a+b)<=.01) opposite_sign_within_cm,
        median(abs(a-b)) median_absolute_difference FROM matched""")[0]
    save("groundwater_overlap.json",joins)


def climate():
    imd = RAW/"climate/imd/imd_rain_025_up_14_districts_monthly.csv"
    nasa = RAW/"climate/nasa_power_up_14_districts_2004_2025.csv"
    db.execute(f"""CREATE TEMP TABLE imd AS SELECT upper(district) district,make_date(year,month::INTEGER,1) period,
    rainfall_mm mm, valid_days=day(last_day(make_date(year,month::INTEGER,1))) complete
    FROM read_csv_auto(?) WHERE upper(district) IN ({DISTRICTS})""",[str(imd)])
    db.execute(f"""CREATE TEMP TABLE nasa AS SELECT upper(district) district,make_date(year,month::INTEGER,1) period,
    CASE WHEN PRECTOTCORR_mm_day>=0 THEN PRECTOTCORR_mm_day*day(last_day(make_date(year,month::INTEGER,1))) END mm
    FROM read_csv_auto(?) WHERE upper(district) IN ({DISTRICTS})""",[str(nasa)])
    for table in ("imd","nasa"):
        if query(f"SELECT count(*)-count(DISTINCT (district,period)) d FROM {table}")[0]["d"]:
            raise ValueError(f"Duplicate month in {table}")
    result = {"gridded":query("""SELECT district,count(*) union_months,count(i.mm) imd_months,count(n.mm) nasa_months,
        count(*) FILTER(WHERE i.complete AND i.mm>=0 AND n.mm IS NOT NULL) pairs,
        avg(n.mm-i.mm) FILTER(WHERE i.complete AND i.mm>=0) nasa_minus_imd_mm,
        corr(n.mm,i.mm) FILTER(WHERE i.complete AND i.mm>=0) correlation
        FROM imd i FULL JOIN nasa n USING (district,period) GROUP BY district ORDER BY district""")}
    for path in sorted((RAW/"climate/nwic").glob("*.csv")):
        cols, rejected = stage(path,"rain")
        interval = 24 if "daily" in path.name else 1
        # Multiple raw timestamps in one interval are ambiguous. Require exactly one valid reading per bin.
        result[path.name] = {"columns":cols,"rejected_source_rows":rejected,"raw":query("""SELECT district,count(*) records,min(ts) start,max(ts) finish,
        count(DISTINCT (agency,station,lat,lon,date_trunc('month',ts))) FILTER(WHERE ts IS NOT NULL) observed_gauge_months,
        count(*) FILTER(WHERE value<0) negatives,count(*) FILTER(WHERE value>500) extreme_positive,count(*) FILTER(WHERE value IS NULL) null_values
        FROM rain GROUP BY district"""), "comparison":query(f"""WITH bins AS (
        SELECT district,agency,station,lat,lon,time_bucket(INTERVAL '{interval} hour',ts) bin,
        min(value) value FROM rain WHERE ts IS NOT NULL AND lat IS NOT NULL AND lon IS NOT NULL
        GROUP BY ALL HAVING count(*)=1 AND min(value) BETWEEN 0 AND 500), months AS (
        SELECT district,station,agency,lat,lon,date_trunc('month',bin)::DATE period,sum(value) mm
        FROM bins GROUP BY ALL HAVING count(*)=day(last_day(period))*{24//interval}),
        districts AS (SELECT district,period,avg(mm) mm,count(*) gauges FROM months GROUP BY district,period)
        SELECT d.district,count(*) complete_months,sum(gauges) gauge_months,count(i.mm) FILTER(WHERE i.complete AND i.mm>=0) imd_pairs,
        avg(d.mm-i.mm) FILTER(WHERE i.complete AND i.mm>=0) nwic_minus_imd_mm,
        corr(d.mm,i.mm) FILTER(WHERE i.complete AND i.mm>=0) imd_correlation,
        count(n.mm) nasa_pairs,avg(d.mm-n.mm) nwic_minus_nasa_mm,corr(d.mm,n.mm) nasa_correlation
        FROM districts d LEFT JOIN imd i USING(district,period) LEFT JOIN nasa n USING(district,period)
        GROUP BY d.district ORDER BY d.district""")}
    save("climate.json",result)


if __name__ == "__main__":
    import sys
    ({"groundwater": groundwater, "climate": climate}[sys.argv[1]])()

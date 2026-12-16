"""Inventory raster grids and measure C1 coverage in equal-area coordinates."""
from common import RAW, WORK, polygons, save
from datetime import datetime
from pathlib import Path
import re
import numpy as np
import rasterio as rio
from rasterio.features import geometry_mask, shapes
from rasterio.windows import Window, from_bounds
from rasterio.warp import transform_geom
from shapely.geometry import Polygon, box, mapping, shape
from shapely import union_all

FRAMES = ("027A_05990_131313", "136D_06053_131313")
COHERENCE = 0.3
EA = "EPSG:6933"


def project(geom, source, target):
    return shape(transform_geom(source, target, mapping(geom)))


def audit_masks(folder, frame, aoi):
    files = {k: folder / f"{frame}.geo.{k}.tif" for k in ("vlos_eur","meancoh.12","meancoh.24","E","N","U")}
    from contextlib import ExitStack
    with ExitStack() as stack:
        layers = {k:stack.enter_context(rio.open(v)) for k,v in files.items()}
        ref = layers["vlos_eur"]
        if any(src.crs!=ref.crs or not src.transform.almost_equals(ref.transform, precision=1e-9) or src.shape!=ref.shape for src in layers.values()):
            raise ValueError(f"Native grids differ within {frame}")
        local = project(aoi, "EPSG:4326", ref.crs)
        footprint = Polygon([tuple(map(float, line.split())) for line in (folder / f"{frame}-poly.txt").read_text().splitlines() if line.strip()]).buffer(0)
        bound = from_bounds(*local.intersection(footprint).bounds, transform=ref.transform)
        c0,r0=max(0,int(np.floor(bound.col_off))),max(0,int(np.floor(bound.row_off)))
        c1,r1=min(ref.width,int(np.ceil(bound.col_off+bound.width))),min(ref.height,int(np.ceil(bound.row_off+bound.height)))
        out = {k:[] for k in ("valid_los","coherence12_valid","coherence24_valid","joint_quality")}
        ranges = {}
        for y in range(r0,r1,256):
            for x in range(c0,c1,256):
                window=Window(x,y,min(256,c1-x),min(256,r1-y))
                tr=ref.window_transform(window)
                inside=geometry_mask([mapping(local.intersection(footprint))],out_shape=(int(window.height),int(window.width)),
                                     transform=tr,invert=True,all_touched=True)
                arrays = {k: src.read(1,window=window,masked=True) for k,src in layers.items()}
                vals = {k: (~np.ma.getmaskarray(arr)) & np.isfinite(arr.data) for k,arr in arrays.items()}
                for k,arr in arrays.items():
                    good=arr.data[inside & vals[k]]
                    if good.size:
                        low,high=ranges.get(k,(float("inf"),-float("inf")))
                        ranges[k]=[min(low,float(good.min())),max(high,float(good.max()))]
                coh12=arrays["meancoh.12"].data
                coh24=arrays["meancoh.24"].data
                m12=vals["meancoh.12"] & (coh12>0) & (coh12<=255)
                m24=vals["meancoh.24"] & (coh24>0) & (coh24<=255)
                norm=sum(arrays[k].data**2 for k in ("E","N","U"))
                geo=vals["E"] & vals["N"] & vals["U"] & (np.abs(norm-1)<.08)
                for k,m in {"valid_los":vals["vlos_eur"],"coherence12_valid":m12,"coherence24_valid":m24,
                    "joint_quality":vals["vlos_eur"] & geo & m12 & m24 & (coh12>=255*COHERENCE) & (coh24>=255*COHERENCE)}.items():
                    mask=inside & m
                    if mask.any():
                        out[k].extend(shape(g) for g,v in shapes(mask.astype("uint8"),mask=mask,transform=tr))
        cleaned={k:project(union_all(v).intersection(local).intersection(footprint),ref.crs,EA) for k,v in out.items()}
        cleaned["footprint"]=project(footprint.intersection(local),ref.crs,EA)
        return cleaned,ranges


def gnss(start,end):
    out={}
    for name in ("DELH","DRDN","MAT4","IITK"):
        for frame in ("IGS20","IN"):
            p=RAW/f"gnss/{name}.{frame}.tenv3"
            with p.open() as f:
                cols=f.readline().split()
                data=[dict(zip(cols,line.split())) for line in f if line.strip()]
            days=[datetime.strptime(r["YYMMMDD"],"%y%b%d").date() for r in data]
            samples=[(d,float(r["u0(m)"])+float(r["____up(m)"])) for d,r in zip(days,data)]
            overlap=[(d,u) for d,u in samples if start<=d<=end]
            def slope(records):
                if len(records)<2 or records[-1][0]==records[0][0]:
                    return None
                t=np.array([(d-records[0][0]).days/365.25 for d,u in records])
                return float(np.polyfit(t,[u for d,u in records],1)[0]*1000)
            out[name+"."+frame]={"columns":cols,"n":len(days),"start":min(days),"end":max(days),
               "latitude":float(data[0]["_latitude(deg)"]),
               "longitude":(float(data[0]["_longitude(deg)"])+180)%360-180,
               "overlap_n":len(overlap),"overlap_span_days":(overlap[-1][0]-overlap[0][0]).days if overlap else 0,
               "whole_mm_y":slope(samples),"epoch_overlap_mm_y":slope(overlap)}
    return out


def main():
    areas, aoi=polygons()
    districts={k:project(v,"EPSG:4326",EA) for k,v in {"C1":aoi,**areas}.items()}
    def percentages(geom):
        return {k:100*v.intersection(geom).area/v.area for k,v in districts.items()}
    rasters={}
    for path in sorted(RAW.rglob("*.tif")):
        with rio.open(path) as src:
            rasters[path.relative_to(RAW).as_posix()]={"crs":str(src.crs),"res":src.res,
                "nodata":str(src.nodata),"shape":src.shape,"bounds":list(src.bounds),
                "type":src.dtypes,"unit":src.units,"mask_flags":[[f.name for f in flags] for flags in src.mask_flag_enums]}
    save("rasters.json",rasters)
    evidence={"coverage":{},"coherence_threshold":COHERENCE}
    footprint={}
    quality={}
    times=[]
    for frame in FRAMES:
        folder=RAW/"insar/licsar"/frame
        masks,ranges=audit_masks(folder,frame,aoi)
        dates=sorted(datetime.strptime(s,"%Y%m%d").date() for s in (folder/"epochs.txt").read_text().split() if re.fullmatch(r"20\d{6}",s))
        times.append((min(dates),max(dates)))
        footprint[frame]=masks["footprint"]
        quality[frame]=masks["joint_quality"]
        evidence["coverage"][frame]={"percent":{k:percentages(v) for k,v in masks.items()},
          "value_ranges":ranges,"epoch_index":[min(dates),max(dates)],"epoch_count":len(set(dates))}
        save("spatial.json",evidence)
    a,b=FRAMES
    evidence["both_footprints_pct"]=percentages(footprint[a].intersection(footprint[b]))
    evidence["both_joint_quality_pct"]=percentages(quality[a].intersection(quality[b]))
    for family in ("dem","landcover"):
        tiles=[box(*v["bounds"]) for k,v in rasters.items() if k.startswith(family+"/") and v["crs"]=="EPSG:4326"]
        evidence[family+"_tile_pct"]=percentages(project(union_all(tiles),"EPSG:4326",EA))
    evidence["east_of_78_pct"]=percentages(project(box(78,0,90,45),"EPSG:4326",EA))
    evidence["north_of_31_pct"]=percentages(project(box(60,31,90,45),"EPSG:4326",EA))
    start,end=max(t[0] for t in times),min(t[1] for t in times)
    evidence["shared_frame_epoch_range"]=[start,end]
    evidence["gnss"]=gnss(start,end)
    save("spatial.json",evidence)


if __name__=="__main__":
    main()

"""Capture source catalog metadata without expanding large source files."""
from common import RAW, C1, save
import csv
import json
import pyarrow.parquet as pq


def main():
    inventory={}
    for path in sorted(RAW.rglob("*")):
        if not path.is_file():
            continue
        info={"bytes":path.stat().st_size}
        if path.suffix==".csv":
            with path.open(encoding="utf-8-sig",newline="") as handle:
                info["columns"]=next(csv.reader(handle))
        elif path.suffix==".parquet":
            parquet=pq.ParquetFile(path)
            info.update(rows=parquet.metadata.num_rows, schema=str(parquet.schema_arrow),
                        geo=json.loads(parquet.metadata.metadata[b"geo"]))
            keys=["state_lgd","district","dist_lgd","block_lgd"]
            counts={d:0 for d in C1}
            seen=set()
            dups=0
            for batch in parquet.iter_batches(batch_size=256,columns=keys):
                for row in batch.to_pylist():
                    district=row["district"].strip().upper()
                    if row["state_lgd"]==9 and district in counts:
                        counts[district]+=1
                        key=row["block_lgd"]
                        dups+=key in seen
                        seen.add(key)
            info.update(c1_rows=counts,repeated_block_codes=dups)
        elif path.suffix==".geojson" and path.stat().st_size<34_000_000:
            data=json.loads(path.read_text(encoding="utf-8-sig"))
            info.update(crs=data.get("crs","RFC 7946 lon/lat if compliant"),
                        features=len(data["features"]),
                        properties=sorted({k for f in data["features"] for k in f["properties"]}))
        elif path.suffix==".grd":
            # Size-derived grid dimensions are consistent with the IMD 135 x 129
            # 0.25-degree daily float32 product. Do not assume undocumented byte order.
            info["candidate_daily_planes_135x129_float32"],info["remainder_bytes"]=divmod(info["bytes"],135*129*4)
        inventory[path.relative_to(RAW).as_posix()]=info
    save("inventory.json",inventory)


if __name__=="__main__":
    main()

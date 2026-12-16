"""Render audit figures from logged metrics."""
from common import OUT, WORK
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    folder=WORK/"figures"
    folder.mkdir(exist_ok=True)
    spatial=json.loads((OUT/"spatial.json").read_text())
    climate=json.loads((OUT/"climate.json").read_text())
    groundwater=json.loads((OUT/"groundwater.json").read_text())
    panels=[
        ("Coverage as % of all C1", ["Ascending footprint","Descending footprint","Both footprints","Both pass screen"],
         [*(v["percent"]["footprint"]["C1"] for v in spatial["coverage"].values()),
          spatial["both_footprints_pct"]["C1"],spatial["both_joint_quality_pct"]["C1"]],"%"),
        ("POWER minus IMD monthly rainfall", [r["district"].title() for r in climate["gridded"]],
         [r["nasa_minus_imd_mm"] for r in climate["gridded"]],"mm/month"),
        ("Main UPGW export, C1 district labels",
         [r["district"].title() for r in groundwater["gwl_tel_6_hourly_upgw_up_2021_2025.csv"]["districts"]],
         [r["records"] for r in groundwater["gwl_tel_6_hourly_upgw_up_2021_2025.csv"]["districts"]],"records"),
    ]
    for i,(title,labels,values,unit) in enumerate(panels,1):
        fig,ax=plt.subplots(figsize=(7,3.7),layout="constrained")
        bars=ax.barh(labels,values,color="#22695d")
        ax.invert_yaxis()
        ax.set(xlabel=unit,title=title)
        ax.set_xlim(0,max(values)*1.22)
        ax.bar_label(bars,fmt="%.2f" if unit!="records" else "%.0f",padding=5)
        fig.savefig(folder/f"phase1_{i}.png",dpi=130)
        plt.close(fig)


if __name__=="__main__":
    main()

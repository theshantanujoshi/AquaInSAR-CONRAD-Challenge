"""Chronological evaluation of C1 same-well drawdown, including unseen sites."""
import os
os.environ.update(TMP=r"D:\temp", TEMP=r"D:\temp",
                  MPLCONFIGDIR=r"D:\AquaInSAR-work\matplotlib", OMP_NUM_THREADS="2")
from hashlib import sha256
import json
from pathlib import Path
from itertools import product

import joblib
import lightgbm as lgb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
import xgboost as xgb
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

WORK=Path("D:/AquaInSAR-work")
OUT=WORK/"models"
INPUT=WORK/"data/processed/c1_upgw_forecast_v1.parquet"
GWD=["depth_m","delta_1m","delta_3m","delta_6m","delta_12m","seasonal_naive",
     "trend_m_month","pre_post_drawdown","recharge_recovery","valid_days","spike_count","flat_count"]
STATIC=["dem_m","slope_deg","built_fraction","crop_fraction","clay_raw","sand_raw","silt_raw","bulk_density_raw"]
CLIMATE=["rain_1m","rain_3m","rain_6m","rain_12m","transpiration_1m","soil_1m","temp_1m",
         *[f"p_minus_transpiration_{n}m" for n in (1,3,6,12)]]
CALENDAR=["season_sin","season_cos"]
GROUPS={"groundwater":GWD+CALENDAR,"static":STATIC+CALENDAR,"climate":CLIMATE+CALENDAR,
        "multimodal":GWD+STATIC+CLIMATE+CALENDAR}
GRID={"ridge":[.1,1,10,100],"lightgbm":list(product([7,15],[20,40])),
      "xgboost":list(product([2,4],[100,200]))}


def model(family,param):
    if family=="ridge":
        return make_pipeline(SimpleImputer(strategy="median",add_indicator=True),
                             StandardScaler(),Ridge(alpha=param))
    if family=="lightgbm":
        leaves,children=param
        return lgb.LGBMRegressor(objective="regression_l1",n_estimators=160,learning_rate=.05,
                                 num_leaves=leaves,min_child_samples=children,n_jobs=2,
                                 random_state=17,verbosity=-1)
    depth,trees=param
    return xgb.XGBRegressor(objective="reg:absoluteerror",n_estimators=trees,max_depth=depth,
                            learning_rate=.05,tree_method="hist",n_jobs=2,random_state=17)


def metrics(actual,prediction):
    err=prediction-actual
    return {"n":len(actual),"mae":float(mean_absolute_error(actual,prediction)),
            "rmse":float(np.sqrt(mean_squared_error(actual,prediction))),"r2":float(r2_score(actual,prediction)),
            "bias_m":float(np.mean(err))}


def validate(data,features,family,param):
    scores=[]
    for year in (2023,2024):
        train=data[data.year<year]
        valid=data[data.year==year]
        assert train.label_month.max()<valid.label_month.min()
        fit=model(family,param).fit(train[features],train.drawdown_m)
        scores.append(mean_absolute_error(valid.drawdown_m,fit.predict(valid[features])))
    return list(map(float,scores))


def moran(points):
    # Collapse repeated forecasts to one mean signed residual per monitoring site.
    xyz=points[["lon","lat"]].to_numpy()*np.array([96.9,111.2])
    dist=((xyz[:,None,:]-xyz[None,:,:])**2).sum(axis=2)
    np.fill_diagonal(dist,np.inf)
    k=min(6,len(points)-1)
    if k<1:
        return None
    neighbors=np.argsort(dist,axis=1)[:,:k]
    v=points.residual.to_numpy()
    v=v-v.mean()
    denom=np.dot(v,v)
    if denom==0:
        return None
    def statistic(x):
        return float(np.sum(x[:,None]*x[neighbors])/denom/k)
    actual=statistic(v)
    random=np.random.default_rng(17)
    null=np.array([statistic(random.permutation(v)) for _ in range(999)])
    expected=-1/(len(v)-1)
    return {"sites":len(v),"neighbors":k,"observed":actual,"null_expected":expected,
            "permutation_p":float((1+np.sum(abs(null-expected)>=abs(actual-expected)))/1000)}


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    figures=WORK/"figures"
    figures.mkdir(exist_ok=True)
    data=pd.read_parquet(INPUT)
    data["year"]=pd.to_datetime(data.label_month).dt.year
    data["location_group"]=[f"{y:.4f},{x:.4f}" for y,x in zip(data.lat,data.lon)]
    data["unseen"]=data.location_group.map(lambda key:int(sha256(key.encode()).hexdigest()[:8],16)%5==0)
    development=data.loc[(data.year<=2024)&~data.unseen].copy()
    holdout=data.loc[data.year==2025].copy()
    known=set(development.station_key)
    holdout["split"]=np.select([holdout.unseen,holdout.station_key.isin(known)],
                               ["unseen","seen"],default="new_key")
    assert development.label_month.max()<holdout.label_month.min()
    assert not set(holdout.loc[holdout.split=="unseen","station_key"])&known
    assert not set(data.loc[data.unseen,"location_group"]) & set(development.location_group)
    candidates=[]
    for modality,features in GROUPS.items():
        for family,params in GRID.items():
            for p in params:
                folds=validate(development,features,family,p)
                candidates.append({"family":family,"modality":modality,"param":p,
                                   "val_2023":folds[0],"val_2024":folds[1],"val_mae":sum(folds)/2})
    ranked=sorted(candidates,key=lambda r:r["val_mae"])
    champion=ranked[0]
    tree=next(r for r in ranked if r["family"]!="ridge")
    ablations={name:next(r for r in ranked if r["modality"]==name) for name in GROUPS}
    best_by_family={name:next(r for r in ranked if r["family"]==name) for name in GRID}
    def refit(spec):
        features=GROUPS[spec["modality"]]
        return features,model(spec["family"],spec["param"]).fit(development[features],development.drawdown_m)
    features,fit=refit(champion)
    holdout["prediction"]=fit.predict(holdout[features])
    holdout["carry_forward"]=0.
    holdout["seasonal_or_zero"]=holdout.seasonal_naive.fillna(0)
    holdout["residual"]=holdout.drawdown_m-holdout.prediction
    diagnostics={}
    # Compare all models on exactly the same evaluation records.
    for name,spec in {**ablations,**best_by_family}.items():
        cols,m=refit(spec)
        diagnostics[name]={**spec,"holdout":metrics(holdout.drawdown_m,m.predict(holdout[cols]))}
    report={"input":str(INPUT),"forecast_rows":len(data),"development":len(development),
      "validation_candidates":ranked,"selected":champion,"ablations_and_families":diagnostics,
      "calibration":{},"holdout":{},"holdout_by_district":{}}
    for name,rows in [("all",holdout),*holdout.groupby("split")]:
        report["holdout"][name]={key:metrics(rows.drawdown_m,rows[key])
                         for key in ("prediction","carry_forward","seasonal_or_zero")}
        report["holdout"][name]["seasonal_available"]=int(rows.seasonal_naive.notna().sum())
    for district,rows in holdout.groupby("district"):
        report["holdout_by_district"][district]={key:metrics(rows.drawdown_m,rows[key])
                         for key in ("prediction","carry_forward","seasonal_or_zero")}
    # Diagnostic calibration of predicted magnitude on final holdout. It does not refit predictions.
    slope,intercept=np.polyfit(holdout.prediction,holdout.drawdown_m,1)
    cal=data[data.year==2024]
    cal_fit=model(champion["family"],champion["param"]).fit(
        development.loc[development.year<2024,features],development.loc[development.year<2024,"drawdown_m"])
    radius=float(np.quantile(abs(cal.drawdown_m-cal_fit.predict(cal[features])),.9,method="higher"))
    report["calibration"]={"slope":float(slope),"intercept_m":float(intercept),
        "diagnostic_90pct_radius_m":radius,"coverage_2025":float((abs(holdout.residual)<=radius).mean()),
        "calibration_n":len(cal)}
    report["largest_absolute_target_m"]=float(abs(holdout.drawdown_m).max())
    report["holdout_count_absolute_target_over_10m"]=int((abs(holdout.drawdown_m)>10).sum())
    points=holdout.groupby("station_key",as_index=False).agg({"lon":"first","lat":"first","residual":"mean"})
    report["moran"]=moran(points)
    features_tree,fit_tree=refit(tree)
    tree_x=holdout[features_tree].sample(n=min(400,len(holdout)),random_state=17)
    values=shap.TreeExplainer(fit_tree)(tree_x)
    report["shap"]={"model":tree,"n":len(tree_x),"mean_abs":dict(zip(features_tree,np.mean(np.abs(values.values),axis=0).tolist()))}
    joblib.dump({"model":fit,"features":features,"target":"next month median minus current month median",
                 "sign":"provisional signed-depth convention, depth = -source value"}, OUT/"c1_drawdown_v1.joblib")
    holdout.to_parquet(OUT/"c1_drawdown_holdout_v1.parquet",index=False)
    (OUT/"c1_drawdown_v1.json").write_text(json.dumps(report,indent=2,allow_nan=False),encoding="utf-8")
    f,ax=plt.subplots(figsize=(6,5),layout="constrained")
    extent=float(np.quantile(abs(points.residual),.95))
    scat=ax.scatter(points.lon,points.lat,c=points.residual,cmap="RdBu_r",vmin=-extent,vmax=extent,s=16)
    ax.set(xlabel="Longitude",ylabel="Latitude",title="2025 mean residual by well")
    f.colorbar(scat,ax=ax,label="Observed minus estimated drawdown (m)")
    f.savefig(figures/"task_b_residuals.png",dpi=150)
    plt.close(f)
    f,ax=plt.subplots(figsize=(6,4),layout="constrained")
    results=report["holdout"]["all"]
    bars=ax.bar(["Selected model","Carry-forward","Seasonal or zero"],
                [results[key]["mae"] for key in ("prediction","carry_forward","seasonal_or_zero")],
                color=["#246959","#829087","#829087"])
    ax.bar_label(bars,fmt="%.3f",padding=4)
    ax.set(title="2025 holdout error on identical well-months",ylabel="Mean absolute error (m)")
    ax.set_ylim(0, max(b.get_height() for b in bars)*1.18)
    f.savefig(figures/"task_b_holdout.png",dpi=150)
    plt.close(f)
    top=sorted(report["shap"]["mean_abs"].items(),key=lambda kv:kv[1])[-10:]
    f,ax=plt.subplots(figsize=(7,4),layout="constrained")
    ax.barh([k for k,v in top],[v for k,v in top],color="#246959")
    ax.set(xlabel="Mean absolute SHAP value (m)",title="Best validated tree model")
    f.savefig(figures/"task_b_shap.png",dpi=150)
    plt.close(f)
    print(json.dumps({"selected":champion,"holdout":report["holdout"],"moran":report["moran"]},indent=2))


if __name__=="__main__":
    main()

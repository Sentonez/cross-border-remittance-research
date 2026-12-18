
import os, zipfile, json, time, sys
import numpy as np, pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.utils.class_weight import compute_sample_weight
from sklearn.metrics import roc_curve, roc_auc_score, average_precision_score, precision_score, recall_score, f1_score, confusion_matrix

ROOT=os.environ.get("ELLIPTIC_DATA_DIR","/mnt/data/research_inputs")
MODEL_NAME=sys.argv[1]
cols=["txId","time_step"]+[f"f{i}" for i in range(165)]
with zipfile.ZipFile(os.path.join(ROOT,"elliptic_txs_features.zip")) as z:
    with z.open("elliptic_txs_features.csv") as f:
        feat=pd.read_csv(f,header=None,names=cols)
feat["txId"]=feat.txId.astype("int64")
classes=pd.read_csv(os.path.join(ROOT,"elliptic_txs_classes.csv"))
classes["txId"]=classes.txId.astype("int64")
df=feat.merge(classes,on="txId",how="inner",validate="one_to_one")
df=df[df["class"].astype(str).isin(["1","2"])].copy()
df["y"]=(df["class"].astype(str)=="1").astype(int)
fcols=["time_step"]+[f"f{i}" for i in range(165)]
tr=df[df.time_step.between(1,29)]; va=df[df.time_step.between(30,39)]; te=df[df.time_step.between(40,49)]
Xtr=tr[fcols].astype("float32"); ytr=tr.y.to_numpy()
Xva=va[fcols].astype("float32"); yva=va.y.to_numpy()
Xte=te[fcols].astype("float32"); yte=te.y.to_numpy()
rows=[]
for seed in [42,43,44]:
    if MODEL_NAME=="Logistic Regression":
        model=Pipeline([("imputer",SimpleImputer(strategy="median")),("scaler",StandardScaler()),
            ("model",LogisticRegression(max_iter=1500,class_weight="balanced",solver="lbfgs",C=1.0,random_state=seed))])
        kwargs={}
    elif MODEL_NAME=="Random Forest":
        model=Pipeline([("imputer",SimpleImputer(strategy="median")),
            ("model",RandomForestClassifier(n_estimators=250,max_features="sqrt",min_samples_leaf=2,
             class_weight="balanced_subsample",n_jobs=-1,random_state=seed))])
        kwargs={}
    elif MODEL_NAME=="HistGradientBoosting":
        model=Pipeline([("imputer",SimpleImputer(strategy="median")),
            ("model",HistGradientBoostingClassifier(max_iter=250,learning_rate=0.08,max_leaf_nodes=31,
             l2_regularization=1.0,early_stopping=True,validation_fraction=0.1,n_iter_no_change=20,
             random_state=seed))])
        kwargs={"model__sample_weight":compute_sample_weight("balanced",ytr)}
    else: raise ValueError(MODEL_NAME)
    t=time.time(); model.fit(Xtr,ytr,**kwargs)
    vs=model.predict_proba(Xva)[:,1]; fpr,tpr,thr=roc_curve(yva,vs)
    elig=np.where(fpr<=0.05)[0]; bi=elig[np.argmax(tpr[elig])]
    threshold=float(thr[bi])
    ts=model.predict_proba(Xte)[:,1]; pred=(ts>=threshold).astype(int)
    tn,fp,fn,tp=confusion_matrix(yte,pred,labels=[0,1]).ravel()
    row={"model":MODEL_NAME,"seed":seed,"best_threshold":threshold,"validation_fpr":float(fpr[bi]),
         "validation_recall":float(tpr[bi]),"test_precision":float(precision_score(yte,pred,zero_division=0)),
         "test_recall":float(recall_score(yte,pred,zero_division=0)),"test_f1":float(f1_score(yte,pred,zero_division=0)),
         "test_roc_auc":float(roc_auc_score(yte,ts)),"test_pr_auc":float(average_precision_score(yte,ts)),
         "test_fpr":float(fp/(fp+tn)),"tn":int(tn),"fp":int(fp),"fn":int(fn),"tp":int(tp),
         "fit_seconds":round(time.time()-t,2)}
    rows.append(row); print(json.dumps(row),flush=True)
outdir="/mnt/data/matched-model-step11"; os.makedirs(outdir,exist_ok=True)
pd.DataFrame(rows).to_csv(os.path.join(outdir,MODEL_NAME.lower().replace(" ","_")+"_three_seed_metrics.csv"),index=False)

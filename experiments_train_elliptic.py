import os, zipfile, json, time, warnings
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import (roc_curve, roc_auc_score, average_precision_score,
                             precision_score, recall_score, f1_score, confusion_matrix)
from sklearn.utils.class_weight import compute_sample_weight
import joblib

BASE='/mnt/data/remittance-research'
RESULTS=os.path.join(BASE,'results'); MODELS=os.path.join(BASE,'models')
os.makedirs(RESULTS,exist_ok=True); os.makedirs(MODELS,exist_ok=True)
features_zip='/mnt/data/elliptic_txs_features.zip'
classes_csv='/mnt/data/elliptic_txs_classes.csv'
cols=['txId','time_step']+[f'f{i}' for i in range(165)]
print('Loading feature matrix...', flush=True)
t0=time.time()
with zipfile.ZipFile(features_zip) as z:
    with z.open(z.namelist()[0]) as f:
        Xdf=pd.read_csv(f,header=None,names=cols)
classes=pd.read_csv(classes_csv,dtype={'txId':str})
Xdf['txId']=Xdf['txId'].astype(str)
df=Xdf.merge(classes,on='txId',how='inner',validate='one_to_one')
print('Loaded',df.shape,'in',round(time.time()-t0,1),'sec',flush=True)
# The Elliptic labels are 1=illicit, 2=licit, unknown excluded from supervised fitting/evaluation.
df=df[df['class'].isin(['1','2'])].copy()
df['y']=(df['class']=='1').astype(int)
feature_cols=['time_step']+[f'f{i}' for i in range(165)]
# Proposed chronological split: train 1-29, validation 30-39, test 40-49.
train=df[df.time_step.between(1,29)]
valid=df[df.time_step.between(30,39)]
test=df[df.time_step.between(40,49)]
X_train=train[feature_cols].astype('float32'); y_train=train.y.to_numpy()
X_val=valid[feature_cols].astype('float32'); y_val=valid.y.to_numpy()
X_test=test[feature_cols].astype('float32'); y_test=test.y.to_numpy()
print('Splits:', {k:{'n':len(v),'illicit':int(v.y.sum()),'licit':int((v.y==0).sum())} for k,v in [('train',train),('validation',valid),('test',test)]},flush=True)

models={
 'Logistic Regression': Pipeline([
   ('imputer',SimpleImputer(strategy='median')),
   ('scaler',StandardScaler()),
   ('model',LogisticRegression(max_iter=1500,class_weight='balanced',solver='lbfgs',C=1.0,random_state=42))
 ]),
 'Random Forest': Pipeline([
   ('imputer',SimpleImputer(strategy='median')),
   ('model',RandomForestClassifier(n_estimators=250,max_features='sqrt',min_samples_leaf=2,
        class_weight='balanced_subsample',n_jobs=-1,random_state=42))
 ]),
 'HistGradientBoosting': Pipeline([
   ('imputer',SimpleImputer(strategy='median')),
   ('model',HistGradientBoostingClassifier(max_iter=250,learning_rate=0.08,max_leaf_nodes=31,
        l2_regularization=1.0,early_stopping=True,validation_fraction=0.1,n_iter_no_change=20,
        random_state=42))
 ])
}
rows=[]
for name,model in models.items():
    print('\nTraining',name,flush=True); start=time.time()
    fit_kwargs={}
    if name=='HistGradientBoosting':
        fit_kwargs['model__sample_weight']=compute_sample_weight('balanced',y_train)
    model.fit(X_train,y_train,**fit_kwargs)
    val_score=model.predict_proba(X_val)[:,1]
    fpr,tpr,thresholds=roc_curve(y_val,val_score)
    eligible=np.where(fpr<=0.05)[0]
    # Highest validation recall subject to the predeclared 5% FPR ceiling.
    best_idx=eligible[np.argmax(tpr[eligible])] if len(eligible) else 0
    threshold=float(thresholds[best_idx])
    test_score=model.predict_proba(X_test)[:,1]
    pred=(test_score>=threshold).astype(int)
    tn,fp,fn,tp=confusion_matrix(y_test,pred,labels=[0,1]).ravel()
    row={
      'model':name,'threshold_selected_on_validation':threshold,
      'validation_fpr_at_threshold':float(fpr[best_idx]),
      'validation_recall_at_threshold':float(tpr[best_idx]),
      'test_n':int(len(y_test)),'test_illicit':int(y_test.sum()),'test_licit':int((y_test==0).sum()),
      'test_precision':float(precision_score(y_test,pred,zero_division=0)),
      'test_recall':float(recall_score(y_test,pred,zero_division=0)),
      'test_f1':float(f1_score(y_test,pred,zero_division=0)),
      'test_roc_auc':float(roc_auc_score(y_test,test_score)),
      'test_pr_auc_average_precision':float(average_precision_score(y_test,test_score)),
      'test_fpr':float(fp/(fp+tn)) if fp+tn else 0.0,
      'tn':int(tn),'fp':int(fp),'fn':int(fn),'tp':int(tp),
      'fit_seconds':round(time.time()-start,2)
    }
    rows.append(row)
    safe=name.lower().replace(' ','_')
    joblib.dump(model,os.path.join(MODELS,f'elliptic_{safe}.joblib'))
    print(json.dumps(row,indent=2),flush=True)

out=pd.DataFrame(rows)
out.to_csv(os.path.join(RESULTS,'elliptic_baseline_test_metrics.csv'),index=False)
metadata={
 'dataset':'Elliptic Bitcoin transaction graph dataset',
 'source_files':['elliptic_txs_features.csv','elliptic_txs_classes.csv','elliptic_txs_edgelist.csv'],
 'feature_rows':203769,'feature_columns_including_id_and_timestep':167,
 'edge_rows':234355,'label_counts':{'unknown':157205,'licit_class_2':42019,'illicit_class_1':4545},
 'split':'chronological: train time steps 1-29; validation 30-39; test 40-49',
 'unknown_labels':'excluded from supervised training and evaluation',
 'features':'time_step plus 165 provided transaction features; transaction ID excluded',
 'threshold_rule':'select threshold on validation set for maximum recall subject to FPR <= 0.05',
 'random_state':42,
 'warning':'One fixed chronological split and one model seed; exploratory baseline results, not multi-seed inferential evidence. Dataset is Bitcoin transaction graph data, not fiat remittance data.'
}
with open(os.path.join(RESULTS,'elliptic_baseline_experiment_metadata.json'),'w') as f: json.dump(metadata,f,indent=2)
print('\nSaved metrics to',os.path.join(RESULTS,'elliptic_baseline_test_metrics.csv'),flush=True)

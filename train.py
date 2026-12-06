import argparse, json, time
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import f1_score, recall_score, roc_auc_score, precision_score
from sklearn.model_selection import train_test_split

ROOT=Path(__file__).resolve().parent

def aggregate(updates, sizes, method):
    u=np.asarray(updates)
    if method=='FedAvg': return np.average(u,axis=0,weights=sizes)
    if method=='Mean': return u.mean(axis=0)
    if method=='Median': return np.median(u,axis=0)
    if method=='Trimmed mean': return np.sort(u,axis=0)[1:-1].mean(axis=0)
    if method=='Clipped mean':
        norms=np.linalg.norm(u,axis=1); cap=np.median(norms)
        return (u*np.minimum(1,cap/np.maximum(norms,1e-12))[:,None]).mean(axis=0)
    raise ValueError(method)

def run(data, rounds, seeds, limit=0, output=None):
    start=time.time(); out=Path(output or ROOT/'results'); out.mkdir(parents=True,exist_ok=True)
    a,b=[pd.read_csv(Path(data)/f'UNSW_NB15_{s}-set.csv') for s in ['training','testing']]
    if limit: a=a.sample(min(limit,len(a)),random_state=42); b=b.sample(min(limit,len(b)),random_state=43)
    y=a.label.to_numpy(); z=b.label.to_numpy(); categories=b.attack_cat.fillna('Unknown').to_numpy()
    a=a.drop(columns=['id','label','attack_cat'],errors='ignore'); b=b[a.columns]
    cat=list(a.select_dtypes(exclude='number').columns); num=list(a.select_dtypes(include='number').columns)
    pre=ColumnTransformer([('num',make_pipeline(SimpleImputer(strategy='median'),StandardScaler()),num),('cat',make_pipeline(SimpleImputer(strategy='most_frequent'),OneHotEncoder(handle_unknown='ignore')),cat)])
    X=pre.fit_transform(a); T=pre.transform(b)
    rows=[]; clients=[]; cats=[]
    for seed in seeds:
        rng=np.random.default_rng(seed)
        def init():
            m=SGDClassifier(loss='log_loss',random_state=seed,learning_rate='constant',eta0=.001,shuffle=False)
            m.partial_fit(X[:2],y[:2],classes=[0,1]); m.coef_[:]=0; m.intercept_[:]=0; return m
        def weights(m): return np.r_[m.coef_.ravel(),m.intercept_]
        def assign(m,w): m.coef_=w[:-1].reshape(1,-1).copy(); m.intercept_=w[-1:].copy()
        def score(m,partition,attack,n,method,r,traffic):
            p=m.predict(T); row=dict(seed=seed,partition=partition,attack=attack,malicious=n,method=method,round=r,macro_f1=f1_score(z,p,average='macro'),attack_recall=recall_score(z,p),precision=precision_score(z,p,zero_division=0),roc_auc=roc_auc_score(z,m.predict_proba(T)[:,1]),false_positive_rate=float(p[z==0].mean()),communication_bytes=traffic)
            rows.append(row)
            if r==rounds:
                for c in sorted(set(categories[z==1])):
                    mask=(categories==c)&(z==1); cats.append(dict(seed=seed,partition=partition,attack=attack,malicious=n,method=method,category=c,records=int(mask.sum()),recall=float(p[mask].mean())))
        m=init()
        for r in range(1,rounds+1):
            ix=rng.permutation(len(y)); m.partial_fit(X[ix],y[ix]); score(m,'Centralized','None',0,'SGD',r,0)
        for partition in ['IID','Non-IID']:
            if partition=='IID': groups=np.array_split(rng.permutation(len(y)),5)
            else:
                groups=[[] for _ in range(5)]
                for label in [0,1]:
                    ix=rng.permutation(np.flatnonzero(y==label)); probs=np.array([.45,.30,.15,.07,.03]); probs=probs if label==0 else probs[::-1]
                    for g,part in zip(groups,np.split(ix,(np.cumsum(probs)[:-1]*len(ix)).astype(int))): g.extend(part)
                groups=[np.asarray(g,dtype=int) for g in groups]
            assert np.array_equal(np.sort(np.concatenate(groups)),np.arange(len(y)))
            if any(len(g)==0 for g in groups): raise ValueError('Empty client: increase sample size')
            for i,g in enumerate(groups): clients.append(dict(seed=seed,partition=partition,client=i+1,records=len(g),attack_fraction=y[g].mean()))
            scenarios=[('None',0)] if partition=='IID' else [('None',0),('Sign flip',1),('Sign flip',2),('Gaussian',1),('Gaussian',2)]
            for attack,n in scenarios:
                # Paired client selection and data order across defenses.
                bad=set(np.random.default_rng(seed+901).permutation(5)[:n])
                for method in (['FedAvg'] if partition=='IID' else ['FedAvg','Mean','Median','Trimmed mean','Clipped mean']):
                    m=init(); traffic=0
                    for r in range(1,rounds+1):
                        w=weights(m); updates=[]
                        for i,g in enumerate(groups):
                            local=init(); assign(local,w); ix=np.random.default_rng(seed*10000+r*10+i).permutation(g); local.partial_fit(X[ix],y[ix]); delta=weights(local)-w
                            if i in bad:
                                if attack=='Sign flip': delta=-5*delta
                                elif attack=='Gaussian': delta=np.random.default_rng(seed*10000+r*10+i+500000).normal(0,5*np.linalg.norm(delta)/np.sqrt(len(delta)),len(delta))
                            updates.append(delta)
                        assign(m,w+aggregate(updates,[len(g) for g in groups],method)); traffic+=2*5*w.nbytes
                        score(m,partition,attack,n,method,r,traffic)
                    print(f'Seed {seed} | {partition} | {attack} | {n} | {method}',flush=True)
    pd.DataFrame(rows).to_csv(out/'metrics.csv',index=False); pd.DataFrame(clients).to_csv(out/'clients.csv',index=False); pd.DataFrame(cats).to_csv(out/'categories.csv',index=False)
    (out/'metadata.json').write_text(json.dumps(dict(train_records=len(y),test_records=len(z),features=len(a.columns),encoded_features=X.shape[1],rounds=rounds,seeds=seeds,clients=5,elapsed_seconds=round(time.time()-start,2),sampled=bool(limit)),indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--data',default=str(ROOT/'data')); p.add_argument('--rounds',type=int,default=12); p.add_argument('--seeds',type=int,nargs='+',default=[42,43,44]); p.add_argument('--limit',type=int,default=0); p.add_argument('--output'); a=p.parse_args(); run(a.data,a.rounds,a.seeds,a.limit,a.output)

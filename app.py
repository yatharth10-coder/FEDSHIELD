import json
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
st.set_page_config(page_title='FEDSHIELD | Research Lab',page_icon='🛡️',layout='wide')
st.title('FEDSHIELD | Federated AI Security Lab')
st.caption('Model-update robustness • Distributed intrusion detection • Offline benchmark')
p=Path(__file__).parent/'results'
if not all((p/f).exists() for f in ['metrics.csv','clients.csv','categories.csv','metadata.json']):
    st.warning('Run python train.py to generate advanced experiment results.'); st.stop()
m=pd.read_csv(p/'metrics.csv',keep_default_na=False); c=pd.read_csv(p/'clients.csv'); k=pd.read_csv(p/'categories.csv',keep_default_na=False); meta=json.loads((p/'metadata.json').read_text())
if meta['sampled']: st.warning('Sampled smoke-test results — not full benchmark results.')
for col,label,val in zip(st.columns(4),['Training records','Test records','Random seeds','Rounds'],[meta['train_records'],meta['test_records'],len(meta['seeds']),meta['rounds']]): col.metric(label,f'{val:,}')
final=m[m['round']==meta['rounds']].copy(); keys=['partition','attack','malicious','method']; metrics=['macro_f1','attack_recall','precision','roc_auc','false_positive_rate']
metric=st.sidebar.selectbox('Evaluation metric',metrics); attack=st.sidebar.selectbox('Stress test',['Sign flip','Gaussian','None']); n=st.sidebar.selectbox('Malicious clients',[1,2]) if attack!='None' else 0
sel=m[(m.partition=='Non-IID')&(m.attack==attack)&(m.malicious==n)]; f=sel[sel['round']==meta['rounds']]; summary=f.groupby('method')[metric].agg(['mean','std']).reset_index(); summary['std']=summary['std'].fillna(0)
tabs=st.tabs(['Executive summary','Defense benchmark','Learning curves','Client heterogeneity','Attack categories','Methodology'])
with tabs[0]:
    st.subheader('Research question'); st.write('How do heterogeneous client data and malicious model updates affect federated intrusion detection, and which aggregation rules recover performance?')
    base=final[(final.partition=='Non-IID')&(final.attack=='None')&(final.method=='FedAvg')].macro_f1.mean(); poisoned=f[f.method=='FedAvg'].macro_f1.mean(); median=f[f.method=='Median'].macro_f1.mean()
    for col,label,val in zip(st.columns(3),['Clean FedAvg macro F1','Selected FedAvg macro F1','Selected median macro F1'],[base,poisoned,median]): col.metric(label,f'{val:.2%}')
    st.plotly_chart(px.bar(summary,x='method',y='mean',error_y='std',color='method',title=f'{metric}: mean ± sample SD across seeds',range_y=[0,1.1]),use_container_width=True)
    st.caption('Higher is better except false-positive rate. Error bars are descriptive, not confidence intervals.')
with tabs[1]:
    st.dataframe(final.groupby(keys)[metrics].mean().reset_index(),hide_index=True,use_container_width=True)
    st.plotly_chart(px.scatter(f,x='false_positive_rate',y='attack_recall',color='method',hover_data=['seed'],title='Detection versus false alarms'),use_container_width=True)
    st.download_button('Download full experiment CSV',m.to_csv(index=False),'fedshield_metrics.csv','text/csv')
with tabs[2]:
    curve=sel.groupby(['round','method'])[metric].mean().reset_index(); st.plotly_chart(px.line(curve,x='round',y=metric,color='method',markers=True),use_container_width=True)
    st.caption('Mean across seeds; test trajectories are descriptive, not used for model selection.')
with tabs[3]:
    seed=st.selectbox('Random seed',meta['seeds']); st.plotly_chart(px.bar(c[c.seed==seed],x='client',y='attack_fraction',color='partition',barmode='group'),use_container_width=True); st.dataframe(c[c.seed==seed],hide_index=True)
with tabs[4]:
    q=k[(k.partition=='Non-IID')&(k.attack==attack)&(k.malicious==n)].groupby(['category','method']).recall.mean().reset_index(); st.plotly_chart(px.bar(q,x='category',y='recall',color='method',barmode='group'),use_container_width=True); st.caption('Binary attack recall grouped by known category, not multiclass prediction.')
with tabs[5]:
    st.write(meta); st.markdown('**Limitations:** Single-process simulation; centralized training-only preprocessing; no secure aggregation or differential privacy. Fixed benchmark split; repeated seeds do not measure cross-dataset generalization. Synthetic update perturbations only. Communication estimates count model vectors, not actual network traffic. Weighted FedAvg and unweighted defenses differ in weighting; unweighted Mean is included as a control. No live monitoring or formal security guarantee.')

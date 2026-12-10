from pathlib import Path
import sys,numpy as np,pandas as pd,plotly.express as px,streamlit as st
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'Data_Cleaning'))
from data_cleaning import clean
st.set_page_config(page_title='Student Performance Dashboard',page_icon='🎓',layout='wide')
px.defaults.template='plotly_white'
px.defaults.color_discrete_sequence=['#3977b8','#2f9e74','#d95757','#e5a23b']
st.markdown("""<style>
.stApp,[data-testid="stAppViewContainer"]{background:#f4f7fb!important;color:#142b4a!important}
[data-testid="stHeader"]{background:#f4f7fb!important}
[data-testid="stSidebar"]{background:#fff!important}
h1,h2,h3,p,label,[data-testid="stCaptionContainer"],[data-testid="stMarkdownContainer"],[data-testid="stWidgetLabel"]{color:#142b4a!important}
.block-container{padding-top:1.4rem}
.k{background:#fff;border:1px solid #d8e1ed;border-radius:12px;padding:14px;color:#40516b;min-height:84px}
.k-label{color:#40516b!important;font-size:14px;line-height:1.4}
.v{color:#142b4a!important;font-size:25px;font-weight:700;margin-top:6px}
</style>""",unsafe_allow_html=True)
st.title('STUDENT PERFORMANCE DASHBOARD');st.caption('Guru Nanak College, Chennai • Synthetic academic analytics')
try:d,b=clean()
except Exception as e:st.error(str(e));st.stop()
with st.sidebar:
 st.header('Filters')
 sels=[st.multiselect(a,sorted(d[c].unique())) for a,c in [('Department','Department'),('Academic Year','Academic_Year'),('Subject','Subject')]]
 res=st.multiselect('Result',['Pass','Fail','Absent'])
f=d.copy()
for c,s in zip(['Department','Academic_Year','Subject'],sels):
 if s:f=f[f[c].isin(s)]
if res:f=f[f.Result.isin(res)]
p=f[f.Result.isin(['Pass','Fail'])];n=f.Student_ID.nunique();pa=int(p.Result.eq('Pass').sum());fa=int(p.Result.eq('Fail').sum());rate=100*pa/len(p) if len(p) else 0
def card(label,val):st.markdown(f'<div class="k">{label}<div class="v">{val}</div></div>',unsafe_allow_html=True)
cols=st.columns(4)
for c,(l,v) in zip(cols,[('Total Students',n),('Students Passed',pa),('Students Failed',fa),('Overall Pass Percentage',f'{rate:.1f}%')]):
 with c:card(l,v)
st.caption('Pass percentage uses attended subject exams only. Pass/fail figures count subject attempts; total students counts unique IDs.')
st.header('Examination Analysis')
c1,c2=st.columns(2)
with c1:
 x=p.Result.value_counts().rename_axis('Result').reset_index(name='Count')
 st.plotly_chart(px.pie(x,names='Result',values='Count',hole=.55,title='Pass vs Fail',color='Result',color_discrete_map={'Pass':'#2f9e74','Fail':'#d95757'}),width='stretch')
with c2:
 st.plotly_chart(px.histogram(p,x='Obtained_Marks',color='Result',nbins=12,title='Marks Distribution',color_discrete_map={'Pass':'#2f9e74','Fail':'#d95757'}),width='stretch')
st.header('RANDOM STUDENT PERFORMANCE EXPLORER')
ids=sorted(d.Student_ID.unique())
if 'pick' not in st.session_state:st.session_state.pick=list(np.random.default_rng().choice(ids,5,replace=False))
if st.button('Generate New Random Students'):st.session_state.pick=list(np.random.default_rng().choice(ids,5,replace=False))
sample=d[d.Student_ID.isin(st.session_state.pick)][['Student_ID','Student_Name']].drop_duplicates().sort_values('Student_ID')
st.dataframe(sample,width='stretch',hide_index=True)
who=st.selectbox('Select student',sample.Student_ID,format_func=lambda x:f'{x} — {sample.loc[sample.Student_ID.eq(x),"Student_Name"].iloc[0]}')
prof=d[d.Student_ID.eq(who)];present=prof[prof.Result.isin(['Pass','Fail'])]
profile_result='Fail' if present.Result.eq('Fail').any() else ('Pass' if len(present) else 'Absent')
cs=st.columns(4)
for c,(l,v) in zip(cs,[('Average Marks',f'{present.Obtained_Marks.mean():.1f}' if len(present) else '—'),('Highest Marks',present.Obtained_Marks.max() if len(present) else '—'),('Lowest Marks',present.Obtained_Marks.min() if len(present) else '—'),('Overall Result',profile_result)]):
 with c:card(l,v)
st.plotly_chart(px.bar(prof,x='Subject',y='Obtained_Marks',color='Result',title='Subject marks',color_discrete_map={'Pass':'#2f9e74','Fail':'#d95757','Absent':'#f0a33a'}),width='stretch')
st.dataframe(prof[['Subject','Total_Marks','Obtained_Marks','Result']],width='stretch',hide_index=True)
st.header('Failed Student Analysis')
ff=b[b.Student_ID.isin(f.loc[f.Result.eq('Fail'),'Student_ID'].unique())];nf=f.loc[f.Result.eq('Fail'),'Student_ID'].nunique()
ff=ff.merge(f[['Student_ID','Subject','Obtained_Marks']],left_on=['Student_ID','Failed_Subject'],right_on=['Student_ID','Subject'],how='inner')
reason=ff.Main_Reason_For_Failure.mode().iloc[0] if len(ff) else '—';hours=ff.Daily_Study_Hours.mean() if len(ff) else np.nan
cs=st.columns(4)
for c,(l,v) in zip(cs,[('Total Failed Students',nf),('Feedback Responses',len(ff)),('Most Common Reason',reason),('Average Study Hours',f'{hours:.1f}' if pd.notna(hours) else '—')]):
 with c:card(l,v)
c1,c2=st.columns(2)
with c1:
 if len(ff):
  x=ff.Main_Reason_For_Failure.value_counts().rename_axis('Reason').reset_index(name='Responses')
  st.plotly_chart(px.bar(x,x='Responses',y='Reason',orientation='h',title='Failure Reasons Distribution'),width='stretch')
with c2:
 if len(ff):st.plotly_chart(px.histogram(ff,x='Preparation_Level',color='Preparation_Level',title='Preparation Level Analysis'),width='stretch')
if len(ff):
 st.plotly_chart(px.scatter(ff,x='Daily_Study_Hours',y='Obtained_Marks',hover_data=['Student_Name','Failed_Subject'],title='Study Hours vs Marks (failed attempts)',labels={'Daily_Study_Hours':'Daily Study Hours','Obtained_Marks':'Marks'}),width='stretch')
st.caption('This demonstration uses synthetic data. Sailesh N. is included by request; all other names and all marks, attendance, and feedback values are simulated.')

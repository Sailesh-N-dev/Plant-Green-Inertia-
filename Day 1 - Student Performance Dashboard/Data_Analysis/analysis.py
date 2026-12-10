from pathlib import Path
import sys,pandas as pd
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'Data_Cleaning'))
from data_cleaning import clean
def analyze(e=None,f=None):
 if e is None:e,f=clean()
 p=e[e.Result.ne('Absent')];q=p[p.Result.eq('Pass')]
 return {'total_students':e.Student_ID.nunique(),'attempts':len(e),'attended':len(p),'absent':int(e.Result.eq('Absent').sum()),'passed':len(q),'failed':int(p.Result.eq('Fail').sum()),'pass_percentage':round(100*len(q)/len(p),2) if len(p) else 0,'department_pass_percentage':(p.assign(Pass=p.Result.eq('Pass')).groupby('Department').Pass.mean()*100).round(2).to_dict(),'subject_average':p.groupby('Subject').Obtained_Marks.mean().round(2).to_dict(),'highest':p.Obtained_Marks.max(),'lowest':p.Obtained_Marks.min(),'failure_reasons':f.Main_Reason_For_Failure.value_counts().to_dict(),'class_attendance':f.Class_Attendance.value_counts().to_dict(),'failed_study_hours_vs_marks':f.merge(e[e.Result.eq('Fail')],left_on=['Student_ID','Failed_Subject'],right_on=['Student_ID','Subject'],how='inner').groupby('Student_ID')[['Daily_Study_Hours','Obtained_Marks']].mean().round(2).to_dict(orient='index'),'failed_marks_by_class_attendance':f.merge(e[e.Result.eq('Fail')],left_on=['Student_ID','Failed_Subject'],right_on=['Student_ID','Subject'],how='inner').groupby('Class_Attendance').Obtained_Marks.mean().round(2).to_dict()}
if __name__=='__main__':
 e,f=clean();print(pd.Series(analyze(e,f)).to_string())

from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'Dataset'
def clean():
 e=pd.read_csv(D/'student_performance.csv',dtype={'Student_ID':'string'}).drop_duplicates().copy()
 f=pd.read_csv(D/'failed_student_feedback.csv',dtype={'Student_ID':'string'}).drop_duplicates().copy()
 e.Student_ID=e.Student_ID.str.strip().str.upper()
 e.Exam_Attendance=e.Exam_Attendance.fillna('Absent').astype(str).str.strip().str.title().replace({'Yes':'Present','No':'Absent','Attended':'Present'})
 e.Total_Marks=pd.to_numeric(e.Total_Marks,errors='coerce');e.Obtained_Marks=pd.to_numeric(e.Obtained_Marks,errors='coerce')
 e.loc[e.Exam_Attendance.eq('Absent'),'Obtained_Marks']=pd.NA
 ok=e.Exam_Attendance.isin(['Present','Absent'])&e.Total_Marks.gt(0)&(e.Obtained_Marks.isna()|e.Obtained_Marks.between(0,e.Total_Marks))
 if not ok.all():raise ValueError(f'Invalid exam rows: {(~ok).sum()}')
 e['Result']='Absent';p=e.Exam_Attendance.eq('Present');e.loc[p&e.Obtained_Marks.ge(40),'Result']='Pass';e.loc[p&e.Obtained_Marks.lt(40),'Result']='Fail'
 f.Student_ID=f.Student_ID.astype('string').str.strip().str.upper();f.Daily_Study_Hours=pd.to_numeric(f.Daily_Study_Hours,errors='coerce')
 failed=set(map(tuple,e.loc[e.Result.eq('Fail'),['Student_ID','Subject']].itertuples(index=False,name=None)))
 f=f[f.apply(lambda x:(x.Student_ID,x.Failed_Subject) in failed,axis=1)].dropna(subset=['Student_ID','Failed_Subject','Main_Reason_For_Failure'])
 e.to_csv(D/'student_performance_cleaned.csv',index=False);f.to_csv(D/'failed_student_feedback_cleaned.csv',index=False)
 return e,f
if __name__=='__main__':
 e,f=clean();print(f'Cleaned {len(e)} exam attempts and {len(f)} feedback responses')

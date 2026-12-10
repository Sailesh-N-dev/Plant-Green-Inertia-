from pathlib import Path
import sys,sqlite3
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'Data_Cleaning'))
from data_cleaning import clean
def create_database(path=None):
 e,f=clean();db=Path(path) if path else ROOT/'Database/student_performance.db'
 with sqlite3.connect(db) as c:
  e.to_sql('student_performance',c,if_exists='replace',index=False);f.to_sql('failed_student_feedback',c,if_exists='replace',index=False)
 return db
if __name__=='__main__':print(create_database())

SELECT COUNT(DISTINCT Student_ID) total_students FROM student_performance;
SELECT Exam_Attendance,COUNT(*) attempts FROM student_performance GROUP BY Exam_Attendance;
SELECT Result,COUNT(*) attempts FROM student_performance GROUP BY Result;
SELECT ROUND(100.0*SUM(Result='Pass')/NULLIF(SUM(Exam_Attendance='Present'),0),2) pass_percentage FROM student_performance;
SELECT Department,ROUND(100.0*SUM(Result='Pass')/NULLIF(SUM(Exam_Attendance='Present'),0),2) pass_percentage FROM student_performance GROUP BY Department;
SELECT Subject,ROUND(AVG(Obtained_Marks),2) average_marks FROM student_performance WHERE Exam_Attendance='Present' GROUP BY Subject;
SELECT MAX(Obtained_Marks),MIN(Obtained_Marks) FROM student_performance WHERE Exam_Attendance='Present';
SELECT Main_Reason_For_Failure,COUNT(*) FROM failed_student_feedback GROUP BY Main_Reason_For_Failure ORDER BY COUNT(*) DESC;
SELECT Class_Attendance,AVG(Daily_Study_Hours),COUNT(*) FROM failed_student_feedback GROUP BY Class_Attendance;

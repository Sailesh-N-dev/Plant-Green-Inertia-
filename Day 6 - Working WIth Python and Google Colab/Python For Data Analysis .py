print(10 + 20) # Addition In python 
print(100 - 40) # Subtraction In Python
print(10 * 5) # Multiplication In Python 
print(100 / 5) # Division in Python 


student_name = "Arun" # Assigning Value Using Assignment Operator 
student_marks = 85 # Assigning Value Using Assignment Operator
student_age = 21 # Assigning Value Using Assignment Operator

print(student_name) # Printing The Variable where it gives the output of the stored value in that Variable 
print(student_marks) # Printing The Variable where it gives the output of the stored value in that Variable 
print(student_age) # Printing The Variable where it gives the output of the stored value in that Variable 

# Assining the Value 
name = "Priya" 
age = 21
marks = 89.5
passed = True

# Checking the type of the assigned Value 
print(type(name))
print(type(age))
print(type(marks))
print(type(passed))

# Assigning Value by List and Print The List 
marks = [85, 90, 75, 60, 95]
print(marks)


# Using Sum Function to add the element In the list and using len Function we can Find Average 
marks = [85, 90, 75, 60, 95]
total = sum(marks)
average = total / len(marks)
print("Total Marks:", total)


# Using Max and Min Function To Find Highest and Lowest Value 
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))


# By using For Loop we can check the Mark In the list are pass or fail 
marks = [85, 90, 45, 60, 35, 95]

for mark in marks:
    if mark >= 50:
        print(mark, "Pass")
    else:
        print(mark, "Fail")

# By using For loop Print the None Value into Missing Value Found
marks = [85, 90, None, 60, 95]

for mark in marks:
    if mark is None:
        print("Missing Value Found")
    else:
        print("Available:", mark)

# To Find Duplicate Value in the list we use .count() Function in For Loop
student_ids = [101, 102, 103, 101, 104, 102]

for student_id in student_ids:
    if student_ids.count(student_id) > 1:
        print("Duplicate:", student_id)

# By using set Printing the Unique Id in List and remove the Duplicate 
student_ids = [101, 102, 103, 101, 104, 102]
unique_ids = list(set(student_ids))
print(unique_ids)

# set() removes duplicates, but it does not guarantee the original order. For preserving order, use:
unique_ids = list(dict.fromkeys(student_ids))

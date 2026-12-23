print("Student Management System: ")
MENU = """options: 
1. Add a student
2. Add Marks
3. Display all the students
4. Display single student 
5. Exit"""
ids = [] 
names = [] 
marks = [] 
next_id = 1 # next student id 
while True: 
    print(MENU)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print("Adding a Student: ")
            # you take name as input from the user 
            # you will assign id and marks (None)
            name = input("Name: ")
            ids.append(next_id)
            next_id += 1 # increasing the id for next student
            names.append(name) # adding student name 
            marks.append(None) # default marks are None 
            print(f"Student with id: {ids[-1]} is added..")
        case 2: 
            print("Adding Marks: ")
            # take the student id find the student 
            # if student is available then ask for marks 
            # or else print student not found 
        case 3: 
            print("Displaying all the students: ")
            # you will run a loop over ids,names,marks lists 
            # and print every student details sepeared by a line 
            for student_id,name,mark in zip(ids,names,marks): 
                print(f"ID: {student_id}")
                print(f"Name: {name}")
                print(f"Marks: {mark}")
                print("-"*30)
        case 4: 
            print("Displaying single student: ")
            # you will ask for id 
            # if the student is there show his details 
            # if no print student not found 
        case 5: 
            print("Exiting...")
            break 
        case _: 
            print("Invalid choice! Try again...")
    print("="*30)
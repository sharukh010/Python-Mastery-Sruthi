print("Student Management System: ")
MENU = """options: 
1. Add a student
2. Add Marks
3. Display all the students
4. Display single student 
5. Exit"""
ids = [1,2,3,4] 
names = ["Alex","Bob","Charlie","David"] 
marks = [78,None,99,None] 
next_id = 5 # next student id 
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
            student_id = int(input("ID: ")) 
            if student_id in ids: 
                index = ids.index(student_id)
                mark = int(input("Enter Marks: "))
                # 0 - 100 
                if mark >=0 and mark <= 100: 
                    marks[index] = mark 
                else: 
                    print("Marks should be between (1-100)")
            else: 
                print("Student Not found..")
            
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
            student_id = int(input("ID: "))
            if student_id in ids: 
                index = ids.index(student_id)
                print("-"*30)
                print(f"ID: {student_id}")
                print(f"Name: {names[index]}")
                print(f"Marks: {marks[index]}")
                print("-"*30)
            else: 
                print("Student not found..")
        case 5: 
            print("Exiting...")
            break 
        case _: 
            print("Invalid choice! Try again...")
    feedback = input("Do you want to continue?[y/n]: ")
    if feedback == "y": 
        print("="*30)
        continue 
    else: 
        break 
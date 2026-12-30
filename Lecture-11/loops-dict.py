student = {
    "name":"Alex",
    "age":18,
    "gender":"Male",
    # "xyz":"Male"
}
# a dictionary cannot have duplicate keys but it can have duplicate values 
# you are iterating over the keys 
# for key in student: 
#     print(f"{key.title()}:",student[key])

# print(student.keys())# dict keys 
# print(student.values())# dict values 
# print(student.items())# both key and values 

# for key,value in student.items():
#     print(f"{key.title()}: {value}")
# print(student)
print("address" in student)
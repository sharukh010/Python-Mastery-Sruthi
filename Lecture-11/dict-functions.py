student = {
    "name":"Alex",
    "age":18,
    "gender":"Male"
}

# student["address"] # not safe it can give error 
# print(student.get("address",None))
# print(student.get("age",0))

# print(student.copy()) # creates copy of student dictionary
# print(student.pop("gender"))
# print(student)
# print(student.popitem())
# print(student)

# student.clear() # empty our dictionary it removes all the key value pairs 
# print(student)

# employee_keys = ["id","name","age","gender","company","experience"]
# employee = dict.fromkeys(employee_keys,"")
# print(employee)

# how to create empty dict 
# employee = {} 
# employee = dict() 
# print(type(employee))

# update will update existing key value pairs and add new key value pairs if provided 
student.update({"name":"bob","address":"uk"})
# print(student)

value = student.setdefault("name","01-01-2016")
print(value)
print(student)

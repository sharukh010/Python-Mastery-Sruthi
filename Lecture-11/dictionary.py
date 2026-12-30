"""
You can assume dictionary is similary to list 
list has fixed index 0 to length-1 
it has numerical indexes 
where are dictionary can have custom indexes 
in dict you will store the data as key:value pair 
key -> index , using this you can access the values 
value -> data 
"""
# student = ["Alex",18,"Male"]
student = {
    "name":"Alex",
    "age":18,
    "gender":"Male"
}
student["name"] = "Bob"
student["country"] = "UK"
# print(student[1])
print(student["age"])
print(student["name"])
print(student["gender"])
print(student["country"])
names = ["Alex","Bob","Charlie","David"]
ages = [13,14,15,16]
genders = ["male","male","female","male"]

# print(list(zip(names,ages,genders)))
for name,age,gender in zip(names,ages,genders): 
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Gender: {gender}")
    print("="*20)
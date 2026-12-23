"""
sample input: 
names: alex,bob,charlie,david,frank
n: 2 

sample output: 
bob,david
"""
names = input("Names: ").split(",")
n = int(input("N: "))
for i,name in enumerate(names,start=1): 
    if i % n == 0: 
        print(name)

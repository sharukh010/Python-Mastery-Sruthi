names = ["Alex","Bob","Charlie","David"]
       #   0     1      2         3 
# print(list(enumerate(names)))
# print(list(enumerate(names,start=1)))
for i,name in enumerate(names,start=1): 
    print(i,name)
# for i in range(1,11): # this loop generates all the numbers from 1 to 10 
#     print(i)
#     if i == 8: 
#         break
#         # dont write anything here 

# continue -> skip the current iteration 
for i in range(1,11): 
    if i % 2 == 0: 
        continue # skips the even numbers 
        # do not write anything here 
    print(i)
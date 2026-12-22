# string is a sequence data type - its a sequence of characters 
language = "python"
# index(positive) - number of items you need to skip from left 
# negative - position of the element from the right side  
#  p  y  t  h  o  n 
#  0  1  2  3  4  5 <- positive  
# -6 -5 -4 -3 -2 -1 <- negative 

# accessing string characters without index 
# for char in language:
#     print(char) # update end = "" to get all characters in single line 
#     #print(char,end="")  

# print(language[3])# using index with string 

# language[3] = "o" # this cannot be done 
# string are immutable i.e, once created cannot be edited 

# print(len(language))
# iterating a string using indexes 
# iterating means visiting each element in the sequence 
length = len(language)
# for i in range(length): # indexes from 0 to length-1 
#     print(language[i])

# by default step =1 
for i in range(-1,-1*((length+1)),-1): # -1 to -6 
    print(language[i])
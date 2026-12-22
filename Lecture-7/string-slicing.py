phrase = "I love winter break"
# I   l o v e   w i n t  e  r     b  r  e  a  k 
# 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 

# print(phrase[14:19])
# print(phrase[2:13])

# membership operater (in)
# left sequence in  right sequence 
# checks if left sequence is a part of right sequence or not 
# True / False 
# print("winter" in phrase)# True
# print("car" in phrase)# False 

# start, stop , step [start:stop:step]
# these are optional they have default values 
# step is 1 by default 
# start is 0 by default 
# end is length by default 
# print(phrase[5:])# goes until the right end 
# print(phrase[:5]) # starts from 0 
# print(phrase[:])
# print(phrase[::2])
print(phrase[::-1]) # reverse a string
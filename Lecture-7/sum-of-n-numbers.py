"""
n = 10 
sum = 0
for i in range(1,n+1): 
    sum += i 
print(sum)
"""
# for loop is used for sequences 
# while loop is used for conditions 
n = 10 
num = 1
sum = 0 
# num > 10 stop 
# opposite will be the loop running condition num <= n 
while num <= n: 
    sum += num # sum = sum + num 
    num += 1 # moving to next number 

print("Sum:",sum)
numbers = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
]

rows = len(numbers)
cols = len(numbers[0])

# print(f"Rows: {rows}")
# print(f"Cols: {cols}")

# print(numbers[1][2])

# using for loop to iterate over 2d list without index 
# for row in numbers: # pick the rows 
#     for col in row: 
#         print(col,end=" ")
#     print() # move to next line 

# Task: create a 2d list of names and print them in row col format using for loop 

for row in range(rows): # generate row indexes (0,1,2)
    for col in range(cols): # generate col indexes (0,1,2,3)
        print(numbers[row][col],end=" ")
    print()
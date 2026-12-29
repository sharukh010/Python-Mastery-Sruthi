numbers = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12]
]

"""
1st column: 
(0,0),(1,0),(2,0)
2nd column: 
(0,1),(1,1),(2,1)
3rd column: 
(0,2),(1,2),(2,2)
4th column: 
(0,3),(1,3),(2,3)
"""
rows = len(numbers)
cols = len(numbers[0])

for col in range(cols): 
    col_sum = 0 
    for row in range(rows): 
        col_sum += numbers[row][col]
    print(f"Col-{col+1} Sum: {col_sum}")
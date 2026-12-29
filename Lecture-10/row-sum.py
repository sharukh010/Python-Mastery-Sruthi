numbers = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12]
]

"""
1st row- (0,0),(0,1),(0,2),(0,3)
2st row- (1,0),(1,1),(1,2),(1,3)
3st row- (2,0),(2,1),(2,2),(2,3)
"""
rows = len(numbers)
cols = len(numbers[0]) # number of columns 

for row in range(rows): 
    row_sum = 0 
    for col in range(cols): 
        row_sum += numbers[row][col]
    print(f"Row-{row+1} Sum: {row_sum}")


"""
Dry Run: 
out-loop will generate: 0 , 1 , 2 
inner-loop will generate: 0,1,2,3 

outer-loop iteration-1: 
row = 0 
row_sum = 0 
inner-loop iteration-1: 
col = 0 
(0,0) -> 1 add this to row_sum = 0 + 1 = 1 
inner-loop iteration-2: 
col = 1 
(0,1) -> 2 add this to row_sum = 1 + 2 = 3 
inner-loop iteration-3: 
col = 2 
(0,2) -> 3 add this to row_sum = 3 + 3 = 6 
inner-loop iteration-4: 
col = 3
(0,3) -> 4 add this to row_sum = 6 + 4 = 10 
o/p: 
Row-1 sum: 10 

outer-loop iteration-2: 
row = 1
row_sum = 0 
inner-loop iteration-1: 
col = 0 
(1,0) -> 5 add this to row_sum = 0 + 5 = 5 
inner-loop iteration-2: 
col = 1
(1,1) -> 6 add this to row_sum = 5 + 6 = 11 
inner-loop iteration-3: 
col = 2 
(1,2) -> 7 add this to row_sum = 11 + 7 = 18 
inner-loop iteration-4: 
col = 3
(1,3) -> 8 add this to row_sum = 18 + 8 = 26 
o/p: 
Row-1 Sum: 10 
Row-2 sum: 26 

outer-loop iteration-3: 
row = 2 
row_sum = 0 
inner-loop iteration-1: 
col = 0 
(2,0) -> 9 add this to row_sum = 0 + 9 = 9 
inner-loop iteration-2: 
col = 1 
(2,1) -> 10 add this to row_sum = 9 + 10 = 19 
inner-loop iteration-3: 
col = 2 
(2,2) -> 11 add this to row_sum = 19 + 11 = 30 
inner-loop iteration-4: 
col = 3 
(2,3) -> 12 add this to row_sum = 30 + 12 = 42 
o/p: 
Row-1 Sum: 10 
Row-2 sum: 26 
Row-3 sum: 42 
"""
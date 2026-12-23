names = ["alex","bob","charlie","david","ester"]

# to find index - index 
# print(names.index("charlie"))

# print(names.copy()) # to create copy of a list 

# print(names.count("alex"))
# print(names.count("akhil"))
# names.sort(reverse=True)
# print(names)
# sort will sort based on alphabetical order or ascending order
# names.reverse() # reverse the items in the list 
# print(names)

# names.insert(2,"akhil")
# print(names)


# print(names.pop()) # by default deletes last element 
# print(names.pop(3))
# print(names)

# clear , remove ,extend 
# names.clear() 
# print(names)

# names.remove("ester")# similar to pop only difference pop takes indexes remove takes vaue 
# print(names)

# extend takes another list and adds it to the end of your list 
# similar to append the only difference is append only adds single element where as extend can add another list 
names.extend(["akhil","bhavana","chandra","devi"])
print(names)
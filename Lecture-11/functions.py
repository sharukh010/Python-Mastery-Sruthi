# what are function? block code which can be called again and again to perform the task 
# ex: print , randint , sleep 

# function definition 
def greet(): # function signature 
    print("Good, Morning")

def add(n1,n2): 
    # print(n1+n2)
    return n1+n2
# function calling 
# greet()
# greet()
# greet()
# greet()
# greet()

"""
function arguments/ parameters: 
- this is the data that we pass to the function 

ex: imagine funtion as button 
now some buttons need some data from the user 
without it you cannot press the button 
ex: can you press dail button without typing the number ? no so dail button / function need number other wise it will not work 
can you send message without typing anything ? no click the send button we need to typing something 
- these kind of functions are called parameterized functions 
ex: print,randint

now there are some other buttons which don't need any data to be passed to work 
ex: can you press power off button without entering any data ? yes 
can you press torch light button without passing any data ? yes 
ex: greet 
- non parameterized functions 

some buttons will return you some data others dont 
ex: print -> doesn't return anything 
    input -> return the user input 
"""
# add(1,10)
# add(10,20)
# value = print()
# value = greet()
# value = add(10,20)
value = add(10,20)
print(add(100,value))
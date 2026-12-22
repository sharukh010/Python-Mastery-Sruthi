# while loop runs on a condition 
from random import randint 

number = randint(1,100)

while True: # infinite loop 
    guess = int(input("Enter your guess: "))
    if guess < number: 
        print("Low..")
    elif guess > number: 
        print("High..")
    else: 
        print("Correct..")
        break # which stops the loop 
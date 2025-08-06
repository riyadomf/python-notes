import random

rand_num= random.randint(1,10)

while True:
    num = int(input("Guess a number berween 1 and 10: "))
    if(num < rand_num):
        print("Too low, try again!")
    elif(num > rand_num):
        print("Too high, try again!")
    else:
        print("You guessed it! You won!")
        decision = input("Do you want to keep playing? (y/n) ")
        if decision == "y":
            rand_num = random.randint(1,10)
        else:
            print("Thank you for playing!")
            break
        
        



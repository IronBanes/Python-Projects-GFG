import random
import math



range_start = int(input("Enter Lower Bound: "))
range_stop = int(input("Enter Upper Bound: "))

num_totalguesses = 7
num_currguess = 0
num_guess = 0

print(f'You only have {num_totalguesses} good luck\n')

randnum = random.randrange(range_start, range_stop)
gameover = False

while num_currguess < num_totalguesses and not gameover:
    num_guess = int(input("Guess a number: "))

    if num_guess == randnum:
        print(f'Congratulations you did it in {num_currguess} try \n')
        gameover = True
    elif num_guess < range_start:
        print("The number you entered is to low\n")
    elif num_guess > range_stop:
        print("The number you entered is to high\n")
    elif num_guess < randnum:
        print("You guessed to small!\n")
        num_currguess += 1
    elif num_guess > randnum:
        print("You guessed to high!\n")
        num_currguess += 1
    if num_currguess >= num_totalguesses:
        print("You failed the Game. Sorry try again\n")
    
        







import random
number = random.randint(1, 100)
print("welcome to the random guessing game")
print("guess a number 1 to 100")
while True:
    guess=int(input("enter your guess: "))
    if guess< number:
        print("too low, Try Again")
    elif guess< number:
        print("high nunmber, Try Again!")
    else:
        print("congratulations, you guessed the right number")
    break
 
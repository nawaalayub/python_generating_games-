
import random
target = random.randint(1, 100)
while True:
    userChoice= input ("Guess the target or quit :")
    if (userChoice=="Quit"):
        break
    
    userChoice= int (userChoice)
    if(userChoice == target):
        print("Success: You guessed it!")
        break
    elif(userChoice < target):
        print("Your guess is too low. Take a bigger guess")
    else:
        print("Your guess is too high. Take a smaller guess")

print("------The End-----")
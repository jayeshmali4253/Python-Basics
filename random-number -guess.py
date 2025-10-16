import random

target = random.randint(1,100)

while True :
    userChoice =input("Guess the target or Quit : ")

    if(userChoice == "Quit"):
        break
    
    userChoice = int(userChoice)

    if(userChoice == target):
        print(f"You have guess successfully ,{target}")
        break
    elif (userChoice < target):
        print("you number is small")
    else:
        print("your number id bigger than target")


print("Game Over")
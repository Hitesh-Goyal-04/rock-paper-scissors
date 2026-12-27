# Try by yourself

import random 
truns= 0
while True:
    game = ("Rock","Paper","Scissor")
    comp = random.choice(game)
    truns=truns+1
    hum = hum = input(f"enter any three of them{game}").strip().title()
    print("Computer selected:", comp)

    if hum == comp:
        print("tie")
    elif hum == "Rock" and comp == "Paper":
        print("Better luck next time")
    elif hum =="Rock" and comp == "Scissor":
        print(f"You have won the game in {truns} truns")
        break
    elif hum == "Paper" and comp == "Rock":
        print(f"You have won the game in {truns} truns")
        break
    elif hum == "Paper" and comp == "Scissor":
        print("Better luck next time")
    elif hum == "Scissor" and comp == "Rock":
        print("Better luck next time")
    elif hum == "Scissor" and comp == "Paper":
        print(f"You have won the game in {truns} truns")
        break
    else :
        print("Invalid input")


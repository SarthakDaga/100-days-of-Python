print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

choice1 = input("Do you wanna go Left or Right?\n").lower()

#use .lower() after the above line, and then just put if choice1 == "left" in the below line.
#do this for each input condition to reduce clutter in each if and elif

if choice1 == "left":
    print("Congrats, you've reached the lake! There's an island in the middle of the lake.")

    choice2 = input("Do you wanna swim, or wait for a boat?\n").lower()
    if choice2 == "wait":
        print("Wow, you reached the island safely! Just one last step now!")

        choice3 = input("There are three doors : Red, Blue, Yellow. Which door do you choose?\n").lower()
        if choice3 == "red":
            print("Sorry, you fell in a fire pit and burnt to a crisp! Game over, pls try again!")
        elif choice3 == "blue":
            print("Sorry, you got eaten by vicious beasts! Game over, pls try again!")
        elif choice3 == "yellow":
            print("YAYYY, YOU WIN!!! THE TREASURE IS YOURS!!!")
        else:
            print("Came all this way and still had to act oversmart, game over! Please choose one of the three doors.")

    elif choice2 == "swim":
        print("Sorry, you got eaten by a shark! Game over, pls try again!")
    else:
        print("Game over for your oversmart ass. Please choose to either swim or wait.")


elif choice1 == "right":
    print("Sorry, you fell in a hole! Game over, pls try again!")
else:
    print("Game over for your oversmart ass. Please choose one of the two ways.")

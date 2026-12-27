import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
choices = [rock, paper, scissors]

user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors\n"))
if user_choice >= 0 and user_choice <= 2:
    print(choices[user_choice])

computer_choice = random.choice(choices)
print("Computer chose :\n")
print(computer_choice)

if user_choice < 0 or user_choice > 2:
    print("You lose because of an invalid choice! Please don't be oversmart and select from the given choices!")
elif user_choice == 0 and computer_choice == paper:
    print("You lose!")
elif user_choice == 0 and computer_choice == scissors:
    print("You win!")
elif user_choice == 1 and computer_choice == rock:
    print("You win!")
elif user_choice == 1 and computer_choice == scissors:
    print("You lose!")
elif user_choice == 2 and computer_choice == rock:
    print("You lose!")
elif user_choice == 2 and computer_choice == paper:
    print("You win!")
else:
    print("Its a draw.")

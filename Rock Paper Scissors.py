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

user_choice = int(input("What do you choose? 0 for Rock, 1 for Paper, 2 for Scissors: "))


game_choices = [rock, paper, scissors]

computer_choice = random.choice(game_choices)

if user_choice >= 0 and user_choice <= 2 :
    print("You chose: " + game_choices[user_choice])
    print("Computer chose: " + computer_choice)

if user_choice == 0 and computer_choice == paper:
    print("You lose")
elif user_choice == 0 and computer_choice == scissors:
    print("You win")
elif user_choice == 0 and computer_choice == rock:
    print("It's a tie")
elif user_choice == 1 and computer_choice == scissors:
    print("You lose")
elif user_choice == 1 and computer_choice == rock:
    print("You win")
elif user_choice == 1 and computer_choice == paper:
    print("It's a tie")
elif user_choice == 2 and computer_choice == scissors:
    print("It's a tie")
elif user_choice == 2 and computer_choice == rock:
    print("You lose")
elif user_choice == 2 and computer_choice == paper:
    print("You win")
else:
    print("Chose a valid option, please try again.")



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
import random
imageList = [rock, paper, scissors]
player_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
if 0 <= player_choice <= 2:
    print(imageList[player_choice])
print("Computer chose:")
computer_choice = random.randint(0, 2)
print(imageList[computer_choice])
if player_choice == computer_choice:
    print("It's a draw")
elif (player_choice == 0 and computer_choice == 1) or (player_choice == 1 and computer_choice == 2)\
        or (player_choice == 2 and computer_choice == 0):
    print("You lose")
elif player_choice > 2 or player_choice < 0:
    print("Invalid choice: You lose")
else:
    print("you win")
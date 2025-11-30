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
# displaying user chosen hand signal
user_choice = int(input('What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors: '))
if user_choice >= 3 or user_choice < 0:
    print('You typed an invalid number, you lose!')
options = [rock, paper, scissors]
print("You choose: " + options[user_choice])

# displaying random computer hand signal
computer_choice = random.randint(0,2)
print("Computer chooses: " + options[computer_choice])

# decide who won or if draw
if user_choice == computer_choice:
    print("It's a draw")
elif user_choice == 0 and computer_choice == 1 or user_choice == 1 and computer_choice == 2 or user_choice == 2 and computer_choice == 0:
    print("You lose")
else:
    print("You win")

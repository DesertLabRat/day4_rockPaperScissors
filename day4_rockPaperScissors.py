import random

print("Let's play rock, paper, scissors.")
user_choice = input("Choose rock, paper, or scissors: \n").lower()
#user_choice_int = 0
#if user_choice == "rock":
#    user_choice_int = 0
#elif user_choice == "paper":
#    user_choice_int = 1
#elif user_choice == "scissors":
#    user_choice_int = 2
#else:
#    print("Invalid input")

choices = {"rock": 0, "paper": 1, "scissors": 2}

if user_choice not in choices:
    print("Invalid input")

user_choice_int = choices[user_choice]

computer_choice = random.choice(list(choices.keys()))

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
options = [rock, paper, scissors]
print(f"Your choice: \n{options[user_choice_int]}")
print("Computer choice: \n", options[computer_choice])

if user_choice_int == 1 and computer_choice == 0:
    print("You win!")
elif user_choice_int == 2 and computer_choice == 1:
    print("You win!")
elif user_choice_int == 0 and computer_choice == 2:
    print("You win!")
elif user_choice_int == computer_choice:
    print("Draw!")
else:
    print("You lose!")

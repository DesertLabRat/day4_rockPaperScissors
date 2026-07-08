import random

print("Let's play rock, paper, scissors.")
user_choice = input("Choose rock, paper, or scissors: \n").lower()
choices = {"rock": 0, "paper": 1, "scissors": 2}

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

art = {"rock": rock, "paper": paper, "scissors": scissors}

if user_choice not in choices:
    print("Invalid input")

user_choice_int = choices.get(user_choice)

computer_choice = random.choice(list(choices.keys()))
computer_choice_int = choices.get(computer_choice)

print("Your choice: ")
print(art[user_choice])

print("Computer choice: ")
print(art[computer_choice])

result = (user_choice_int - computer_choice_int) % 3

if result == 0:
    print("Draw!")
elif result == 1:
    print("You win!")
else:
    print("You lose!")

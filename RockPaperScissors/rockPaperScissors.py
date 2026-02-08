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

images = [rock, paper, scissors]

user_choice = int(input("Enter 0 for Rock, 1 for Paper, 2 for Scissors: "))

if user_choice < 0 or user_choice > 2:
    print("Invalid input")
else:
    print("\nYou chose:")
    print(images[user_choice])

    computer_choice = random.randint(0, 2)
    print("Computer chose:")
    print(images[computer_choice])

    if user_choice == computer_choice:
        print("It's a TIE 🤝")
    elif (user_choice - computer_choice) % 3 == 1:
        print("You WIN 🎉")
    else:
        print("You LOSE 😢")

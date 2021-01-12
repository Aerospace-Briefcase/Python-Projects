# import the random module

import random

# Declare the variables

chances = 0
user_wins = 0
comp_wins = 0

# Run a loop
for i in range(5):
    chances += 1

    # Take input from user and random choice from computer
    user_choice = input("Enter choice (R,P,S): ")
    comp_choice = random.choice(['R', 'P', 'S'])

    # Convert the choices to Key Value Pairs
    choice_Dict = {
                    'R' : 'Rock',
                    'P' : 'Paper',
                    'S' : 'Scissors'
    }

    # Check the conditions
    if user_choice.upper() == 'S' and comp_choice == 'P':

        print(f"You {choice_Dict.get(user_choice.upper())}\nComputer {choice_Dict.get(comp_choice)}")
        print()
        print("You Won!")
        user_wins  += 1

    if user_choice.upper() == 'P' and comp_choice == 'R':

        print(f"You {choice_Dict.get(user_choice.upper())}\nComputer {choice_Dict.get(comp_choice)}")
        print()
        print("You Won!")
        user_wins += 1

    if user_choice.upper() == 'R' and comp_choice == 'S':

        print(f"You {choice_Dict.get(user_choice.upper())}\nComputer {choice_Dict.get(comp_choice)}")
        print()
        print("You Won!")
        user_wins += 1

    # If draw then do this

    if user_choice.upper() == comp_choice:
        chances -= 1
        print(f"You {choice_Dict.get(user_choice.upper())}\nComputer {choice_Dict.get(comp_choice)}")
        print("Draw")
        draws = 0
        draws += 1

    # How does the computer win
    if user_choice.upper() == 'P' and comp_choice == 'S':

        print(f"You {choice_Dict.get(user_choice.upper())}\nComputer {choice_Dict.get(comp_choice)}")

        print()

        print("Computer Won!")
        comp_wins += 1

    if user_choice.upper() == 'R' and comp_choice == 'P':

        print(f"You {choice_Dict.get(user_choice.upper())}\nComputer {choice_Dict.get(comp_choice)}")
        print()

        print("Computer Won!")
        comp_wins += 1

    if user_choice.upper() == 'S' and comp_choice == 'R':

        print(f"You {choice_Dict.get(user_choice.upper())}\nComputer {choice_Dict.get(comp_choice)}")

        print()

        print("Computer Won!")

        comp_wins += 1

# Check who has won alot

if user_wins > comp_wins:
    print(f'Your wins - {user_wins}\nComputer wins - {comp_wins}\nDraws - {draws}')
    print('You won!')


if user_wins == comp_wins:
    print(f'Your wins - {user_wins}\nComputer wins - {comp_wins}\nDraws - {draws}')
    print('You are as smart as the computer!, It is a Tie!')


elif comp_wins > user_wins:
    print(f'Your wins - {user_wins}\nComputer wins - {comp_wins}\nDraws - {draws}')
    print("Computer wins!")




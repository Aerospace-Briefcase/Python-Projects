import random

winning_number = random.randint(1, 9)

chances = 0

for i in range(1,6):


    guessed_number = int(input("Enter the number: "))

    if i == 5:
        if winning_number == guessed_number:
            print('You Won! in 5 chances.')
            break
        if winning_number != guessed_number:
            print('You Lost!')
            break

    if winning_number > guessed_number:
        print("Too low")

    if winning_number < guessed_number:
        print("Too high")

    if winning_number == guessed_number:
        print("You won!" + f" in {i} chances.")
        break





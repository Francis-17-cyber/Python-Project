import random

number_to_guess = random.randint(1, 100)
# loop
try:
    guess = int(input('Guess a number between 1 and 100: '))
except ValueError:
    print('please enter a valid number')

if guess < number_to_guess:
    print('Too low! Try again.')
        
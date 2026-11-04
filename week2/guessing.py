import random as rd

n = rd.randint(1, 100)
guess = 0

while guess != n:
    guess = int(input('Enter your guess (1-100): '))
    print(f'Your guess: {guess}')
    if guess == n:
        print('Congratulations! You guessed the number.')
    elif guess < n:
        print('Too low! Try again.')
    else:
        print('Too high! Try again.')
import random
guess = ''
while guess not in ('heads', 'tails'):
    print('Guess the coin toss! Enter heads or tails:')
    guess = input() # Lacking input validation
toss = random.randint(0, 1) # 0 is tails, 1 is heads

# Code to fix comparing different data types
#if toss == 0:
#    toss = 'heads'
#else:
#    toss = 'tails'


if toss == guess: # Comparing different date types
    print('You got it!')
else:
    print('Nope! Guess again!')
    guess = input() # Lacking input validation
    if toss == guess: # Comparing different date types
        print('You got it!')
    else:
        print('Nope. You are really bad at this game.')
import random
number = random.randint(1,10)
guess = None
guess = int(input("Guess a number between 1 and 10: "))
if guess < number:
        print("Too Low!")
elif guess > number:
        print("Too high!")
else:
        print("Congratulations! You guessed it right.")
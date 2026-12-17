import random

number = random.randint(1,100)
count = 0
n = int(input("Enter number to guess: "))

while(n != number):
    if(n < number):
        n = int(input("Number is greater than your guess. Guess again: "))
    elif(n > number):
        n = int(input("Number is lower than your guess. Guess again: "))
    count+=1

print(f"You guessed {number} correctly. You took {count} tries")
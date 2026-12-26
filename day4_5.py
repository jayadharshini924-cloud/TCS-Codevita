secret_number = 7

print("NUMBER GUESSING GAME")
print("Guess the secret number between 1 and 10.")

guess = int(input("Enter your guess: "))

if guess == secret_number:
    print("Congratulations! Your guess is correct.")
elif guess < secret_number:
    print("Your guess is too low.")
else:
    print("Your guess is too high.")

print("Game Completed!")
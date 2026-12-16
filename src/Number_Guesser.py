from random import randint
number = randint(0, 100)
attempts = 0
while True:
    try:
        user_guess = int(input("What's your guess? "))
        if user_guess > number:
            print("Too big!")
            attempts += 1
            continue
        elif user_guess < number:
            print("Too small!")
            attempts += 1
            continue
        else:
            print(f"You guessed the number {number} correctly in {attempts} attempts.")
            break
    except Exception as e:
        print(f"Error: {e}")
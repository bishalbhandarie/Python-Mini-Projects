def primeComposite():
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))

    prime = []
    composite = []

    def check_prime():
        for i in range(a+1, b):
            count = 0
            for j in range(1, i+1):
                if(i%j == 0):
                    count+=1
                else:
                    continue
            if(count == 2):
                prime.append(i)
            else:
                composite.append(i)
        if prime:
            print("Prime Numbers: ", end = " ")
            for k in prime:
                print(k, end = " ")
        else:
            print(f"No prime numbers between {a} and {b}.", end = " ")
        print()
        if composite:
            print("Composite Numbers: ", end = " ")
            for m in composite:
                print(m, end = " ")
        else:
            print(f"No composite numbers between {a} and {b}.")


    if(a<0 or b<0):
        print("Enter positive number only.")
    elif(a <= 1 or b <= 1):
        print("Unrecognized.")
    elif(a>b):
        a,b = b,a
        check_prime()
    else:
        check_prime()
    print()

def armStrong():
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))

    lst = []

    for i in range(a+1, b):
        x = str(i)
        length = len(x)
        z = 0
        for j in x:
            z = (int(j)**length)+z
        if(z==i):
            lst.append(i)
        else:
            continue

    if lst:
        print(f"The armstrong numbers between {a} and {b} are: ", end =" ")
        for y in lst:
            print(y, end = " ")

    else:
        print(f"No armstrong numbers found between {a} and {b}.")
    print()

def fibonacciSeries():
    n = int(input("Enter the number of terms: "))

    a = 0
    b = 1

    print("Fibonacci Series: ", end = " ")

    for i in range(0, n):
        print(a, end = " ")
        c = a+b
        a = b
        b = c
    
    print()

def triangle_pattern():
    rows = int(input("Enter the number of rows: "))
    for i in range(1, rows+1):
        print(" " * (rows-i), ("*" * (2*i-1)))

def number_guesser():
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
            
while True:
    print("1. Prime Composite Number Displayer")
    print("2. Armstrong Number Displayer")
    print("3. Fibonacci Series Displayer")
    print("4. Triangle Pattern Displayer")
    print("5. Play Number Guessing Game")
    print("6. Exit")
    try:
        user_choice = input("Enter your choice: ")
        if(user_choice == "1"):
            primeComposite()
        elif(user_choice == "2"):
            armStrong()
        elif(user_choice == "3"):
            fibonacciSeries()
        elif(user_choice == "4"):
            triangle_pattern()
        elif(user_choice == "5"):
            number_guesser()
        elif(user_choice == "6"):
            break
        else:
            print("Invalid choice. Try again.")
    
    except Exception as e:
        print(f"Error: {e}")
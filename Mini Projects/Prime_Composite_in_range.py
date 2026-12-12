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


if(a<=1 or b<=1):
    print("Enter valid numbers only.")

elif(a>b):
    a,b = b,a
    check_prime()
else:
    check_prime()

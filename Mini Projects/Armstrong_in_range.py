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
def pattern(n):
    for i in range(1, n + 1):
        for j in range(i):
            print("*","", end="")
        print()
    for i in range(n,0):
        for j in range(i):
           print("*", "", end="")
        print()
n = int(input("enter the limit"))
pattern(n)
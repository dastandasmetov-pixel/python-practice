n = int(input("введите число: "))
if n < 0:
    print("Illegal input")
else:
    b = 0
    while n >= 1:
        n = n / 2
        b += 1
    print(b)
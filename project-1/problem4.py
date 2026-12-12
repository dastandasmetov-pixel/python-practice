a = int(input())
d1 = a % 10
d2 = (a // 10) % 10
d3 = (a // 100) % 10
d4 = (a // 1000) % 10
d5 = a // 10000
even_count = (d1 % 2 == 0) + (d2 % 2 == 0) + (d3 % 2 == 0) + (d4 % 2 == 0) + (d5 % 2 == 0)
print(even_count, 5 - even_count)

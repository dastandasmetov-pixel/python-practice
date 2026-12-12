# a=int(input())
# b=int(input())
# c=int(input())
# if a>=b and a>=c and b>=c:
#     print(c,b,a)
# elif b>=a and b>=c and a>=c:
#     print(c,a,b)
# elif c>=a and c>=b and b>a:
#     print(a,b,c)
# elif a>=b and b<=c and c<=a:
#     print(b,c,a)
# elif a>=b and b<=c and a<=c:
#     print(b,a,c)
# elif b>=a and b>=c and c>=a:
#     print(a,c,b)
a = int(input())
b = int(input())
c = int(input())

print(*sorted([a, b, c]))
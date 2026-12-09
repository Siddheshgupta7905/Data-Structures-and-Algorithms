a = int(input())
b = int(input())
c = int(input())

# code here
if a>=b and a>=c:
    print(a, end='')
elif b>=c and b>=a:
    print(b, end='')
else:
    print(c, end='')
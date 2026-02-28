n = int(input("enter number: "))
c = 0

if n == 0:
    c = 1
else:
 while n > 0:
        n = n // 10
        c = c + 1

print(" number of digits =", c)
a = 5
b = -2
c = 8
d = 12
e = 15
if a > 0 and b > 0:
    print("Condition 1 met: a is positive and b is negative")
elif a%2 != 0 and c < 10:
    print("Condition 1.1 met: a is odd and c is less than 10")
elif c > 10 or d < 15:
    print("Condition 2 met: c is greater than 10 or d is less than 15")
elif not (a < 0):
    print("Condition 3 met: a is not negative")
elif (e % 2 == 0):
    print("Condition 4 met: e is even")
else: 
    print("No conditions met")

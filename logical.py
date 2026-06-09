
"""

1.i gave the two varables a number each: a = 5, b = 10

2.i use if conditional statement to check if a is greater than b
i.i subtract b - a to a sub1 variable.
ii.i printed out a - b = b - a

3.i use if conditional statement to check if b is greater than a
i.i subtract b - a to a sub2 variable.
ii.i printed out b - a = a - b

"""


a = 5
b = 10

if a > b:
    sub1 = b - a
    print(f"{a} - {b} = {sub1}")

elif b > a:
    sub2 = a - b
    print(f"{b} - {a} = {sub2}")


else:
    print("a and b are the same")


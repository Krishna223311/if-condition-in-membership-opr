#if condition by using membership operators
#in, not in
a=[10,20,30,40,50]
if 50 in a:
    print("true")
a=[10,20,30,40,50]
if 50 not in a:
    print("true")
a=[10,20,30,40,50]
if 60 not in a:
    print("true")
a=int(input("enter a value:"))
if 20 in a:
    print("true") ###error
a=[10,20,30,40]
b=int(input("enter value:"))
if b in a:
    print("true")
else:
    print("false")'''


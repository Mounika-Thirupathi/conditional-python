# 1. Find leap year from string input (convert and check).
def fun(s):
    if s%400==0 or s%4==0 and s%100!=0:
        print("leap year")
    else:
        print("not leap year")
s=int(input("enter a year:"))
fun(s)

# 2. Validate triangle with side and angle conditions.
def fun(a,b,c,A,B,C):
    sides=(a+b>c) and (a+c>b) and (b+C>a)
    angles=(A+B+C==180) and (A>0 and B>0 and c>0)
    if sides and angles:
        print("valid triangle")
    if a==b==c:
        print("equilateral")
    elif a==b or a==c or b==c:
        print("isosceles")
    else:
        print("scalene")
a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
A=int(input("enter A value:"))
B=int(input("enter B value:"))
C=int(input("enter C value:"))
fun(a,b,c,A,B,C)

# 3. Classify water usage into categories.
def fun(n):
    if n<0:
        print("invalid usage")
    elif n<5:
        print("bathing")
    elif n==5:
        print("drinking")
    elif n<=20:
        print("daily chaos")
    else:
        print("water wastage")
n=int(input("enter a number:"))
fun(n)

# 4. Simulate basic ATM withdrawal and balance check.
def fun(p,n):
    pin="1234"
    money=10000
    if p==pin:
        if n<=money:
            money-=n
            print(money)
        else:
            print("insufficient balance")
    else:
        print("invalid pin")
p=input("enter pin:")
n=int(input("enter an amount:"))
fun(p,n)

# 5. Calculate electricity bill with conditional slabs.
def fun(n):
    bill=0
    if n<=5:
        bill=n*5
    elif n<=10:
        bill=n*10
    elif n<=20:
        bill=n*20
    else:
        bill=n*50
    return bill
n=int(input("enter a number:"))
print(fun(n))

# 6. Identify strong number (sum of factorials of digits).
import math
def fun(n):
    temp=n
    s=0
    while temp>0:
        digit=temp%10
        s+=math.factorial(digit)
        temp=temp//10
    if s==n:
        return "yes"
    else:
        return "no"
n=int(input("enter a number:"))
print(fun(n))

# 7. Find largest of four numbers using if.
def fun(a,b,c,d):
    if a>=b and a>=c and a>=d:
        print(a)
    elif b>=c and b>=d:
        print(b)
    elif c>=d:
        print(c)
    else:
        print(d)
a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
d=int(input("enter d value:"))
fun(a,b,c,d)

# 8. Print calendar month name from number
def fun(n):
    if n==1:
        print("January")
    elif n==2:
        print("February")
    elif n==3:
        print("March")
    elif n==4:
        print("April")
    elif n==5:
        print("May")
    elif n==6:
        print("June")
    elif n==7:
        print("July")
    elif n==8:
        print("August")
    elif n==9:
        print("September")
    elif n==10:
        print("october")
    elif n==11:
        print("November")
    elif n==12:
        print("December")
    else:
        print("Invalid")
n=int(input("enter a number:"))
fun(n)

# 9. Evaluate a logical expression using if.
def fun(n):
    if n%2==0:
        return "even"
    else:
        return "odd"
n=int(input("enter a number:"))
print(fun(n))

# 10. Check triangle inequality condition.
def fun(a,b,c):
    if (a+b>c) and (b+c>a) and (a+c>b):
        print("valid")
        if a==b==c:
            print("equilateral")
        elif a==b or b==c or c==a:
            print("isoseceles")
        else:
            print("scalene")
    else:
        print("invalid")
a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
fun(a,b,c)
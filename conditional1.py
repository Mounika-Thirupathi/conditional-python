# 1. Check if a number is positive or negative.
def fun(n):
    if n>0:
        return "positive"
    else:
        return "negative"
n=int(input("enter a number:"))
print(fun(n))

# 2. Check if a number is even or odd.
def fun(n):
    if n%2==0:
        return "even"
    else:
        return "odd"
n=int(input("enter a number:"))
print(fun(n))

# 3. Find the largest of two numbers.
def fun(a,b):
    return max(a,b)
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print(fun(a,b))

# 4. Find the smallest of two numbers.
def fun(a,b):
    if a<b:
        return a
    else:
        return b
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print(fun(a,b))

# 5. Check if a year is a leap year.
def fun(y):
    if y%400==0 or y%4==0 and y%100!=0:
        return "leap year"
    else:
        return "not leap year"
y=int(input("enter a the year:"))
print(fun(y))

# 6. Check if a number is divisible by 5.
def fun(n):
    if n%5==0:
        return "divisible by 5"
    else:
        return "not divisible"
n=int(input("enter a number:"))
print(fun(n))

# 7.Check if a number is divisible by both 3 and 5.
def fun(n):
    if n%3==0 and n%5==0:
        return "divisible by 3 and 5"
n=int(input("enter a number:"))
print(fun(n))

# 8. Check if a number is within 1 to 100.
def fun(n):
    if n<100:
        return True
    else:
        return False
n=int(input("enter a number:"))
print(fun(n))

# 9. Check if a character is a vowel.
def fun(ch):
    if ch in "aeiou":
        return "vowel"
    else:
        return "not vowel"
ch=input("enter a character:")
print(fun(ch))

# 10. Check if a character is a digit.
def fun(ch):
    if '0'<=ch<='9':
        return "digit"
    else:
        return "not digit"
ch=input("enter a character:")
print(fun(ch))

# 11. Check if a number is single-digit or not.
def fun(n):
    if n<=9:
        return "single digit"
    else:
        return "not single digit"
n=int(input("enter a number:"))
print(fun(n))

# 12. Check if a person is eligible to vote.
def fun(n):
    if n>=18:
        return "eligible"
    else:
        return "not eligible"
n=int(input("enter a number:"))
print(fun(n))

# 13. Check if a number is divisible by 2 or 3.
def fun(n):
    if n%2==0:
        return "divisible by 2"
    else:
        return "divisible by 3"
n=int(input("enter a number:"))
print(fun(n))

# 14. Check if a number is divisible by 7 but not by 5.
def fun(n):
    if n%7==0 and n%5!=0:
        return True
    else:
        return False
n=int(input("enter a number:"))
print(fun(n))

# 15. Check if temperature is below freezing point.
def fun(temp):
    if temp<0:
        return "below freezing"
    else:
        return "above freezing"
temp=float(input("enter a temperature:"))
print(fun(temp))

# 16. Compare two variables and print which is greater.
def fun(a,b):
    if a>b:
        return a
    else:
        return b
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print(fun(a,b))

# 17. Print grade based on marks using if-else ladder.
def fun(n):
    if n>=80:
        print("A")
    elif n>=60:
        print("B")
    elif n>=50:
        print("c")
    elif n>=40:
        print("D")
    else:
        print("F")
n=int(input("enter a number:"))
fun(n)

# 18. Print if a number is in range 10 to 20
def fun(n):
    if 10<n<20:
        return True
    else:
        return False
n=int(input("enter a number:"))
print(fun(n))

# 19. Print if a number is not in range 10 to 20.
def fun(n):
    if n<10 or n>20:
        return True
    else:
        return False
n=int(input("enter a number:"))
print(fun(n))

# 20. Find the absolute value of a number using conditions.
def fun(n):
    if n<0:
        n=-n
    return n
n=int(input("enter a number:"))
print(fun(n))

# 21. Check if number is multiple of 10.
def fun(n):
    if n%10==0:
        return True
    else:
        return False
n=int(input("enter a number:"))
print(fun(n))

# 22. Classify person as child, teenager or adult.
def fun(n):
    if n<14:
        print("child")
    elif n>=18:
        print("adult")
    else:
        print("teenager")
n=int(input("enter a number:"))
fun(n)

# 23. Check if number is three-digit.
def fun(n,s):
    c=0
    while n>0:
        digit=n%10
        c+=1
        n=n//10
    if c==s:
        return "yes"
    else:
        return "no"
n=int(input("enter a number:"))
s=int(input("enter a number:"))
print(fun(n,s))

# 24. Compare age of two people
def fun(s1,s2):
    if s1>s2:
        return s1
    else:
        return s2
s1=int(input("enter a value:"))
s2=int(input("enter a value:"))
print(fun(s1,s2))

# 25. Check if number is less than 1000 and divisible by 11.
def fun(n):
    if n<1000 and n%11==0:
        print(n)
n=int(input("enter a number:"))
fun(n)

# 26. Check if number lies between two given numbers.
def fun(n):
    if 10<=n<20:
        return n
n=int(input("enter a number:"))
print(fun(n))

# 27. Check if both numbers are even.
def fun(a,b):
    if a%2==0 and b%2==0:
        return "even"
    else:
        return "odd"
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print(fun(a,b))

# 28. Check if number is non-zero and negative.
def fun(n):
    if n!=0 and n<0:
        return "yes"
    else:
        return "no"
n=int(input("enter a number:"))       
print(fun(n))

# 29. Print if number is zero, negative or positive.
def fun(n):
    if n==0:
        print("zero")
    elif n<0:
        print("negative")
    else:
        print("positive")
n=int(input("enter a number:"))
fun(n)

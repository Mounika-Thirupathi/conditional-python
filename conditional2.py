# 41. Find largest among three numbers using nested if.
def fun(a,b,c):
    if a>b and a>c:
        print("a is greater",a)
    elif b>a and b>c:
        print("b is greater",b)
    else:
        print("c is greater",c)
a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
fun(a,b,c)

# 42. Find smallest among three numbers using nested if.
def fun(a,b,c):
    if a<b and a<c:
        print("a is smallest",a)
    elif b<a and b<c:
        print("b is smallest",b)
    else:
        print("c is smallest",c)
a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
fun(a,b,c)

# 43. Check if triangle is equilateral, isosceles or scalene.
def fun(a,b,c):
    if a==b==c:
        print("equilateral")
    elif a==b or a==c or b==a or b==c:
        print("isosceles")
    else:
        print("scalene")
a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
fun(a,b,c)


# 44. Check if a number is Armstrong (3-digit only).
def fun(n):
    temp=n
    power=0
    while temp>0:
        digit=temp%10
        power+=digit**3
        temp=temp//10
    if power==n:
        print("Armstrong")
    else:
        print("not Armstrong:")
n=int(input("enter a number:"))
fun(n)

# 45. Check if a number is prime.
def fun(n):
    if n<=1:
        return "not prime"
    for i in range(2,n):
        if n%i==0:
            return "not prime"
        else:
            return "prime"
n=int(input("enter a number:"))
print(fun(n))

# 46. Use nested if to classify number (positive/negative/zero).
def fun(n):
    if n==0:
        return "zero"
    elif n>0:
        return "positive"
    else:
        return "negative"
n=int(input("enter a number:"))
print(fun(n))

# 47. Print week day using elif ladder
def fun(s):
    if s==1:
        return "Monday"
    elif s==2:
        return "Tuesday"
    elif s==3:
        return "Wednesday"
    elif s==4:
        return "Thursday"
    elif s==5:
        return "Friday"
    elif s==6:
        return "Saturday"
    elif s==7:
        return "Sunday"
    else:
        return "invalid input"
s=int(input("enter a number:"))
print(fun(s))

# 48. Check eligibility for scholarship (based on marks & income).
def fun(n,m):
    if n>80 and m<10000:
        return "eligible"
    else:
        return "not eligible"
n=int(input("enter a number:"))
m=int(input("enter a number:"))
print(fun(n,m))

# 49. Check driving license eligibility (age & test).
def fun(n,m):
    if n>18 and m=="pass":
        return "eligible"
    else:
        return "not eligible"
n=int(input("enter a number:"))
m=input("enter a string:")
print(fun(n,m))

# 50. Create calculator using if-elif.
def fun(a,b,c):
    if c==1:
        print("Addition",a+b)
    elif c==2:
        print("subtraction",a-b)
    elif c==3:
        print("multiplication",a*b)
    elif c==4:
        print("division",a//b)
    elif c==5:
        print("modulo division",a%b)
    elif c==6:
        print("exponential",a**b)
    else:
        print("error")
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print("\nChoose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Integer Division")
print("5. Modulus")
print("6.exponential")
c=int(input("enter a choice:"))
fun(a,b,c)

# 51. Check voting eligibility based on age and nationality.
def fun(n,s):
    if n>=18 and s=="Hindu":
        return "eligible"
    else:
        return "not eligible"
n=int(input("enter age:"))
s=input("enter a string:")
print(fun(n,s))

# 52. Use multiple ifs to check divisibility by 2, 3, 5.
def fun(n):
    if n%2==0:
        return "divisible by 2"
    elif n%3==0:
        return "divisible by 3"
    else:
        return "divisible by 5"
n=int(input("enter a number:"))
print(fun(n))

# 53. Find if a year is century year.
def fun(year):
    if year%100==0:
        return "century year"
    else:
        return "not century year"
year=int(input("enter a year:"))
print(fun(year))

# 54. Check if number is palindrome (without string)
def fun(n):
    temp=n
    rev=0
    while temp>0:
        digit=temp%10
        rev=rev*10+digit
        temp=temp//10
    if rev==n:
        return "palindrome"
    else:
        return "not palindrome"
n=int(input("enter a number:"))
print(fun(n))

# 55.Use conditions to assign grade based on percentage.
def fun(n):
    if n>=80:
        return "A"
    elif n>=70:
        return "B"
    elif n>=60:
        return "C"
    elif n>=50:
        return "D"
    else:
        return "F"
n=int(input("enter a number:"))
print(fun(n))

# 56. Classify employee based on experience.
def fun(n):
    if n==1:
        print("fresher")
    elif n<=5:
        print("Junior")
    else:
        print("Senior")
n=int(input("enter a number:"))
fun(n)

# 57. Compare three values using if-elif-else.
def fun(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
a=int(input("enter a value:"))
b=int(input("enter b value:"))
c=int(input("enter c value:"))
print(fun(a,b,c))

# 58. Find max and min from three values using logic.
def fun(l):
    m=s=l[0]
    for i in l:
        if i>m:
            m=i
        else:
            s=i
    return m,s
l=list(map(int,input("enter a number:").split()))
print(fun(l))

# 59. Identify shape based on sides (if-else).
def fun(n):
    if n==3:
        print("triangle")
    elif n==4:
        print("square or rectangle")
    elif n==5:
        print("pentagon")
    elif n==6:
        print("Hexagon")
    else:
        print("invalid")
n=int(input("enter a number:"))
fun(n)

# 60. Classify number as even, odd, or divisible by 5.
def fun(n):
    if n%5==0:
        print("divisible by 5")
    elif n%2==0:
        print("even")
    else:
        print("odd")
n=int(input("enter a number:"))
fun(n)

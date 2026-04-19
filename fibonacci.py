Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=0
b=1
print(a)
0
print(b)
1
for i in range(2,10):
    temp=a+b
    a=b
    b=temp
    print(temp)

    
1
2
3
5
8
13
21
34
#factorial of a no.
f=1
a=5
if a<0:
    print("factorial not find")
elif a==0:
    print("factorial of a is 1")
else:
    for i in range(1,a+1):
        f=f*1
        print("factorial of a is ",f)

        
factorial of a is  1
factorial of a is  1
factorial of a is  1
factorial of a is  1
factorial of a is  1
#swapping of a two number
a=int(input("enter a number"))
enter a number3
b=int(input(enter a number "))
            
SyntaxError: unterminated string literal (detected at line 1)
b=int(input("enter a number "))
            
enter a number 
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    b=int(input("enter a number "))
ValueError: invalid literal for int() with base 10: ''

b=int(input("enter a number "))

            
enter a number 5
c=a
            
a=b
            
b=c
            
print("the value of a",a)
            
the value of a 5
print("the value of b",b)
            
the value of b 3


#reversal of string
            
string="Welcome to Prajakta's World"
            
a=string.split()
            
print(a)
            
['Welcome', 'to', "Prajakta's", 'World']
a=a.[-1: :-1]
            
SyntaxError: invalid syntax
a=a[-1: :-1]
            
print(a)
            
['World', "Prajakta's", 'to', 'Welcome']
str="".join(a)
            
print(str)
            
WorldPrajakta'stoWelcome


#prime number
            
no=19
            
for i in range(2,no):
            if no % i==0"
            
SyntaxError: unterminated string literal (detected at line 2)
            if no % i==0:
            
SyntaxError: unexpected indent
if no % i==0:
            print("no is not prime")
else:
    print(prime)

    
Traceback (most recent call last):
  File "<pyshell#55>", line 4, in <module>
    print(prime)
NameError: name 'prime' is not defined. Did you mean: 'print'?
print("prime")
prime

no=19
no=20
for i in range(2,no):
    if no % i==0:
         print("no is not prime")
else:
    print("prime")

    
no is not prime
no is not prime
no is not prime
no is not prime
prime


#armstrong number

number=int(input("enter the number"))
enter the number
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    number=int(input("enter the number"))
ValueError: invalid literal for int() with base 10: ''
number=int(input("enter the number"))
enter the number121
sum=0
order=len(str(number))
Traceback (most recent call last):
  File "<pyshell#73>", line 1, in <module>
    order=len(str(number))
TypeError: 'str' object is not callable
order=len(number)
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    order=len(number)
TypeError: object of type 'int' has no len()
order=len(string(number))
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    order=len(string(number))
TypeError: 'str' object is not callable
str=""
order=len(str(number))

Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    order=len(str(number))
TypeError: 'str' object is not callable



#call by value and call by reference

def edtech(string):
    string="welcome to prajakta's world"
    print("inside",string)
    string="GL"
    print("outside",string)
    edtech(string)

    

def edtech(string):
    string="welcome to prajakta's world"
    print("inside",string)
    string="GL"
    print("outside",string)
    edtech(string)

    
# call by reference

def edtech(set):
    set.add(56)
    print("inside",set)
    set1={23,45,67,89}
    edtech(set1)
    print("outside",set1)

    


#second largest no in the list
    
list1=[34,7,15,56,9]
list1.sort()
print(list1)
[7, 9, 15, 34, 56]
print(list1[-1])
56
print(list1[-2])
34


#pattern programming

rows=7
for i in range(7):
    for j in range(i):
        print(i,end="")
     print("")
     
SyntaxError: unindent does not match any outer indentation level
for i in range(7):
    for j in range(i):
        print(i,end="")

print("")

SyntaxError: invalid syntax
for i in range(7):
    for j in range(i):
        print(i,end="")
    print("")

    

1
22
333
4444
55555
666666
for i in range(5):
    for j in range(5):
        print(*,end="")
    print("")
            
SyntaxError: Invalid star expression
for i in range(7):
    for j in range(7):
        print("#",end="")
    print("")

            
#######
#######
#######
#######
#######
#######
#######
for i in range(7):
...     for j in range(i):
...         print("#",end="")
...     print("")
... 
...             

#
##
###
####
#####
######
>>> 
>>> 
>>> #pascal triangle
...             
>>> 
>>> rows=5
...             
>>> for i in range(rows):
...             print(' '*(rows-1),end='')
...             print(' '.join(map(str,str(11**i))))
... 
...             
    Traceback (most recent call last):
  File "<pyshell#135>", line 3, in <module>
    print(' '.join(map(str,str(11**i))))
TypeError: 'str' object is not callable
>>> 
>>> 
>>> #matrix multiplication
...             
>>> import numpy as np
>>> a=np.array([[2,4,5],[4,6,7]])
>>> b=np.array([[3,4,7],[4,9,2],[3,8,9]])
>>> c=np.dot(a,b)
>>> print(c)
[[ 37  84  67]
 [ 57 126 103]]

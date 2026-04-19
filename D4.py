Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #calculator using if else
... 
... def add (a,b):
...     print(a+b)
... def sub(a,b):
...     print(a-b)
... def mul(a,b):
...     print(a*b)
... def div(a,b):
...     print(a/b)
... print("please select operation:\n"
...      "1.Addition \n"
...      "2.Substration \n"
...      "3.Multiplication \n"
...      "4.Division \n")
... sel=int(input("select an option from [1-4]:"))
... a=int(input("enter the first number:"))
... b=int(input("enter the second number:"))
... if sel==1:
...     print(a,"+" ,b, "=" ,add(a,b))
... elif sel==2:
...     print(a,"-" ,b, "=" ,sub(a,b))
... elif sel==3:
...     print(a,"*" ,b, "=" ,mul(a,b))
... elif sel==4:
...     print(a,"/" ,b, "=" ,div(a,b))
... else:

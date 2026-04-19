Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
print("prajakta")
prajakta
print("mul:",3*2)
mul: 6
print("div:"4/3)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("div:",4/3)
div: 1.3333333333333333
#its a just command
print("hey i'm a good girl \n and this mes is viewer is also a good girl")
hey i'm a good girl 
 and this mes is viewer is also a good girl
print("hey i'm a "good girl"\n and this mes is viewer is also a good girl")
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("hey i'm a \"good girl\" \n and this mes is viewer is also a good girl")
hey i'm a "good girl" 
 and this mes is viewer is also a good girl
print("hey i'm a 'good girl' \n and this mes is viewer is also a good girl")

hey i'm a 'good girl' 
 and this mes is viewer is also a good girl
print("hey",3,4,sep="~")
hey~3~4
print("hey",3,4,sep="~" end="009")
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("hey",3,4,sep="~", end="009")
hey~3~4009
>>> a=10
>>> print(a)
10
>>> a=10
>>> b=20
>>> print(a,b)
10 20
>>> print(a+b)
30
>>> print("type of a is:",type=(a))
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    print("type of a is:",type=(a))
TypeError: print() got an unexpected keyword argument 'type'
>>> print("type of a is:",type(a))
type of a is: <class 'int'>
>>> print("type of a is:",type=(a))
... 
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    print("type of a is:",type=(a))
TypeError: print() got an unexpected keyword argument 'type'
>>> b1="prajakta"
>>> print("type of b1 ",type(b1))
type of b1  <class 'str'>
>>> list1=[1,2,3,["prajuu","rugg"],[3.3,6.7]]
>>> print(list1)
[1, 2, 3, ['prajuu', 'rugg'], [3.3, 6.7]]
>>> tuple1=[1,2,3,("prajuu","rugg"),(3.3,6.7))
SyntaxError: closing parenthesis ')' does not match opening parenthesis '['
>>> tuple1=(1,2,3,("prajuu","rugg"),(3.3,6.7))
>>> print(tuple1)
(1, 2, 3, ('prajuu', 'rugg'), (3.3, 6.7))
>>> dict1={name="prajuu",age=19,canvote=true}
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> dict1={name="prajuu",age=19,canvote=true}
... 
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> 
>>> 
>>> 
>>> 
===================================================================== RESTART: Shell ====================================================================

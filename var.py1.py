Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
if=5
SyntaxError: invalid syntax
elif=5
SyntaxError: invalid syntax
b=10
print(b)
10
>>> del a
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    del a
NameError: name 'a' is not defined
>>> del b
>>> print(b)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    print(b)
NameError: name 'b' is not defined
>>> first name="srinu"
SyntaxError: invalid syntax
>>> first_name="srinu"
>>> print(first_name)
srinu
>>> firstname="srinu"
>>> print(firstname)
srinu
>>> a=2,3,4,5,6,7,8,9
>>> print(a)
(2, 3, 4, 5, 6, 7, 8, 9)
>>> a,b,c,=2,3,4
>>> print(a,b,c)
2 3 4
>>> a=4,b=9
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> a=4;b=7
>>> print(a+b)
11
>>> a,b,c=2,3,4,5,6,7,8,9
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a,b,c=2,3,4,5,6,7,8,9
ValueError: too many values to unpack (expected 3, got 8)
>>> a=b=c=10
>>> print(a,b,c)
10 10 10
>>> a=2,3,4,5,6,7,8,9,10
>>> print(a)
(2, 3, 4, 5, 6, 7, 8, 9, 10)

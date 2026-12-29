Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operators
#arthematic
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a//b)
0
print(a/b)
0.5
print(a**b)
16
print(a%b)
2




#assinment
#assinment
a=4
b=6
print(a+=)
SyntaxError: invalid syntax
a+=b
a
10
a-=b
a
4
a*=b
a
24
a//=b
a
4
a/=b
a
0.6666666666666666
a**=b
a
0.08779149519890257

a%=b
a
0.08779149519890257

a=3
b=5
b+=4
b
9
b-=4
b
5
b*=4
b
20
b//=4
b
5
b/=4
b
1.25
b%=4
b
1.25

#comparision
a=6
b=8
a<b
True
a>b
False
b>a
True
b<a
False
a!=b
True
a<=b
True
a==b
False
a=5
b=5
a==b
True


#logical
a=3
b=5
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False

a<b or b>a
True
a<=b or b>=a
True
a!=b or a==b
True

a<b not b>a
SyntaxError: invalid syntax
not true
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> not True
False
>>> not False
True
>>> 
>>> #identify
>>> a=4
>>> type(a) is int
True
>>> type(a) is not int
False
>>> type(a) is not float
True
>>> type(a) is float
False
>>> type(a) is not bool
True
>>> type(a) is bool
False
>>> type(a) is str
False
>>> type(a) is not str
True
>>> 
>>> 
>>> #membership
>>> a=1,2,3,4,5,6,7,8,9,10
>>> 10 in a
True
>>> 11 in a
False
>>> 12 not in a
True
>>> 12 in a
False
>>> 6 in a
True

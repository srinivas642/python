Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
a
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    a
NameError: name 'a' is not defined
=
a="python"
len(a)
6
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1

#count
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("twinkle)
        
SyntaxError: unterminated string literal (detected at line 1)
a.count("twinkle")
        
2
a.count("i")
        
3
a.count("star")
        
1
a.count(" ")
        
3

#find()
        
a="python"
        
a.find("y")
        
1
a[1]
        
'y'
a.find("k")
        
-1
b="hello"
        
b.find("l")
        
2
b[2:4]
        
'll'

#escape sequences
        
#\n->new line
        
#\t->tab space
        
a="name\nmobileno\tmailid\naddress"
        
print(a)
        
name
mobileno	mailid
address
a="name:srinivas\nmobileno:9441531511\tmailid:srinivaskaranki34@gmail.com\naddress:vjw
        
SyntaxError: unterminated string literal (detected at line 1)
a="name:srinivas\nmobileno:9441531511\tmailid:srinivaskaranki34@gmail.com\naddress:vjw"
        

#replace
        
a=
        
SyntaxError: invalid syntax
a="wait until you succeed
        
SyntaxError: unterminated string literal (detected at line 1)
a"wait until you succeed"
        
SyntaxError: invalid syntax
a="wait until you succeed"
        
a.replace("wait,"work")
          
SyntaxError: unterminated string literal (detected at line 1)

#uppear()
          
a="codegnan"
          
a.uppear()
          
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    a.uppear()
AttributeError: 'str' object has no attribute 'uppear'. Did you mean: 'upper'?
a.upper()
          
'CODEGNAN'
a.lower()'CODEGNAN'
          
SyntaxError: invalid syntax
a.lower()
          
'codegnan'
c=
          
SyntaxError: invalid syntax
c="python"
          
c.upper(0)
          
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    c.upper(0)
TypeError: str.upper() takes no arguments (1 given)
c[0].upper()
          
'P'
#capitalize()
          
c.capitalize()
          
'Python'
d="python course"
          
d.tittle()
          
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    d.tittle()
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
d.title()
          
'Python Course'
e="i am in class"
          
e.title()
          
'I Am In Class'






a="data"
          
a.isupper()
          
False
a.islower()
          
True
a.isdigit()
          
False
a.isalpha()
          
True
a=1234
          
a.isdigit
          
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    a.isdigit
AttributeError: 'int' object has no attribute 'isdigit'
b=
          
SyntaxError: invalid syntax
b="1234"
          
b.isdigit
          
<built-in method isdigit of str object at 0x0000017988C7E4F0>
b.isdigit()
          
True
c=
          
SyntaxError: invalid syntax
c="data science"
          
c.isalpha()
          
False
d="pythoncourse"
          
d.isalpha()
          
True
a="hello"
          
a.isalphanum()
          
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    a.isalphanum()
AttributeError: 'str' object has no attribute 'isalphanum'. Did you mean: 'isalnum'?
b="srinu1234"
          
b.isalnum()
          
True
c="srinu@123"
          
c.isalnum
          
<built-in method isalnum of str object at 0x0000017988CA47B0>
c.isalnum()
          
False

a="java"
          
a.startswith("j")
          
True
a.endswith("a")
          
True
a.startswith("g")
          
False

#strip
          
#lstrip(),rstrip()
          
a="        srinu       "
          
a.strip()
          
'srinu'
a.lstrip()
          
'srinu       '
a.rstrip()
          
'        srinu'

#split()
...           
>>> a="python java c c++"
...           
>>> a.split()
...           
['python', 'java', 'c', 'c++']
>>> b="i am learning data science"
...           
>>> b.split()
...           
['i', 'am', 'learning', 'data', 'science']
>>> 
>>> #join()
...           
>>> 
>>> a="vja","hyd","vza"
...           
>>> "".join(a)
...           
'vjahydvza'
>>> " ".join(a)
...           
'vja hyd vza'
>>> b="data"
...           
>>> "k".join(b)
...           
'dkaktka'
>>> c="data","science"
...           
>>> "k".join(c)
...           
'datakscience'
>>> d="srinivas
...           
SyntaxError: unterminated string literal (detected at line 1)
>>> d="srinivas"
...           
>>> "k".join(d)
...           
'skrkiknkikvkaks'

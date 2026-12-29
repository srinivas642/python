Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#
#list[]
a[3,6.7,"srinu",3+9j,True,False]
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a[3,6.7,"srinu",3+9j,True,False]
NameError: name 'a' is not defined
a=[3,6.7,"srinu",3+9j,True,False]
print(a)
[3, 6.7, 'srinu', (3+9j), True, False]
type(a)
<class 'list'>
b=7.8
type(b)
<class 'float'>
c=[6.8]
type(c)
<class 'list'>

  


#append
a=[11,12,13]
a.append(15)
a
[11, 12, 13, 15]
[11,12,13,14,15]
[11, 12, 13, 14, 15]
a.append([16,17)]
SyntaxError: closing parenthesis ')' does not match opening parenthesis '['
a.append([16,17])
a
[11, 12, 13, 15, [16, 17]]

#extend
a=["python","course"]
a.extend(["data","science"])
a
['python', 'course', 'data', 'science']


#insert()
b=["apple","mango"]
b.insert(1,"banana")
b
['apple', 'banana', 'mango']


#index
a=["c","c++","java","python"]
a.index("java")
2
a.find("c++")
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    a.find("c++")
AttributeError: 'list' object has no attribute 'find'


#sort
a=[6,5,4,2,9,0,1]
a.sort()
a
[0, 1, 2, 4, 5, 6, 9]
a=["srinu","pandu"]
a.sort()
a
['pandu', 'srinu']


#reverse
a=["mumbai","punjab","banglore","rajastan"]
a.reverse()
a
['rajastan', 'banglore', 'punjab', 'mumbai']
b=[8,7,5,3,2,0,9]
b.reverse()
b
[9, 0, 2, 3, 5, 7, 8]

#pop()
a=["core","software","government"]
a.pop(3)
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    a.pop(3)
IndexError: pop index out of range
a.pop(2)
'government'
>>> a
['core', 'software']
>>> #remove
>>> a.remove("core")
>>> a
['software']
>>> 
>>> #copy
>>> a=["copy","paste","remove"]
>>> a.copy()
['copy', 'paste', 'remove']
>>> b=a
>>> b
['copy', 'paste', 'remove']
>>> 
>>> #clear
>>> a.clear()
>>> a
[]
>>> c=[]
>>> c.append("data")
>>> c
['data']
>>> c.extend("python","course")
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    c.extend("python","course")
TypeError: list.extend() takes exactly one argument (2 given)
>>> 
>>> #count
>>> a=["sweety","bangaram","bujji"]
>>> len(a)
3
>>> b="bujji"
>>> len(b)
5
>>> c=["sweety"]
>>> len(c)
1
>>> a.count("bujji")
1

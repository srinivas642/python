Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets{}
a={3,6.7,"course",7+9j,"True","False"}
print(a)
{'True', (7+9j), 3, 'course', 6.7, 'False'}
type(a)
<class 'set'>
b={6,8,9,5,4,2,1}
print(b)
{1, 2, 4, 5, 6, 8, 9}

 
#add
a={10,20,30,40}
a.add(50)
a
{40, 10, 50, 20, 30}


#subset
a={1,2,3,4,5,6,7,8}
b={5,6,7,8}
a.issubset(b)
False
b.issubset(a)
True



#superset
a={3,4,5,6,7,8}
b={6,7,8}
a.issuperset(b)
True
b.issuperset(a)
False


#union
a={10,11,12,13,14,15,}
b={14,15,16,17,18}
a.union(b)
{10, 11, 12, 13, 14, 15, 16, 17, 18}


#intersection
a={2,3,4,5,6,7,8}
b={1,5,3,2,6,8}
a.intersection(b)
{2, 3, 5, 6, 8}
a={"srinu","karanki","pandu"}
b={"apple","karanki","pandu","grapes"}
a.intersection(b)
{'karanki', 'pandu'}


#diffrence
a={3,4,5,6,7,8,9}
b={6,7,8,9,10,11}
a.difference(b)
{3, 4, 5}


#update
a={5,6,7,8,9,10}
b={7,8,9,10,11,12}
a.update(b)
a
{5, 6, 7, 8, 9, 10, 11, 12}
a
{5, 6, 7, 8, 9, 10, 11, 12}
b.update(a)
b
{5, 6, 7, 8, 9, 10, 11, 12}
b
{5, 6, 7, 8, 9, 10, 11, 12}
{'karanki', 'pandu'}
{'karanki', 'pandu'}


#symmetric-diffrence
a={5,6,7,8,9,10}
b={8,9,10,11,12,13}
a.symmetric_difference(b)
{5, 6, 7, 11, 12, 13}
#delete same values of 2 varibels


#update
a={2,3,4,5,6,7}
b={1,2,3,4,5,6}
a.difference_update(b)
a
{7}
a
{7}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6}
anytime update set
SyntaxError: invalid syntax


#intersection_update
a={5,6,7,8,9,10}
b={1,2,3,4,5,6,7}
a.intersection_update(b)
a
{5, 6, 7}
b.intersection_update(a)
b
{5, 6, 7}


#symmetric difference update
a={1,2,3,4,5,}
b={4,5,6,7,8}
a.symmetric_difference_update(b)
a
{1, 2, 3, 6, 7, 8}
b.symmetric_difference_update(a)
b
{1, 2, 3, 4, 5}
#same values delete and update


#copy
a={1,2,3,4,5,6,7}
a.copy()
{1, 2, 3, 4, 5, 6, 7}

#pop
a={1,2,3,4,5,6,7}
a.pop()
1
a
{2, 3, 4, 5, 6, 7}

#remove
a={4,5,6,7,9}
a.remove(6,7)
Traceback (most recent call last):
  File "<pyshell#108>", line 1, in <module>
    a.remove(6,7)
TypeError: set.remove() takes exactly one argument (2 given)
>>> a.remove(6)
>>> a
{4, 5, 7, 9}
>>> 
>>> 
>>> #discard
>>> a={3,4,5,6,7}
>>> a.discard(6)
>>> a
{3, 4, 5, 7}
>>> #clear
>>> a.clear()
>>> a
set()
>>> b.add(40)
>>> b
{1, 2, 3, 4, 5, 40}
>>> 
>>> 
>>> #isdisjoint
>>> a={1,2,3,4,5,6,7}
>>> b={6,7,8,9,1,2,3}
>>> a.isdisjoint(b)
False
>>> a={1,2,3,4}
>>> b={5,6,7,8}
>>> a.isdisjoint(b)
True
>>> # used diffrent values
>>> 
>>> 
>>> #length
>>> a={1,2,3,4,5,6}
>>> leb(a)
Traceback (most recent call last):
  File "<pyshell#136>", line 1, in <module>
    leb(a)
NameError: name 'leb' is not defined. Did you mean: 'len'?
>>> len(a)
6
>>> 

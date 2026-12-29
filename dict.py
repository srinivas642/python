Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict{}
a={"year":2026,"month":"dec","date":4}
print(a)
{'year': 2026, 'month': 'dec', 'date': 4}
type(a)
<class 'dict'>
b={"name","year","month}
   
SyntaxError: unterminated string literal (detected at line 1)
#same of 2 dict and set {} but : is main for dict
   

#keys
   
a={"name":"srinu","course":"python"}
   
a.keys()
   
dict_keys(['name', 'course'])
#values
   
a.values()
   
dict_values(['srinu', 'python'])
#items
   
a.items()
   
dict_items([('name', 'srinu'), ('course', 'python')])
#update
   
a={"colour":"white","food":"biriyani"}
   
a.update({"drink":"maaza"})
   
a
   
{'colour': 'white', 'food': 'biriyani', 'drink': 'maaza'}
a.update({"fruit":"banana","diesert":"ice cream"})
   
a
   
{'colour': 'white', 'food': 'biriyani', 'drink': 'maaza', 'fruit': 'banana', 'diesert': 'ice cream'}
#we cant apply multiple flower brackets .only one in many updates
   
#setdefault
   
a={"time":5,"hour":2}
   
a.setdefault(13,"min")
   
'min'
a
   
{'time': 5, 'hour': 2, 13: 'min'}
a.setdefault("min",12)
   
12
a
   
{'time': 5, 'hour': 2, 13: 'min', 'min': 12}
#we can pass the key and values normally & only one key and value
   
#pop
   
a={"name":"pandu","city":"vizag","country":"india"}
   
a.pop("city")
   
'vizag'
a.pop()
   
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop(1)
   
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    a.pop(1)
KeyError: 1
a.pop("vizag")
   
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    a.pop("vizag")
KeyError: 'vizag'

#popitem
   
a={"name":"pandu","program":"code"}
   
a.popitem()
   
('program', 'code')
a
   
{'name': 'pandu'}
#used to remove element without key and value use()
   
#get
   
a={"name":"pandu","email":"srinivaskaranki@gmail.com"}
   
a.get("mail")
   
a
   
{'name': 'pandu', 'email': 'srinivaskaranki@gmail.com'}
a["name"]
   
'pandu'
a["email"]
   
'srinivaskaranki@gmail.com'


#copy
   
a={"date":4,"day":"fri","month":"dec"}
   
a.copy()
   
{'date': 4, 'day': 'fri', 'month': 'dec'}
#clear
   
a.clear()
   
a
   
{}




a={"names":["srinu","pandu","kalyan"],"cities":["vjw","chennai","hyd"]}
   
print(a)
   
{'names': ['srinu', 'pandu', 'kalyan'], 'cities': ['vjw', 'chennai', 'hyd']}
type(a)
   
<class 'dict'>
a.keys()
   
dict_keys(['names', 'cities'])
a.values()
   
dict_values([['srinu', 'pandu', 'kalyan'], ['vjw', 'chennai', 'hyd']])
a.items()
   
dict_items([('names', ['srinu', 'pandu', 'kalyan']), ('cities', ['vjw', 'chennai', 'hyd'])])
>>> #help square bracket add multiple values
...    
>>> 
>>> 
>>> a={"name":"pandu","year":2026,"name":"pandu"}
...    
>>> print(a)
...    
{'name': 'pandu', 'year': 2026}
>>> a={"name":"pandu","year":2026,"name":"srinu"}
...    
>>> print(a)
...    
{'name': 'srinu', 'year': 2026}
>>> a={"name1":"pandu","year":2026,"name2":"srinu"}
...    
>>> print(a)
...    
{'name1': 'pandu', 'year': 2026, 'name2': 'srinu'}
>>> 

>>> 
>>> 
>>> a={"city":"vizag","state":"telangana"}
...    
>>> len(a)
...    
2
>>> a.count("state")
...    
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    a.count("state")
AttributeError: 'dict' object has no attribute 'count'
>>> a.index("city")
...    
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    a.index("city")
AttributeError: 'dict' object has no attribute 'index'

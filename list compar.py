#list comp
#every list comphranison
#can be rereturn as a for loop,but every for loop cant be rerturn in list compharsion
'''a=["codegnan","python","course"]'''
#print(a.upper())

'''b=str(a)
print(b.upper())'''

'''b=[]
for i in a:
    b.append(i.upper())
print(b)

     for i in a:
         print(i.upper(),end=" ")'''



#list comprehension
#syntax
#a=[expr for var in collection/range]
'''b=[i.upper() for i in a]
print(b)'''

'''a=["apple","banana","grapes"]
b=[i.title() for i in a]
print(b)'''

'''a=[1,2,3,4,5,6,8,12,13]
#[1,4,16,25,36,64,144,169]
b=[i*I for i in a]
b=[i**2 for i in a]
b=[pow(i,2) for i in a]
print (b)'''

'''range(16)
a=int(input())
[for i in range (a)]
print(a)'''

'''a=[i for i in range(16) if i%2==0]
print(a)'''
"odd notequal too"

'''a=[i**2 for i in range(16) if i%2!=0]
print(a)'''

'''a=["banana","mango","grapes","kiwi","dragon","berry"]
b=[i for i in a if "a" in i]
print(b)'''

#no-elif usage in list comprehension
'''range(21)
a=[i*2 if i%2==0 else i*5 for i in range(21)]
print(a)'''

a=[1,2,3,4,5]
b=[5,4,3,2,1]
#[6,6,6,6]
c=[a[i]+b[i] for i in range(5)]

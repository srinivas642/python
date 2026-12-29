#conditions
#1)if
#2)elif        #if conditon by using comparision opareators  
#3)else
#many ways     if,if-else,if-elif-else,if-elif,multiple-elif,multiple-if,nested-if
#<>,<=,>=,!=,==

'''a=4
b=8
if a<b:
    print("true")'''

'''a=4
b=8
if a>b:
    print("true")'''

'''a=8
b=10
if a!=b:
    print("not equal")'''

'''a=20
b=20
if a==b:
    print("equal")'''


'''a=int(input("a value"))
b=int(input("b value"))
if a>b:
    print("less")'''

'''a=int(input("a value"))
if a>40:
    print("greater")'''

'''a="python"
if a!="java":
    print("match")'''
#we use string also

#if condition by using logical operators
#and,or,not and=all are true
'''a=5
b=10
if a<b and b>a:
    print("true")'''

'''a=7
b=11
if a<=b and b>=a:
    print("true")'''

'''a=15
b=20
if a!=b and b==a:
    print("true")'''

#or any one true
'''a=8
b=12         
if a<b or b>a:
    print("true")'''

#not


'''a=10
b=20
if not a<b:
    print("true")'''

'''a=10
b=20
if not a>b:
    print("true")'''

'''a=10
b=20
if not a>b and b<a:
    print("true")'''

#runtime
'''a=int(input("enter the value"))
b=9
if a>b:
    print("pandu")'''


 
#if-condition by using identify operators
#is,isnot
'''a=5
if type(a) is int:
    print("it is int")'''

'''a=5
if type(a) is not int:
    print("it is int")'''

'''a=int(input("enter the value"))
if type(a) is int:
    print("true")'''

#if-condition by using membership operators
#in,notin

'''a=[2,3,4,5,6,7,8,9,10]
if 10 in a:
    print("true")'''


'''a=[2,3,4,5,6,7,8,9,10]
if 20 in a:
    print("true")'''

'''a=[2,3,4,5,6,7,8,9,10]
if 20 not in a:
    print("true")'''

#runtime
'''a=int(input("value"))
if 30 in a:
    print(a)''' #error

'''a=[2,3,4,5,6,7,8,9,10]
b=int(input("value"))
if b in a:
    print("the value is",b)'''


#if else
#comparision oparetor
'''a=3
b=6
if a<b:
    print("less")
else:
    print("true")'''

'''a=3
b=6
if a>b:
    print("less")
else:
    print("true")'''

'''a=3
b=6
if a==b:
    print("less")
else:
    print("true")'''
    
#and
'''a=2
b=4
if a<b and b>a:
    print("true")
else:
    print("false")'''
    
#or

'''a=3
b=6
if a<b or b>a:
    print("less")
else:
    print("true")'''
    
#not

'''a=3
b=6                                                                                                                                                   
if not a>b:
    print("less")
else:
    print("true")'''
#identify
#is

'''a=3
if type(a) is int:
    print("true")
else:
    print("false")'''

#isnot
'''a=3
if type(a) is not int:
    print("true")
else:
    print("false")'''

#membership    
#in
'''a=[2,3,4,5,6,7]
if 5 in a:
    print("pandu")
else:
    print("srinivas")'''

#not in
    
'''a=[2,3,4,5,6,7]
if 5 not in a:
    print("pandu")
else:
    print("srinivas")'''


#voting
'''age=eval(input("enter age"))
if age>=18:
    print("eligible")
else:
    print("not eligible")'''

#even or add
'''num=eval(input())
if num%2==0:
    print("even")
else:
    print("odd")'''

#leap year

'''year=eval(input("enter a year"))
if year %4==0:
    print("is a leap year")
else:
    print("is not leap year")'''

#vowels

'''a=["a","e","i","o","u"]
letter=input("enter the letter")
if letter in a:
    print("it is vowel")
else:
    print("it is not vowel")'''
    
#guest code
'''a=str(input())
b="guest"
c="srinu"
if a==c:
    print("welcome",c)
else:
    print("welcome",b)'''
    

'''=["srinu","dhanush","pooja","kusuma"]
a=input("enter the name").lower()
if a in names:
    print("welcome",a)
else:
    print("welcome guest")'''

#if-elif-else and multiple-elif
'''a=8
b=10
if a>b:
    print("greater")
elif a<b:
    print("greater")
else:
    print("less")'''

#comparision
'''a=7
b=11
if a>b:
    print("true")
elif a<b:
    print("true")
elif a!=b:
    print("false")
else:
    print("pandu")'''

#logical
'''a=8
b=10
if a<b and a>b:
    print("true")
elif a<=b or a>=b:
    print("true")
elif not a>b:
    print("false")
else:
    print("true")'''

#identify
'''a=6
if type (a) is int:
    print("true")
elif type (a) is not int:
    print("false")'''

#membership
'''a=[2,3,4,5,6,7,8]
if 3 in a:
    print("pandu")
elif 5 not in a:
    print("srinu")
else:
    print("true")'''

#bakery
'''a=int(input())
if a==1200:
    print("redvelvent cake")
elif a==1000:
    print("almond cake")
elif a==800:
    print("choclate cake")
elif a==600:
    print("butterscotch cake")
else:
    print("cake is not availble")'''

#pizza
'''a=str(input())
if a=="bbq":
    print(1000)
elif a=="crispy chicken pizza":
    print(800)
elif a=="panner pizza":
    print(600)
elif a=="corn pizza":
    print(400)
elif a=="french fries&coke":
    print(200)
else:
    print("ma daggara ledhu")'''


#multiple_if
a=5
b=10
if a<b:
    print("true")
if a>b:
    print("false")
if a!=b:
    print("not equal")

'''a=8
b=3
if a<b:
    print("true")
if a>b:
    print("false")
if a!=b:
    print("not equal")'''

a=8
b=3
if a<b:
    print("true")
elif a>b:
    print("false")
if a!=b:
    print("not equal")

#logical
'''a=8
b=7
if a>b and a<b:
    print("yes")
if a>=b or b>=a:
    print("no")
if not a>b:
    print("oh no")'''

#membership
'''a=[2,3,4,5,6,7,8]
if 10 in a:
    print("hi")
if 11 not in a:
    print("bye")'''
        
#






#example
''' age=int(input("enter age"))
marks=int(input("enter marks"))
attendence=int(input("enter attendence"))
if age>=18:
    print("eligible for schlorship")
if marks>=80:
    print("eligible for college")
if attendence>=75:
    print("eligible for classes")'''

#nestedif
'''a=4
b=8
if a>b:
    print("hello")
    if b<a:
        print("hi")'''

'''a=11
b=10
if a==b:
    print("less")
    if b>a:
        print("greater")'''

'''a=4
b=8
if a<b:
    print("less")
    if b==a:
        print("hero")
    else:
        print("greater")'''


'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("hero")
else:
     print("greater")'''
       

'''a=4
b=8
if a<b:
    print("less")
    if b>a:
        print("hero")
    else:
        print("heroine")
else:
    print("director")'''

#social media login
'''username=str(input("enter username"))
password=str(input("enter password"))
if username=="srinivas":
             print("login sucessfull")
             if password==1234:
                 print("login failed")'''
             
            
            

#oops-object oriented programing system --it program is used oraganize the
#code by
#using classes and objects--code modern,reusability
# class---it is blueprint of object 
#object----it instance of the class

# oops history--1989-1991
#python 2x--2000-multiple inheritance
#python -2008-constructor descrutor


# four pillars:
# 1.inheritance-child can accesss parent class
# 2.encapsulation-data hiding
# 3.polymorphism-one form many WORKS
# 4.data abstraction-DATA BINDING


# PROCEDURAL  ORIENTED  PROGRAMMING SYSTEM       |OBJECT ORIENTED PROGRAMMING SYSTEM
# 1.IT IS HARD TO WRITE AND UNDERSTAND           |1.IT IS EASY TO WRITE AND UNDERSTAND                               |
#                                                |     
#  2.IT IS NOT APPLILABLE TO REAL-WORLD          |2.IT IS APPLIABLE TO REAL WORLD                                    |     
#                                                |     
# 3.DATA HIDING AND DATA SECURITY IS NOT POSSIBLE|3.DATA HIDING AND SECURITY IS POSSIBLE     
#                                                |     
#   4.IT IS  HARD TO MAINTAIN                    | 4. IT IS EASY TO MAINTAIN  
#                                                |     
#                                                |     

# IN PYTHON IS EVERYTHING IS AN OBJECT 100%


# SYNTAX:

# class class_name():
#     statement/expression
#object
##
##class suriya():
##      saro=[1,2,3]
##      def asdf():
##         return   "this is class"
##
##obj1=suriya
##print(obj1.saro)
##print(obj1.asdf())
##
##aa=suriya
##print(aa.saro)
##
##
##obj2=aa.asdf
##print(aa()) #<__main__.suriya object at 0x000002EA63131BE0>
##
##obj3=suriya
##print(obj3)#<class '__main__.suriya'>

##class ansari():
##     for i in "karthikeyan`":
##         print(i)
##vivek=ansari()


##class mask():
##    
##    a=int(input("enter a mark:"))
##    if a>=35 and a<=69:
##        print("just pass")
##    elif a>=70 and a<=89:
##        print("average student")
##    elif a>=90:
##        print("topper student")
##    else:
##        print("you are fail")
##eee=mask()




##constructor--->it excutes automatically when the object created
##normally it's intialize the value to variables
##

##class vinnarasi():
##    def shalini(self):
##        print("sunil is taking a class-constructor")
##obj1=vinnarasi()
##
##obj1.shalini()



##class sunil():
##    def __init__(self):
##        print("hi,hello")
##vj=sunil()

#overidding
##a=10
##b=23
##c=33
##a=21
##c=44
##print(a,b,c)
##

##class leo():
##    def __init__(sss):
##        print("this is first constructor")
##    def __init__(asdf):
##        print("this is second constructor")
##
##parthiban=leo()

##class madheeswar():
##    def vijay(self):
##        print("he is the cm of tn")
##    def vijay(self):
##        print("he is the samrat of box office collection")
##ss=madheeswar()
##ss.vijay()





##
###constructor--types of arguments
###position--->
##class devara():
##    def __init__(self,name1,name2):
##        print(name1,name2)
##sea=devara("ntr","pushparaj")

#default---->
##class jiiva():
##    def __init__(self,a,b,c=10):
##        print(a+b*c)
##
##jithan=jiiva(10,3,55)


#keyworded argument
##
##class kavin():
##    def __init__(self,a,b,c):
##        print(a,b,c)
#singless=kavin("gopi",c="sunil",b="mask")
#singless=kavin(c="sunil",b="mask","srivalli") #error


##aribitary argument:
##class leo():
##    def __init__(self,*a):
##        print(a)
##parthiban=leo("leodas,elisadas,harlod das,antony das")


##key-worded-aribitary argument:
##class vijay():
##    def __init__(self,**kwargs):
##        print(kwargs)
##thalapathy=vijay(action="theri",humour="nanban",thriller="thuppaki")

#self--it is default parameter used in classes
#and it is refers to the current instance of the object
##
##class dhoni():
##    def __init__(self):
##        self.vc="viratkohli"
##        opener="rohitsharma"
##    def sky(self):
##        print(self.vc)
##        print(opener)#error---not used default parameter like self
##
##
##hardhik=dhoni()
##hardhik.sky()


##class dhoni():
##    def __init__(self):
##        self.vc="viratkohli"
##        self.opener="rohitsharma"
##    def sky(self):
##        print(self.vc)
##        print(self.opener)
##
##
##hardhik=dhoni()
##hardhik.sky()

#destructor--->it will automatically excutes from the object is deleted
#uses:
#1.closing files properly
#2,closing the database server
#3.clean filles and folder
##
##class ponniyanselvan():
##    def __init__(self):
##        print("it will automatically excutes from the object is created")
##    def __del__(self):#destructor
##        print("it will automatically excutes from the object is deleted")
##adithiyakarikalan=ponniyanselvan()
##
##adithiyakarikalan.__del__()
######
##del adithiyakarikalan
####
##adithiyakarikalan2=ponniyanselvan()



#inheritance---->one class [child/dervied/sub-class] can access the
#method and properties of another  class[parent/base/super-class]...
#uses--->
#avoids duplicates
#code reusability
#hierachy inheritance






##class parents():
##    a={"name":"gandhi","age":51,"role":"secretundergroundofficer"},["name"]
##    def funcc(self):
##        
##        for i in range(1,13):
##            if i%3==0:
##                print(i)
##class child():
##    def func1(self):
##        print("this is child class")
##obj1=child()
##obj1.func1()
###obj1.funcc()
##obj2=parents()
##obj2.funcc()
    
        


#types:
#1.single-level-inheritance:the chid can access the parent properties
##class parents():
##    a={"name":"gandhi","age":51,"role":"secretundergroundofficer"},["name"]
##    def funcc(self):
##        
##        for i in range(1,13):
##            if i%3==0:
##                print(i)
##class child(parents):
##    def func1(self):
##        print("this is child class")
##obj1=child()
##obj1.func1()
##obj1.funcc()
##print(obj1.a)

#example2
##
##class appa():
##    def asdf(assss):
##        print("ithu appa sothu")
##
##class paiyan(appa):
##    def zxcv(msld):
##        pass
##samantha=paiyan()
##samantha.asdf()

#multi-level inheritance--->the child can acceess the two parent class
##class thatha():
##    a="mask"
##    def powerhouse(self,c,b):
##        return c,b
##class appa(thatha):
##    def deva(self):
##        print("intha deva pathi therichu iruthu-um en kitta vilayadi iruka")
##
##class paiyan(appa):
##    def daha(self):
##        print("anna eppadi irukeenga anna")


##        
##coolie=paiyan()
##coolie.deva()
##print(coolie.powerhouse('deva',"loki"))
##print(coolie.a)
######
##coolie.daha()


##obj2=appa()
##print(obj2.a)
##print(obj2.powerhouse("dayal","rajsekar"))
##
##obj2.daha()


#multiple inheritance--->child can access all family members class
##class granfather():
##    def vivek(asdf):
##        print(True+True)
##
##class father():
##    def vinnarasi(zxcv):
##        i=2
##        while i<=10:
##            if i%2==0:
##                print(i)
##            i+=1
##
##class mother():
##    def shalini(qwer):
##        a={"name":"vikram","team":"blacksquad"}
##        print(a)
##        print(a.keys())
##        print(a.values())
##        print(a.items())
##        
##       
##        
##class elderbrother():
##           def karthi(bnmc):
##               print("this my biscuit")
##class youngerbrother(granfather,father,mother,elderbrother):
##    def ansari(asdf):
##        print(" i need that biscuit")
##
##revi=youngerbrother()
##revi.ansari()
##revi.karthi()
##revi.shalini()
##revi.vivek()
##revi.vinnarasi()






##MRO------>METHOD RESOLUTION ORDER IT IS ORDER IN PYTHON WHICH HELPS
##UNDERSTAND ORDER OF THE CLASSES IN PYTHON, INHERITANCE
##IT FOLLOWS C3 LINEAR ALGORITHM TO GIVE THE STRUCTURE FLOW CLASSES

#helps classes excutation,methods and attributes and mainly used
#hierachy inheritance
#methods---function
#attributes---variables

##class A():
##    def asdf(self):
##        print('classA')
##class B(A):
##    def mask(self):
##        print("classB")
##class C(A):
##    def kavin(self):
##        print("classC")
##class D(B,C):
##    def loki(self):
##        print("class D")
##obj1=D()
##print(D.mro())
##print(D.__mro__)
##print(help(obj1))



#hiearchy inheritance:two or more child class  can acccess by parent class
##class appa():
##    def biscuit(self):
##        self.elderboy=1
##        self.youngerboy=2.0
##class elderone(appa):
##    def roman(self):
##        self.biscuit()
##        print(f"i am elderboy i have {self.elderboy} biscuit ")
##class youngerone(appa):
##    def johncena(self):
##        self.biscuit()
##        print(f"i am youger boy i have a {self.youngerboy} biscuit ")
##undertaker=elderone()
##undertaker.roman()
##
##kane=youngerone()
##
##kane.johncena()



##class sakthi():
##    a={1,2,3,(90,80,70),False}
##    def vel(self):
##        print(0o1)
##class jaisuriya(sakthi):
##       pass
##class abul(sakthi):
##    pass
##vishal=abul()
##vishal.vel()
##print(vishal.a)
##
##radhika=jaisuriya()
##print(radhika.a)
##radhika.vel()

#hybrid---->two or more inheritance used in program is called hybrid

##
##class A1():
##    b="youth"
##class B1(A1):
##    print("hi kener is acting in youth")
##class C1(A1):
##    print("there 3 heriones in that flim")
##class D1(B1,C1):
##    print("sirai herione was acted in youth")
##
##youth1=D1
##
##
##print(youth1.b)
##print(youth1.mro())
####print(youth1.__mro__)
##print(help(youth1))









#using super()method
##class mask():
##    a={1,2,3,4,5,6}
##    def __init__(self):
##        print("hi hello welcome")
##
##class task(mask):
##    def __init__(self):
##        print(True+False+True+False+True)
##class flask(task):
##    def __init__(self):
##        
##        print("this is last")
##obj1=flask()

##

#it is python built-in method or function .it used to access
#the parent/base class without overidding
#methods from child/dervied class....


##class mask():
##    a={1,2,3,4,5,6}
##    def __init__(self):
##        
##        print("hi hello welcome")
##
##class task(mask):
##    def __init__(self):
##        super().__init__()
## 
##        print(True+False+True+False+True)
##class flask(task):
##    def __init__(self):
##        
##        print("this is last")
##        super().__init__()
##        
##obj1=flask()
##
##



#using constructor and method using multi-level inheritance
##class thirupachi():
##    def samy(self):
##        print("the there god song playing that will disturb my mind")
##class pattasubalu(thirupachi):
##    def samy(faf):
##        print("intha balu pesa mattan pattasu tha pesum")
##        for i in [11,"str",{1,2,3},[13,55,666,77],True,20.0,{"name":"sun"},10j,None,("EEE","ece","cse")]:
##            print(i)
##        super().samy()
##            
##
##
##class newyear(pattasubalu):
##    def samy(fahhh):
##        
##        a=1900
##        print(a%4==0 and a%100!=0,a%400==0)
##        if (a%4==0 and a%100!=0) or a%400==0:
##            print(a,"leap year")
##        else:
##            print(a,"not a leap year")
##        super().samy()
##
##gvprakash=newyear()
##gvprakash.samy()
##print(help(gvprakash))
        

#using constructor and method using multiple inheritance
##
##class dhanush():
##    def __init__(self):
##        print("i am actor,director,singer,lycrist,dancer")
##
##    def moon(self):
##        print("hi11111")
##class simbu(dhanush):
##    def __init__(self):
##        super().__init__()
##
##        for i in range(11):
##            print(i,"x 5=",i*5)
##    def moon(self,a,b):
##        print(a,b)
##        
##        super().moon()
##        
##class sk(dhanush):
##    def __init__(self):
##        super().__init__()
##        print('this is 100 table')
##
##        for i in range(1,11):
##            print(i,"x 100=",i*100)
##    def moon(self):
##        print("00000001111010101010")
##        super().moon(10,20
##                     )
##
##    
##        
##class pradeep(sk,simbu):
##    
##    def __init__(self):
##        super().__init__()
##        for i in range(11,16):
##            print(i,"---->",chr(i))
##    def moon(self):
##        print("welcome to vj siddhu vlogs")
##        super().moon()
##obj1=pradeep()
##obj1.moon()









#without using symbols we can achieve the operator method

#print(10+20)
##print(int.__add__(10,30))
##print(str.__add__("str","30"))
##print(int.__sub__(20,10))
##print(int.__mul__(10,30))
##print(int.__truediv__(10,30))
####
##print(int.__floordiv__(10,30))
##print(int.__mod__(10,30))
##print(int.__eq__(10,30))
##print(int.__gt__(10,30))
##print(int.__lt__(10,30))


##
##def  sunil(a,b,c):
##    
##    sess=a+b+c
##    
##    obj2=a*b*c
##    return sess,obj2
##
##print(sunil(20,20,20))


##def vinn(a=None,b=None,c=None):
##    if a is not None and b is not None and c is not None:
##        print(a+b+c)
##        
##    elif a is not None and b is not None:
##        print(a*b)
##        
##    elif a is not None:
##        print(a**120)
##        
##        
##    else:
##        print("blah blah")
##        
##vinn(213,20,30)
##vinn(5,"vishal")
##vinn(12)
##vinn()



##
##class mask():
##    def __init__(self,n,j):
##        self.a=n
##        self.b=j
##        
##        
##    def __add__(self,others):
##        return mask(self.a +others.a,self.b+others.b)
##    def __sub__(self,others):
##        return mask(self.a-others.a,self.b-others.b)
##    def __pow__(self,others):
##        return mask(self.a**others.a,self.b**others.b)
##    
##        
##    def __str__(self):
##        return f"({self.a}, {self.b})"
##    
##
##obj1=mask(10,44)
##obj2=mask(33,66)
##
##print("addition:",obj1+obj2)
##print("subtraction:",obj1-obj2)
##print("power :",obj1**obj2)
##


##print(10**2)




#getter and setter---->


##class Student:
##    def __init__(self):
##        self._name = "Sunil"   # protected variable
##
##    # Getter method
##    def get_name(self):
##        return self._name
##obj = Student()
##print(obj.get_name())   # Access private/protected variable via getter



##class Student:
##    def __init__(self):
##        self._name = ""   # protected variable
##
##    # Setter method
##    def setsss_name(self, name):
##        if len(name) > 2:   # simple validation
##            self._name = name
##        else:
##            print("Name too short!")
##
##obj = Student()
##obj.setsss_name("madheeswar")    # Setter updates the value
##print(obj._name)         # Access updated value



##class qw12():
##   
##    def set_name(self,asd):  #setter method
##        self.__name=asd
##    def get_name(saro):  #getter method
##        return saro.__name
##    def display(self):
##        print("My name is :",self.get_name())
##
##obj1=qw12()
##obj1.set_name("govindaraj")
##obj1.display()


##@property and @setter in Python
##@property → Used to create a getter.
##You can access a method like a variable.
##@<property>.setter → Used to create a setter.
##You can update a value safely with validation
##
##class zxcv():
##    def __init__(self):
##        self._age=4
##        
##    @property
##    def age(self):
##        print("getter method called!!!")
##        return self._age
##    
##    @age.setter
##    def age(self,sd):
##        self._age=sd
##
##        if sd>=18:
##            print("setter method called!!!",sd)
##        else:
##            print("not authorized",sd)
##       
##obj=zxcv()
##print(obj.age)
##
##obj.age=19


##
###Data Abstraction---->>>>is used to hide the internal
##implementations ...only showing the essential features ..




#ABC--->>>Abstract Base Class
##

from abc import ABC,abstractmethod

class abstarct_class(ABC):
    @abstractmethod
    def abstract_method(self):
        pass
        a=20
        print("data added" if (a>=10) else "sorry")
    @abstractmethod
    def deepak(self):
        print("welcome guys!!!!")
##
##obj=abstarct_class()
##obj.abstract_method()
##obj.deepak()



##
##
##class access_abstract(abstarct_class):
##    def abstract_method(self):
##        super().abstract_method()
##        print("hello")
##    def deepak(self):
##        super().deepak()
##        print("deepak")
##
##jk=access_abstract()
##jk.abstract_method()
##jk.deepak()

##


from abc import ABC,abstractmethod
##class vehicle(ABC):
##     @abstractmethod
##     def car(self):
##         print("Ferrari")
##
####obj=vehicle()
####obj.car()
##
####
####
##class custom_vehicle(vehicle):
##     def car(self):
##         super().car()
##         print("Thar")
##
##obj=custom_vehicle()
##obj.car()
##



##class bankings(ABC):
##    @abstractmethod
##    def balance(self):
##        
##        self.balance=5000
##    def checkbalance(self):
##        self.pin="1234"
##
##class withdraw(bankings):
##    def balance(self):
##        super().balance()
##        self.amount=int(input("enter you amount:"))
##        if self.amount>self.balance:
##                        print("insufficient balance:")
##        else:
##            print(self.amount,"amount taken thank you")
##    
##    def checkbalance(self):
##        self.userpinss=input("enter you pin:")
##        super().checkbalance()
##
##        if self.userpinss==self.pin:
##           
##            print("your balance is:",self.balance)
##        else:
##            print("wrong",self.userpinss)
##obj1=withdraw()
##obj1.balance()
##obj1.checkbalance()
##
##
##
##
##























#polymorphism----->same methods(name) different behaves based on arguments.. 

#poly---two or many
#morphism--->forms

##1.method overloading
##2.method overridding
##3.operator overload

#2.method overridding---->
##a=20
##b=20
##c=40
##a=77
##a=98
##d=77
##c=a
##a=33
##a=44
##print(c)
##print(a)


##class master():
##    def work(tf):
##        print("hi hello")
##
##    def work(guy):
##        print("tata "* True)
##
##obj1=master()
##obj1.work()

##
##class master():
##    def work(tf):
##        print("hi hello")
##class bhavani(master):
##
##    def work(guy):
##        super().work()
##
##        print("tata "* True)
##        
##obj1=bhavani()
##obj1.work()









###1.method overloading--->it does not support pre-built in the python
#we  want import dispatch
##
##from multipledispatch import dispatch
##
##class koo():
##    @dispatch(int)
##    def overload1(self,a):
##        print(a)
##
##    @dispatch(int,int,int)
##    def overload1(self,a,b,c):
##        print(a,b,c)
##    
##    @dispatch(int,int)
##    def overload1(self ,a,b):
##        print(a,b)
##    @dispatch(int,str)
##    def overload1(self,a,b):
##        print(a*b)
##obj1=koo()
##obj1.overload1(20,30,40)
##obj1.overload1(10,20)
##obj1.overload1(30,"str")
##obj1.overload1(33)


#duck typing---->allows objects different classes to object
#work on same time
#if they have same method or function name
##class dog():
##    def sound(self):
##        print("bark bark")
##
##class cat():
##    def sound(self):
##        print("meow meow")
##def animal_make(self):
##    self.sound()
##
##
##
##d=dog()
##c=cat()
##animal_make(d)
##animal_make(c)







#encapsulation--->it is the process of hiding the data and access
#only through the controlled methods
##class Bank:
##     def __init__(self):
##         self.__balance = 0
##
##     def deposit(self, amount):   
##         self.__balance += amount
##         return self.__balance
##
##     def get_balance(self):
##         return self.__balance
##
##obj = Bank()
##print(obj.__balance)
##print(obj.deposit(2000))
##print(obj.get_balance())
##
##
##
##name mangling--->optional
##obj = Bank()
##print(obj.deposit(2000))
##print(obj.get_balance())
##print(obj._Bank__balance)

#1. Public Access Specifier------->
##
##class qwer():
##     def ragu(self,dept):
##         self.dept="IT"
##         print(self.dept)
##         self.specification=dept #cse
##         return self.specification
##
##     def saro(self):
##         print(self.specification)
##
##sd=qwer()
##print(sd.ragu("CSE"))
##sd.specification="ECE"
##print(sd.specification)
##sd.saro()
##















   

#2. Private Access Specifier (__)
##
##class kavin():
##     def zxcv(self,name):
##         self.__data=name  #private variable
##         print(self.__data)
##
##     def __ghjk(self):   #private method
##
##         print("Private method")
##
##     def wer(self):
##         print(self.__data)
##         self.__ghjk()
##class asdf(kavin):
##    def asd(aaa,ygu):
##        print(aaa.__data)
##        
##ty = kavin()
##ty.zxcv("salman")
##ty.wer()
##
##ty.__ghjk()     #❌ ERROR
##print(ty.__data)  #❌ ERROR
##ty=asdf()
##ty.asd("logesh")
##
##
##print(ty._kavin__data)
##ty._kavin__ghjk()









### 🔐 Name Mangling in Python


# 👉 *Name mangling is the process of internally
#renaming private attributes by prefixing them with `_ClassName`.*

# ---

# ### 🔄 How it Works:

# If you write:

# ```python
# class kavin():
#     def __init__(self):
#         self.__data = 100
# ```

# Python internally converts:

# ```python
# __data  ➝  _kavin__data
# ```

# ---

# ### 💻 Example:

# ```python
##class kavin():
##     def __init__(self):
##         self.__data = 100
##
##obj = kavin()
##
####print(obj.__data) #❌ ERROR
##print(obj._kavin__data)   # ✅ Works
# ```

# ---

# ### ✅ Output:

# 100


# ### 🔍 Why Name Mangling?

# * Prevents **accidental access**
# * Avoids **name conflicts in inheritance**
# * Gives a form of **data hiding**



# ### 🧠 Important Rule:

# | Type    | Syntax   | Converted Name     |
# | ------- | -------- | ------------------ |
# | Private | `__data` | `_ClassName__data` |


# 👉 *Name mangling is Python’s way of renaming private variables to `_ClassName__variable` to prevent direct access.*


#3.procted--------->

##
##class dina():
##     def _zxcv(self):
##         print("hello time is ticking")
##
##class sanjay(dina):
##     def kesav(self):
##         self._zxcv()
##        
##obj = sanjay()
##obj.kesav()      # recommended
##obj._zxcv()      # allowed but not recommended



# 🐒 Monkey Patching – Definition

# 👉 Monkey patching is the process of modifying or
#replacing methods/attributes of a class
# or module at runtime (after it is created).

##class vanan():
##     def saro(self):
##         print("Everything goes well!!!!!!")
##
##def kiran():
##    print([12,23,34])

##vanan.saro = kiran   # monkey patch
##vanan.saro()
##obj=vanan()
##obj.saro()




##from math import sqrt
####
##print(sqrt(49))
##
##sqrt = lambda qwer: qwer+qwer
####
##print(sqrt(81))



# | Type      | Syntax   | Access Level      |
# | --------- | -------- | ----------------- |
# | Public    | `name`   | Anywhere          |
# | Protected | `_name`  | Class + subclass  |
# | Private   | `__name` | Only inside class |


##class Demo:
##     def show(self):
##         print("Original method")
##
##def new_show():
##     print( "Modified method")

##Monkey patching
##Demo.show = new_show
##Demo.show()

##obj = Demo()
##print(obj.show())




#getter and setter---->


##class Student:
##    def __init__(self):
##        self._name = "Sunil"   # protected variable
##
##    # Getter method
##    def get_name(self):
##        return self._name
##obj = Student()
##print(obj.get_name())   # Access private/protected variable via getter


##
##class Student:
##    def __init__(self):
##        self._name = ""   # protected variable
##
##    # Setter method
##    def setsss_name(self, name):
##        if len(name) > 2:   # simple validation
##            self._name = name
##        else:
##            print("Name too short!")
##
##obj = Student()
##obj.setsss_name("vinnarasi")    # Setter updates the value
##print(obj._name)         # Access updated value



##class qw12():
##   
##    def set_name(self,asd):  #setter method
##        self.__name=asd
##    def get_name(saro):  #getter method
##        return saro.__name
##    def display(self):
##        print("My name is :",self.get_name())
##
##obj1=qw12()
##obj1.set_name("govindaraj")
##obj1.display()


##@property and @setter in Python
##@property → Used to create a getter.
##You can access a method like a variable.
##@<property>.setter → Used to create a setter.
##You can update a value safely with validation

##class zxcv():
##    def __init__(self):
##        self._age=4
##        
##    @property
##    def age(self):
##        print("getter method called!!!")
##        return self._age
##    
##    @age.setter
##    def age(self,sd):
##        self._age=sd
##
##        if sd>=18:
##            print("setter method called!!!",sd)
##        else:
##            print("not authorized",sd)
##       
##obj=zxcv()
##print(obj.age)
##
##obj.age=17


##
###Data Abstraction---->>>>is used to hide the internal
##implementations ...only showing the essential features ..




#ABC--->>>Abstract Base Class
##

##from abc import ABC,abstractmethod
##class abstarct_class(ABC):
##    @abstractmethod
##    def abstract_method(self):
##        pass
##        a=20
##        print("data added" if (a>=10) else "sorry")
##    @abstractmethod
##    def deepak(self):
##        print("welcome guys!!!!")
##
##obj=abstarct_class()
##obj.abstract_method()
##obj.deepak()



##
##
##class access_abstract(abstarct_class):
##    def abstract_method(self):
##        super().abstract_method()
##        print("hello")
##    def deepak(self):
##        super().deepak()
##        print("deepak")
##
##jk=access_abstract()
##jk.abstract_method()
##jk.deepak()

##


##from abc import ABC,abstractmethod
##class vehicle(ABC):
##     @abstractmethod
##     def car(self):
##         print("Ferrari")
##
####obj=vehicle()
####obj.car()
##
####
####
##class custom_vehicle(vehicle):
##     def car(self):
##         super().car()
##         print("Thar")
##
##obj=custom_vehicle()
##obj.car()
##


##
##class bankings(ABC):
##    @abstractmethod
##    def balance(self):
##        
##        self.balance=5000
##    def checkbalance(self):
##        self.pin="1234"
##
##class withdraw(bankings):
##    def balance(self):
##        super().balance()
##        self.amount=int(input("enter you amount:"))
##        if self.amount>self.balance:
##                        print("insufficient balance:")
##        else:
##            print(self.amount,"amount taken thank you")
##    
##    def checkbalance(self):
##        self.userpinss=input("enter you pin:")
##        super().checkbalance()
##
##        if self.userpinss==self.pin:
##           
##            print("your balance is:",self.balance)
##        else:
##            print("wrong",self.userpinss)
##obj1=withdraw()
##obj1.balance()
##obj1.checkbalance()





























##
##Instance Method
##Works with object (self)
##Python

##class Student:
##    def show(self):
##        print("Instance Method")
##
##s = Student()
##s.show()
##
##
##Class Method
##👉 Works with class (cls)
##
#Python
##class Saravanan:
##
##    @classmethod
##    def saro(clses):
##        print(["hello", 67])
##
##obj = Saravanan()
##obj.saro()          # calling using object
##Saravanan.saro()    # calling using class
##
##
##Static Method
##👉 No self, no cls
##✅ Your code (Correct 👌)
##Python
##class saro:
##    @staticmethod
##    def zxc():
##        print("sdf`gh")
##
##d = saro()
##d.zxc()

##
##Instance method → works with object data
##Class method → works with class data
##Static method → utility function










##
##class Student:
##    school = "ABC School"
##
##    def __init__(self, name):
##        self.name = name
##
##    def show(self):              # instance
##        print(self.name)
##
##    @classmethod
##    def school_name(cls):        # class
##        print(cls.school)
##
##    @staticmethod
##    def greet():                 # static
##        print("Welcome")
##
##s = Student("Sunil")
##
##s.show()
##Student.school_name()
##s.greet()



##
##import smtplib #simple mail transfer protocol library---->
##
##sender_mail = "sunilbharathimss@gmail.com"
##receiver_mail = ["salinithangaraj635@gmail.com","karthikeyan0510m@gmail.com","vinnarasij99@gmail.com","k.ansarideveloper@gmail.com","vipvivek9952@gmail.com"]
##password = "create your password"   
##
##server = smtplib.SMTP("smtp.gmail.com", 587)
##server.starttls()
##
##
##
##server.login(sender_mail, password)
##print("Login Successfully!!!!")
##
##subject = "This is Mail from Uniq Tech staff"
##body = "12 clock meeting iruku manager "
##
##message = f"Subject: {subject}\n\n{body}"
##
##server.sendmail(sender_mail, receiver_mail, message)
##print("Mail sent successfully!!!")
##
##server.quit()




#error handling or exceptional handling it used in big projects the errors
#doesn't the afffect the project it doesn't gives errors it's give as
#message the errors....

##Exception handling----->>>>Error Handling

##Types of Error--->>>
##
##1.Syntax Error(Compile time error)
##2.Logical Error
##3.Runtime Error

##a=10
##print(a)
##
##a=10
##b="20"
##print(a+b)

##print(90):
##print(25/0)

##g=[1,2,3]
##print(g[7])

##k=int(input("enter a value:"))
##l=int(input("eneter a balknsy:"))
##
##print(k*l)
##print(10+"ertyu")
##print(12+q)



##print("SARAVANAN")
##
##try:
##
##    print(10/0)
##    #print([1,2,3][2])
##except ZeroDivisionError:
##    print("error: zerodivision")
##
##for i in range(4):
##    print(i)
##
##try:
##    print([1,2,3][2])
##
##except IndexError:
##    print("your searching index is out of stack")
##
##
##for i in range(4):
##    print(i)

##
##try:
##    print("aa"+"2")
##
##except Exception as ee:
##    print("something gone wrong!!",ee)
####    
##else:
##    print((lambda d :d+d)(25))
##finally:
##    def qwer():
##        return (lambda er:print("good Afternoon!!!:",er))
##    qwer()(15)# chaining call
##
##
##for i in {"hello":34,(12,45):"welcome"}:
##        print(i)


##print(10/0)
####print((1.2,3)[5])
##raise IndexError("sri error")
##raise ZeroDivisionError("python is more expensive")
##
##
##age=int(input("enter you age:"))
##if age>=18:
##    print("You are allowed to Vote")
##else:
##    raise ValueError("You are not Authorized to Vote!!1")
##print(4356789)



#generate own custom Error----->>>>>#raise
#warlus
##if (x := 10):
##    print(x) #--->it is assignment operator

##
##class ss_sunil(Exception):
##    pass
##
##class ruku(Exception):
##    pass
##a=10
##if (a!=10): 
##    print("asdfghjk")
##else:
##    raise ruku("everything goes lag")



##
##try:
##    a=10
##    b=0
##    print(a/b)
##except :
##    print("error of the following")



#print(10/0)
##a=int(input("enter a number:"))
##b=int(input("enter a number:"))
##if b==0:
##    print("zero division error:enter a number grater than zero")
##else:
##    print("division",a//b)
##
##for i in range(3):
##    print(i)


#try--->errors comes
#except--->to solve the errors
#else:--->it works when no error in except
#finally--->whatever it happens it always execute

##try:
##    print(10/0)
##except:
##    print("zero division error:enter a number grater than zero")
    
##
##try:
##    print(10/0)
##except Exception as e:
##    print("zero division error:",e)

##try:
##    print(10/0)
##
##except ZeroDivisionError as e:
##    print("zero division error:",e)



##
##try:
##    a=int(input("enter a number:"))
##    b=int(input("enter a number:"))
##
##    print(a/b)
##    a=[1,2,3,45,6]
##    print(a[9])
##
##except Exception as e:
##    print("error:",e)

##
##try:
##    a=int(input("enter a number:"))
##    b=(input("enter a number:"))
##
##    #print(a+b)
##    print(a*b)
##except Exception as ehh:
##    print("error:",ehh)
##else:
##    print("no error in this method")

    
    


##try:
##    a=int(input("enter a number:"))
##    b=(input("enter a number:"))
##    print(a+b)
##    #print(a*b)
##except Exception as ehh:
##    print("error:",ehh)
##else:
##    print("no error in this method")
##
##finally:
##    print("aadiney irupan")

##rows=5
####
##for i in range(1,rows+1):
##    for j in range(rows-i):
##        print(" ",end=" ")
##    for i in range(2*i-1):
##        print('*',end=" ")
##    print()

##import math
##print(math.exp(589898998988455555566666666666666666666666666666666666666666666689999999999995555))












        

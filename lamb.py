##Lambda Function----->>>>

##is a small Anonymous Function.. is used for simple operation..is
##a single line Expression with multiple arguments..
##it has defaultly return

##syntax------->>>>
##variable=lambda argument : Expression
##variable()

##def saro():
##    print("Hello Welcome")
##saro()

##zx=lambda : print("Hello Welcome")
##zx()

##
##df=lambda x : x*x
##print(df(10))

##1.positional argument---->>>>

##def zx():
##    return 10,20
##print(zx())

##cv=lambda name,age,department : f"my name is: {name} and departmentis {department} and my age is {age}"
##
##print(cv("saro",23,"CSE"))

##2.Keyworded--->>

##cv=lambda name,age,department : f"my name is:{name} and departmentis {department}and my age is{age}"
##
##print(cv("saro",department="CSE",age=23))


##3.default Argument---->>>

##fg=lambda a,b=20 :a*b
##print(fg(10))

#4.Arbitary Argument---->>>

##fg=lambda *sd :print(sum(sd))
##fg(10,20,30,40,50)

##5.Arbitary keyworded Argument------>>>>>
##
##fg=lambda **sd :print(sd)
##fg(a=10,b=20,c=30,d=40,e=50)

#iife---->>>>Immediately invoked function Expression---->>>

##print((lambda a : a*a)(10))
#print((lambda *a:min(a))(23,32,12,2,34,22,5))

##a=[12,2,4,5,6,7,8,9]
##
##b=[]
##
##for i in a:
##    df=lambda ad :ad*ad
##    b.append(df(i))
##
##print(b)


##def qwer():
##    return (lambda x,y:x/y)
##
##xc=qwer() #(lambda x,y:x+y)
##print(xc(30,50))



##Chaining Lambda (Lambda inside Lambda)
##
##👉 You can return a lambda from another
##lambda (similar to your previous example)






##add = lambda x: (lambda y: x + y)
##
##result = add(10)(20)
##print(result)
##
##calc = lambda x: (lambda y: (lambda z: x + y + z))
##
##print(calc(10)(20)(30))
##
##
##
##operation = lambda x: (lambda y: (lambda z: x * y + z))
##
##print(operation(2)(3)(4))
##




##
##
##A nested function is a function that is created inside another function
##and can be used only within that outer function.
##Function inside a function = Nested function
##

##def outer():
##    message = "Hello from outer function"
##    print((()))
##    def inner():
##        print(message)   # accessing outer variable
##
##    inner()
##
##outer()
##
##
##def outer():
##    a = 10
##    b = 20
##    print(a,b)
##
##    def inner():
##        print(a + b)
##
##    inner()
##
##outer()






##In Python, scope of variables means where a variable can be
##accessed or used in your program.
##
##Python follows something called the LEGB rule to decide scope:
##L--local scope,E=enclosing scope,G---global scope,B--built-in scope



##🔹 1. Local Scope (L)
##Variables declared inside a function
##Accessible only inside that function


##def my_func():
##    x = 10   # Local variable
##    print(x)
##
##my_func()
##print(x) #❌ Error (outside function)


##global---->it is keyword to access the local variable
##def my_func():
##    global x
##    x = 10   # Local variable
##    print(x)
##
##my_func()
##print(x)






##
##3. Global Scope (G)
##Variables declared outside all functions
##Accessible anywhere in the file


##x = 500000   # Global variable
##
##def show():
##    global x
##    x=1500000
##    print(x)
##
##show()
##
##print(x)


##x = 500000   # Global variable
##
##def show():
##    
##    x=1500000
##    print(x)
##
##show()
##
##print(x)

##
##a={"anasari":30000,"shalini":40000,"vinnarasi":50000}
##
##def salary_increment():
##    
##    globals()["a"]["vinnarasi"]=790000
##    print(a)
##    
##
##salary_increment()
##print(a)



##
##🔹 2. Enclosing Scope (E)
##Variables in nested functions
##Inner function can access outer function variables
##def outer():
##    x = 20   # Enclosing variable
##
##    def inner():
##        print(x)  # Accessing enclosing variable
##
##    inner()
##
##outer()
##print(x)




##nonlocal
##
##Used in nested functions to modify enclosing variables

##def outer():
##    x = 5
##
##    def inner():
##        nonlocal x
##        x += 10
##
##    inner()
##    print(x)
##
##outer() 


##
##Built-in Scope (B)
##Variables/functions that are predefined in Python
##Example: print(), len(), range()
##print(len("hello"))  # len() is built-in

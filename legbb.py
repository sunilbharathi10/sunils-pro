





##
##
##A nested function is a function that is created inside another function
##and can be used only within that outer function.
##Function inside a function = Nested function
##
##
##def outer():
##    message = "Hello from outer function"
##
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
#print(len("hello"))  # len() is built-in




##
##def uppercase(text):
##    return text.upper()
##
##  
##def add_name(text, name):
##    return text + " " + name.upper()
##
##
### Input
##a = input("Enter a name: ")
##
##def xyz():
##    return "sunil"
##
### Function chaining manually
##results = xyz()                 # original function
##asdf = uppercase(results)     # apply uppercase
##result = add_name(asdf, a)   # add name

#print(result)






##
##def uppercase_decorator(func): #greet
##    def wrapper():
##        result = func() #hello sunil
##        return result.upper()   # convert to uppercase
##    return wrapper
##
##@uppercase_decorator
##def greet():
##    return "hello sunil"
##
##print(greet())
##
##

##def split_decorator(func): #get_text
##    def wrapper():
##        result = func() #"hello sunil welcome to python"
##
##        return result.split()   # split string into list
##    return wrapper
##
##@split_decorator
##def get_text():
##    return "hello sunil welcome to python"
##
##print(get_text())





##multiple function with decarator..............
### Uppercase Decorator
##def uppercase(func):
##    def wrapper():
##        result = func()
##        return result.upper()
##    return wrapper
##
##
### Split Decorator
##def split_words(func):
##    def wrapper():
##        result = func()
##        return result.split()
##    return wrapper
##
##
### Applying Multiple Decorators
##@split_words
##@uppercase
##def message():
##    return "hello world from python"
####
####
##### Calling Function
##output = message()
##print(output)



#passing decorator as argument...............
##def outer(name):
##    def saro(ref):
##        def inner():
##            x = ref() #hello welcome
##            return x.upper() +"  "+name.upper()
##        return inner
##    return saro
##
##
##a = input("enter a name: ")
##
##@outer(a)
##def xyz():
##    return "hello welcome"
##
##print(xyz())















































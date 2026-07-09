##A closure function in Python is a function that remembers
##values from its outer (enclosing) function even after that
##outer function has finished executing. we can access the
#outer function with a varaiable
##
##
##A closure = function + remembered data from outer scope..


##def outer_function(x):
##    def inner_function(y):
##        return x + y   # x is remembered (closure)
##    return inner_function
##
##closure = outer_function(10)
##print(closure(5))



##
##def counter():
##    count = 0
##    def increment():
##        nonlocal count
##        count += 1
##        return count
##    return increment
##
##c = counter()
##print(c())  
##print(c())
##print(c())
##print(c())
##print(c())
##print(c())


#decartor--@----->the function takes another function as argument,
#it wraps function like gift
#without touching the function changing the behaviour is called decarator...

##
##def my_decorator(func): #sayhello
##    def wrapper():
##        print("Before function runs")
##        func() #hello
##        print("After function runs")
##    return wrapper
##
##@my_decorator
##def say_hello():
##    print("Hello!")
##
##say_hello()
##
##
##def login_required(func): #dashboard
##    def wrapper(user):
##        if user == "admin":
##            return func(user)
##        else:
##            print("Access Denied")
##    return wrapper
##
##@login_required
##def dashboard(user):
##    print("Welcome to dashboard")
##
##dashboard("admin")   # Allowed
##dashboard("guest")   # Denied
##
##


def xyz():
    return "hello welcome"


def uppercase(text):
    return text.upper()

  
def add_name(text, name):
    return text + " " + name.upper()


# Input
a = input("Enter a name: ")

# Function chaining manually
results = xyz()                 # original function
asdf = uppercase(results)     # apply uppercase
result = add_name(asdf, a)   # add name

print(result)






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
##            x = ref()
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











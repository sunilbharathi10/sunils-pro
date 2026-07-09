####| Type       | Syntax Example               |
####| ---------- | ---------------------------- |
####| List       | `[x for x in range(5)]`      |
####| Set        | `{x for x in range(5)}`      |
####| Dictionary | `{x: x*x for x in range(5)}` |
####| Tuple      | `tuple(x for x in range(5))` |

##a={x for x in range(5)}
##print(a)



##a=[x for x in range(5)]
##print(a)
####
##numbers = [1, 2, 3, 4, 5, 6]
##
##even = [x for x in numbers if x % 2 == 0]
##
##print(even)
####
####
##numbers = [1, 2, 3, 4]
##
##result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]
##
##print(result)
####
####
##matrix = [[1, 2], [3, 4], [5, 6]]
##
##flatten = [num for row in matrix for num in row]
##
##print(flatten)
####
####
####
##
##squares = []
##for x in range(5):
##    squares.append(x*x)
##print(squares)
##
##
##squares = [x*x for x in range(5)]
##print(squares)
####
###{expression for item in iterable}
##
####set compreshion
####numbers = [1, 2, 3, 4, 4, 5]
####
####unique_squares = {x*x for x in numbers}
####
####print(unique_squares)
##
##
##
####
####numbers = [1, 2, 3, 4, 5, 6]
####
####even_set = {x for x in numbers if x % 2 == 0  }
####
####print(even_set)
####
####
####
####numbers= [1, 2, 3, 4, 5, 6]
####
####even_set = {(x,"true") if x % 2 == 0 else (x,"false") for x in numbers}
####
####print(even_set)
####
####
####nums = [1, 2, 2, 3, 3, 4]
####
####unique = {x for x in nums}
####
####print(unique)
##
##
##
##
##
##
###tuple---->tuple(x for x in range(5))
####
##t = tuple(x*x for x in range(5))
##print(t)
####
##
##t = tuple((x, ("even") if x % 2 == 0 else ("odd")) for x in range(10))
##print(t)
##
###dictionary compreshion
##
####
####{key: value for item in iterable}
##
##
##
##numbers = [1, 2, 3, 4]
##
##squares = {x: x*x for x in numbers}
##
##print(squares)
####
####
##
####
##numbers = [1, 2, 3, 4, 5, 6]
##
##even_squares = {x: x*x for x in numbers if x % 2 == 0}
##
##print(even_squares)
####
####
####
####
##data = {'a': 1, 'b': 2, 'c': 3}
##
##swapped = {v: k for k, v in data.items()}
##
##print(swapped)
####
####
##d = {}
##for x in range(5):
##    d[x] = x*x
##print(d)
####
####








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
####dashboard("admin")   # Allowed
##dashboard("guest")   # Denied
##
##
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
##
##
##





















# In Python, a module is simply a .py file containing functions, classes, 
# and variables that can be reused across programs. Modules help in code organization, 
# reusability, and maintainability by grouping related functionality into separate files.

# A module can be:

# Built-in (e.g., math, os)

# User-defined (your own .py files)

# Third-party (installed via pip)

# Part of a package (directory with __init__.py)

# Creating a Module To create a module, write Python code in a .py file:



#one python file is module
#collection of modules is packages
#collection of packages library.....





def add(a,b):

    print(a+b)




print(__name__)


def loop():
    for i in range(5):
        print(i)




def sub(a,b):
    print(a-b)


if __name__=="__main__":
    loop()
    add(10,20)
    sub(30,40)




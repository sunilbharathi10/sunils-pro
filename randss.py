# #random module is used to get the some random values 
# #it is built-in python module 
# #real time example---otp verification and cards shuffle,games

# #import random
# #1.random it prints 0 to 1 values as float 
# # import random 
# # print(random.random())

# #2.randint(a,b)-it's gives the random value the range of  a to b

# import random
# # print(random.randint(1000,9999))
# # print(random.randint(1,25))

# #3.choice--gives a one answer as random from the list

# # print(random.choice(["vijay","ajith","kamal","rajini","suriya"]))

# # 4.choices--gives the choices how many what we ask ,ex:k=3

# # print(random.choices(["vijay","ajith","kamal","rajini","suriya"],k=3))

# # #5.uniform--the given range assign randomly float
# #print(random.uniform(1,100))

# # print(random.uniform(1,10))

# #shuffle--it used to shuffle the cards
# # cards=[1,2,3,4,5,6,7,8]
# # print(cards)
# # random.shuffle(cards)
# # print(cards)


# # car=["king","queen","ace","joker","diamonds","clever"]
# # print(car)
# # random.shuffle(car)
# # print(car)

# #sample-->it acts as like choices without duplicatess
# # print(random.sample(["vijay","ajith","kamal","rajini","suriya"],k=3))


# #otp verification
# # import random
# # user=input("enter a user name:")
# # a=random.randint(1000,9999)
# # print("your one time password is:",a)
# # userotp=int(input("enter a otp:"))
# # if a==userotp:

# #     print(f"{user} was logined sucessfully and otp:{userotp} is correct ")

# # else:
# #     print(f"incorrect otp:{userotp} enter a valid otp")


# #refer this random-seed



# # score=0
# # while True:
# #     user=int(input("enter a number up to 6:"))
# #     if user<1 or user>6:
# #         print("enter the number b/w 1 and 6")
# #         continue
# #     computer=random.randint(1,6)
# #     print("computer:",computer)

    
        
# #     if user==computer:
# #             print("you are out")
# #             break
# #     else:
# #         score+=1
# #         print("you are safe score+1")
            
# #         print("score:",score)
# # print("gameover")
# # print("final score:",score)





# #os-->operating  system--it is used to interact with folder,files,environment and 
# # it is built-in python module
# # directory----folder
# #filepath--- C:\Users\JAYASURIYA JM\Desktop\python_code
# # import os
import os

# cwd--current working directory

# print("this your cwd:",os.getcwd())

# #directorymaker
# # #mkdir-makedireectory
# # import os

# os.mkdir("laptop")
# print("folder created")


# #list directory
# # import os
##print(os.listdir())

# print(os.listdir(r"C:\Users\Pc\Desktop\AIML\PPT-PRESENTATION"))

# print(os.listdir("C:/Users/Pc/Desktop/AIML/PPT-PRESENTATION"))
# print(os.listdir("C:\\Users\\Pc\\Desktop\\AIML\\PPT-PRESENTATION"))


# #remove file

# os.remove("dummy.py")
# print("file succuessfuly removed")

# os.remove(r"c:\Users\Pc\Pictures\Screenshots\Screenshot (2).png")
# print("file succuessfuly removed")


# #remove directory
# os.rmdir("laptop")
# print("removed")

# #check directory or file
# a=os.path.isdir("lamb.py")
# print(a)

# a=os.path.isdir(r"C:\Users\Pc\Desktop\python")
# print(a)

# a=os.path.isfile(r"c:\Users\Pc\Desktop\rag_full\data\sample.pdf")
# print(a)
# a=os.path.isfile("asdf.py")
# print(a)

# #show only directoy or folder
# a=[f for f in os.listdir() if os.path.isdir(f)]
# print(a)

# a=[f for f in os.listdir() if os.path.isfile(f)]
# print(a)

import os

# folder = r"C:\Users\Pc\Desktop\drf-jwt-2\myproject\api"


# a = [f for f in os.listdir(folder) if os.path.isdir(os.path.join(folder, f))]
# print(a)

# b = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
# print(b)


# print(os.environ)







#datetime--it is bult-in-module in python it  used to calculate date and time.
# Attendance System

# Store login time

# Store logout time

# Calculate working hour 

#1.check currentdatetime.

import datetime
# c=datetime.datetime.now()
# print(c)

#2.today--date
# c=datetime.date.today()
# print(c)

#3.today--now-time
# c=datetime.datetime.now().time()
# print(c)

# #custom time
# c=datetime.time(10,34,48)
# print("time:",c)

# #custom date
# c=datetime.date(2000,2,29)
# print("year:",c)

#set date and time
# data=datetime.datetime(2024,12,10,11,33,44)
# print(data)


#date change--->
#format-time:
# | Code | Meaning     |
# | ---- | ----------- |
# | %d   | Day         |
# | %m   | Month       |
# | %Y   | Year        |
# | %H   | Hour (24hr) |
# | %M   | Minute      |
# | %S   | Second      |

# today=datetime.datetime.now()
# print(today.strftime("%m-%d-%Y-%S-%H-%M"))


# #datedifference
# now=datetime.datetime(2026,4,21,11,33,22)
# future=datetime.datetime(1995,1,9,10,33,22)
# difference=now-future
# print(difference)


# now=datetime.datetime(2026,4,21,11,33,22)
# future=datetime.datetime(2001,5,11,10,33,22)
# difference=now-future
# print(difference)



# now=datetime.datetime(2026,4,21,11,27,22)
# future=datetime.datetime(2002,10,15,11,27,22)
# difference=now-future
# print(difference)



# now=datetime.datetime(2026,4,21,11,27,22)
# future=datetime.datetime(1999,12,14,11,27,22)
# difference=now-future
# print(difference)



# now=datetime.datetime(2026,4,21,11,27,22)
# future=datetime.datetime(2026,12,14,11,27,22)
# difference=future-now
# print(difference)



#timedelta
# today=datetime.date.today()
# future=today+datetime.timedelta(days=20)
# difference=future-today
# print("today:",today)
# print("future:",future)
# print("difference",difference)


# today=datetime.date.today()
# past=today-datetime.timedelta(days=20)
# difference=today-past
# print("today:",today)
# print("past:",past)
# print("difference",difference)


# | Code | Meaning         | Example   |
# | ---- | --------------- | --------- |
# | %d   | Day             | 11        |
# | %m   | Month           | 02        |
# | %Y   | Year (4 digit)  | 2026      |
# | %y   | Year (2 digit)  | 26        |
# | %H   | Hour (24 hr)    | 15        |
# | %I   | Hour (12 hr)    | 03        |
# | %M   | Minute          | 45        |
# | %S   | Second          | 30        |
# | %p   | AM/PM           | PM        |
# | %A   | Full weekday    | Wednesday |
# | %B   | Full month name | February  | 


#from datetime import datetime

# now = datetime.datetime.now()

# print("Day (%d)            :", now.strftime("%d"))
# print("Month (%m)          :", now.strftime("%m"))
# print("Year 4 digit (%Y)   :", now.strftime("%Y"))
# print("Year 2 digit (%y)   :", now.strftime("%y"))
# print("Hour 24hr (%H)      :", now.strftime("%H"))
# print("Hour 12hr (%I)      :", now.strftime("%I"))
# print("Minute (%M)         :", now.strftime("%M"))
# print("Second (%S)         :", now.strftime("%S"))
# print("AM/PM (%p)          :", now.strftime("%p"))
# print("Weekday (%A)        :", now.strftime("%A"))
# print("Month Name (%B)     :", now.strftime("%B"))


#strptime--string to time,date..
# import datetime
# data="11-12-2004"
# dat=datetime.datetime.strptime(data,"%d-%m-%Y")
# print(dat)

#calculate age:
from datetime import date

# dob=date(2001,11,5)
# today=date.today()
# age=today.year-dob.year
# print(age)





'''regular expression--> 
A regular expression (regex) is a special sequence of characters that 
helps you match or find patterns in strings.

For example:

Check if a string is an email.

Extract all phone numbers from text.

Replace patterns in text.'''

#1.match--->checks if the regular expression perfect matches only
# at the starting of the stiring..
##import re
## a="thisismyclass"
## s=re.match("this",a)
## print(s)
## print(s.group())


# a="thisismyclass"
# s=re.match("class",a)
# print(s)
# print(s.group())--->error

#2.search-->searches for the first occurence of the pattern
#anywhere in the string

# aaa="banananaisfruitbananana"
# s=re.search("bananana",aaa)
# print(s)
# print(s.group())


# | Function      | Behavior                                |
# | ------------- | --------------------------------------- |
# | `re.match()`  | Matches **only at the start** of string |
# | `re.search()` | Matches **anywhere** in string          |
# | `group()`     | Returns **matched text**                |
# | `span()`      | Returns **start & end index**           |

#findall--->findall() is a function in python's re-module that:
# import re
# a=("aaa123456aaa")
# s=re.findall("123456",a)
# print(s)

# print(s.group())--->AttributeError: 'list' object has no attribute 'group'



# | Pattern | Meaning             |
# | ------- | ------------------- |
# | `\d`    | One digit (0–9)     |
# | `\D`    | Non-digit           |
# | `\d\d`  | Two digits together |
# | `[0-9]` | Same as `\d`        |

#findall---->

# a="A1B2C33"
# s=re.findall(r"\d",a)
# print(s)


# a="A1B2C33@"
# s=re.findall(r"\D",a)
# print(s)

# a="A11B2C33"
# s=re.findall(r"\d\d",a)
# print(s)


# a="A1B2C33"
# s=re.findall(r"[0-9]",a)
# print(s)

#/d+--->its retrive one or more  digits
# a="A1B332C333"
# s=re.findall(r"\d",a)
# s1=re.findall(r"\d+",a)

# print(s)
# print(s1)



# | Pattern     | Meaning                       |
# | ----------- | ----------------------------- |
# | `[a-zA-Z]`  | Any letter                    |
# | `[a-z]`     | Lowercase only                |
# | `[A-Z]`     | Uppercase only                |
# | `[a-zA-Z]+` | Full word (letters only)      |
# | `\w`        | Letters + digits + underscore |


import re
# a="a1A12Be"
# s=re.findall(r"[a-zA-Z]",a)
# print(s)

# a="a1A12Be"
# s=re.findall(r"[a-z]",a)
# print(s)

# a="a1A12Be"
# s=re.findall(r"[A-Z]",a)
# print(s)

# a="aB1A12Be"
# s=re.findall(r"[a-zA-Z]+",a)
# print(s)

#\w
# a="22a_b@AB11"
# s=re.findall(r"\w",a)
# print(s)


#finditer--->finditer() is a function in Python’s re module that:

# 🔍 Finds all occurrences of a pattern in a string
# 🔁 Returns them as an iterator of match objects.

# a="this 3 is my 3rd phonenumber 994123"
# s=re.finditer("phone",a)
# print(s)
# for i in s:
#     print(i.span())
#     print(i.group())

#spilt--->
# #\s---space
# import re
# text="pyt hon is easy"
# result=re.split(r"\s",text)
# print(result)


# import re
# text="py.thon. is easy"
# result=re.split(r"\.",text)
# print(result)



# import re
# text="pythoniseas,y"
# result=re.split(r"\,",text)
# print(result)


# import re
# text="pytho    niseas        y"
# result=re.split(r"\s+,",text)
# print(result)

#sub--->re.sub() is used to replace matched pattern(s) in a string
#with a specified replacement value.

# a="master"
# s=re.sub("master","master22",a)
# print(s)


#fullmatch-->re.fullmatch() checks whether the entire string matches the pattern.
# a="asdf"
# s=re.fullmatch("asdf",a)
# print(s)
# print(s.group())
# s1=re.fullmatch("asdfqq",a)
# print(s1)
# print(s1.group())









# Python Text-to-Speech (TTS)

# import pyttsx3

# engine = pyttsx3.init()

# engine.say("Hello Sunil, welcome to Python Text to Speech")
# engine.runAndWait()
# import pyttsx3 → library import

# pyttsx3.init() → speech engine create

# engine.say() → what text want to speech

# engine.runAndWait() → voice output start
# import pyttsx3

# engine = pyttsx3.init()

# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[1].id)

# engine.say("This is female voice")
# engine.runAndWait()



# import pyttsx3

# engine = pyttsx3.init()

# text = " hello வணக்கம் சுனில். இது பைதான் தமிழ் டெக்ஸ்ட் டு ஸ்பீச்."

# engine.say(text)
# engine.runAndWait()










#math.sqrt(x) – Square Root
import math

# result = math.sqrt(49)
# print(result)


#math.pow(x,y) – Power
import math
  
# result = math.pow(14,3)
# print(result)


#math.pi – Pi Value---3.14

# import math

# print(math.pi)


#math.factorial(x) – Factorial

# import math

# print(math.factorial(6))

#math.ceil(x) – Next Highest Integer

# import math

# print(math.ceil(-4.7))
# print(math.ceil(4.7))

# # math.floor(x) – Next Lowest Integer

# # import math

# print(math.floor(5.9))
# print(math.floor(-5.9))



#calendar.calendar(year) – Full Year Calendar

import calendar
##
##print(calendar.calendar(2045))


#calendar.month(year,month) – Month Calendar

# import calendar

##print(calendar.month(2026,4))

#calendar.isleap(year) – Leap Year Check

import calendar

##print(calendar.isleap(2008))




#calendar.monthrange(year,month)--Month start day + number of days return


# import calendar
##
##print(calendar.monthrange(2026,5))


# calendar.weekday(year,month,day)
# 👉 0 = Monday
# 👉 3 = Thursday

# import calendar
##
##print(calendar.weekday(2026,4,22))

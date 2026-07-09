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
# engine.setProperty('voice', voices[0].id)

# engine.say("This is female voice")
# engine.runAndWait()



# import pyttsx3

# engine = pyttsx3.init()

# text = "வணக்கம் சுனில். இது பைதான் தமிழ் டெக்ஸ்ட் டு ஸ்பீச்."

# engine.say(text)
# engine.runAndWait()





# import smtplib #simple mail transfer protocol library---->

# sender_mail = "sunilbharathimss@gmail.com"
# receiver_mail = ["bmadheswar@gmail.com","sunilbharathiuniqtechnologies@gmail.com"]
# password = "create your password"   

# server = smtplib.SMTP("smtp.gmail.com", 587)
# server.starttls()

# server.login(sender_mail, password)
# print("Login Successfully!!!!")

# subject = "This is Mail from Uniq Tech staff"
# body = "class mudichu poee padinga test ku seriya!!!"

# message = f"Subject: {subject}\n\n{body}"

# server.sendmail(sender_mail, receiver_mail, message)
# print("Mail sent successfully!!!")

# server.quit()



# import smtplib

# sender_mail = "sunilbharathimss@gmail.com"

# receiver_mail = [
    
#     "sunilbharathiuniqtechnologies@gmail.com"
# ]

# cc_mail = [
#     "bmadheswar@gmail.com"
# ]

# bcc_mail = [
#     "thangamanisunil@gmail.com"
# ]

# password = "ndbi wghi wrjw jeal"

# server = smtplib.SMTP("smtp.gmail.com", 587)
# server.starttls()

# server.login(sender_mail, password)
# print("Login Successfully!!!")

# subject = "This is Mail from Uniq Tech Staff"
# body = "Class mudichu poee padinga test ku seriya!!!"

# message = f"""Subject: {subject}
# To: {", ".join(receiver_mail)}
# Cc: {", ".join(cc_mail)}

# {body}
# """

# all_receivers = receiver_mail + cc_mail + bcc_mail

# server.sendmail(sender_mail, all_receivers, message)

# print("Mail sent successfully!!!")

# server.quit()








#error handling or exceptional handling it used in big projects the errors
#doesn't the afffect the project it doesn't gives errors it's give as
#message the errors....

##Exception handling----->>>>Error Handling

##Types of Error--->>>
##
##1.Syntax Error(Compile time error)
##2.Logical Error
##3.Runtime Error
##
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





##rows=5
####
##for i in range(1,rows+1):
##    for j in range(rows-i):
##        print(" ",end=" ")
##    for i in range(2*i-1):
##        print('*',end=" ")
##    print()
##
##import math
##print(math.exp(5898989989))




##print("SARAVANAN")




##a=int(input("enter1:"))
##b=int(input("enter2:"))
##
##if b==0:
##    print("error: can't divisible by zero")
##else:
##    print(a//b)








##try:
##
##    print(10/0)
##    #print([1,2,3][2])
##except ZeroDivisionError:
##    print("error: zerodivision")
##
##for i in range(4):
##    print(i)



##try:
##    print([1,2,3][2])
##
##except IndexError:
##    print("your searching index is out of stack")
##
##
##for i in range(4):
##    print(i)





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


#print(10/0)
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
####    print(a+b)
##    print(a*b)
##except Exception as ehh:
##    print("error:",ehh)
##else:
##    print("no error in this method")
##
##finally:
##    print("aadiney irupan")


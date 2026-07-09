# file---------->collection of data
#data------>collection of information
#handling----> it is a proper way manage the siutation
#file handling---->it used to create,delete,append,read,duplicate the files in 
#programming language like python in proper way

# #files type---
# images----->.png,.jpg,.jpeg-----pixels
# audios---->mp3-----sonic waves
# videos----->.mp4----frames--1080p X 720p

# videos=images+audios=frames
#.pdf,.py,.html,.css,.js,.txt


#filehandling
# # #create
# f=open("task.txt","x")
# f.close()
# print("created")


# f=open(r"C:\Users\Pc\Music\ss\pyth.js","x")
# f.close()
# print("created")

#write-->
# f=open("task.txt","w")
# f.write("class is going")
# f.close()
# print("written")

#overwrite--->
# f=open("task.txt","w")
# f.write("somebody listening the class")
# f.close()
# print("written")

#create and write---w
# f=open("mask.txt","w")
# f.write("somebody listening the class")
# f.close()
# print("written")


#append--->

# f=open("task.txt","a")
# f.write("\n class end 6.30pm")
# f.close()
# print("append")



#read--->
# f=open("task.txt","r")
# data=f.read()
# print(data)
# f.close()


# f=open(r"C:\Users\Pc\Desktop\HTML\html\day2.html","r")
# data=f.read()
# print(data)
# f.close()




#readlines--->

# f=open("task.txt","r")
# data=f.readline()
# print(data)
# f.close()

# f=open("task.txt","r")
# data=f.readline(13)  #--->characters
# print(data) 
# f.close()

# f=open("task.txt","r")
# data=f.readlines() 
# print(data)
# f.close()


#delete---->

# import os 
# os.remove("mask.txt")
# print("deleted")



# import os 
# os.remove(r"C:\Users\Pc\Music\ss\pyth.js")
# print("deleted")


# | Operation      | Mode   | Example                  |
# | -------------- | ------ | ------------------------ |
# | Read full      | `"r"`  | `f.read()`               |
# | Read line      | `"r"`  | `f.readline()`           |
# | Read all lines | `"r"`  | `f.readlines()`          |
# | Write          | `"w"`  | `f.write("text")`        |
# | Append         | `"a"`  | `f.write("more")`        |
# | Read & Write   | `"r+"` | `f.read()` + `f.write()` |
# | Binary read    | `"rb"` | `f.read()`               |
# | Binary write   | `"wb"` | `f.write(data)`          |

# readwrite---> r+
# a=open("task.txt","r+")
# data=a.read()
# print(data)
# a.write("\n file handling is going")
# print("written")

# a.close()



#readbinary-----rb
# a=open("download.png","rb")
# data=a.read()
# print(data)

# a=open("download.png","rb")
# data=a.read()
# print(data)

# # # #writebinary---wb
# b=open("duplicate.jpg","wb")
# b.write(data)
# print("created image")


#fileduplicatess
a=open("task.txt","rb")
data=a.read()
print(data)
a.close()


# b=open("duplicate11.txt","wb")
# data11=b.write(data)
# print("written")
# b.close()


# b=open(r"C:\Users\Pc\Music\ss\pk.txt","wb")
# data11=b.write(data)
# print("written")
# b.close()


#with is used to ensure that resources are properly opened and closed.
#utf-8 is used to encode the emojis and symbols
# with open("datasss.py","r",encoding="utf-8") as a:
#     data=a.read()
#     print(data)



# with open(r"C:\Users\Pc\Desktop\FLASK22\static\script.js","r",encoding="utf-8") as a:
#     data=a.read()
#     print(data)
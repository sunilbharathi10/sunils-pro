##concurrency---->
##Definition: Handling multiple tasks at the same time (logically)
##Tasks don’t run simultaneously, but they switch quickly
##Example:
##Watching YouTube + downloading a file (system switches between tasks)
##Think: “Managing many things at once”

##
##Parallelism
##Definition: Running multiple tasks at the exact same time
##Requires multiple CPU cores
##Example:
##Editing video + rendering + gaming on different cores
##Think: “Doing many things at the same time”

##
##Multithreading---->
##Running multiple threads inside a single process
##Threads share the same memory
# #Threading means running multiple tasks (threads)
#inside a single program at the same time.

##import threading
##import time
##
##def task1():
##     for i in range(5):
##         print(f"square of {i}: {i*i}")
##         time.sleep(1)
##
##def task2():
##     for j in range(5):
##         print(f"cube of {j}: {j**3}")
##         time.sleep(1)
##
##t1 = threading.Thread(target=task1)
##t2 = threading.Thread(target=task2)
##
##t1.start()
##t2.start()
##
##t1.join()
##t2.join()
##
##print("this is completed")
##

# GIL (Global Interpreter Lock) is a lock in Python that ensures
# only one thread executes at a time, 
# even in a multi-threaded program.




# import threading
# import time

# def chats():
#     for i in range(3):
#         print("Chat is running 💬")
#         time.sleep(1)

# def videos():
#     for i in range(3):
#         print("Video call is running 📹")
#         time.sleep(1)

# def downloading():
#     for i in range(3):
#         print("Downloading file ⬇️")
#         time.sleep(1)

# # Create threads
# t1 = threading.Thread(target=chats)
# t2 = threading.Thread(target=videos)
# t3 = threading.Thread(target=downloading)

# # Start threads
# t1.start()
# t2.start()
# t3.start()

# # Wait for completion
# t1.join()
# t2.join()
# t3.join()

# print("WhatsApp app finished")




#  Multiprocessing is a technique where a program uses 
# multiple processes to run tasks simultaneously (in parallel).


# ✔ Uses separate processes
# ✔ Each process has its own memory
# ✔ Achieves true parallelism
# ✔ Not affected by the Global Interpreter Lock
##
##import multiprocessing
##import time
##
##def whatsapp():
##    for i in range(3):
##        print("WhatsApp running")
##        time.sleep(1)
##
##def instagram():
##    for i in range(3):
##        print("Instagram running")
##        time.sleep(1)
##
##
##def youtube():
##    for i in range(3):
##        print("youtube running")
##        time.sleep(1)
##
##if __name__ == "__main__":   #  MUST REQUIRED
##
##    p1 = multiprocessing.Process(target=whatsapp)
##    p2 = multiprocessing.Process(target=instagram)
##    p3 = multiprocessing.Process(target=youtube)
##
##
##    p1.start()
##    p2.start()
##    p3.start()
##
##    p1.join()
##    p2.join()
##    p3.join()
##
##    print("All apps finished")




# In Windows, Python uses spawn method (not fork)

# So:

# When a new process starts, it re-runs your entire file
# If your code is not protected, it creates infinite process creation loop


#     if __name__ == "__main__":

# Ensures code runs only once
# Prevents child processes from re-running main code



# import multiprocessing

# def find_sum(numbers):
#     total = sum(numbers)
#     print(f"Sum of {numbers} = {total}")

# if __name__ == "__main__":
#     list1 = [1, 2, 3]
#     list2 = [4, 5, 6]
#     list3 = [7, 8, 9]

#     p1 = multiprocessing.Process(target=find_sum, args=(list1,))
#     p2 = multiprocessing.Process(target=find_sum, args=(list2,))
#     p3 = multiprocessing.Process(target=find_sum, args=(list3,))

#     p1.start()
#     p2.start()
#     p3.start()

#     p1.join()
#     p2.join()
#     p3.join()

#     print("All processes finished")





# | Feature       | Threading                                 | Multiprocessing                         |
# | ------------- | ----------------------------------------- | --------------------------------------- |
# | Basic Unit    | Threads                                   | Processes                               |
# | Definition    | Multiple threads in one program           | Multiple processes running              |
# | Memory        | Shared memory                             | Separate memory                         |
# | Execution     | Concurrent                                | Parallel                                |
# | Speed         | Lightweight & faster to create            | Heavier & slower to create              |
# | GIL effect    | ❌ Affected by **Global Interpreter Lock** | ✅ Not affected                          |
# | Best For      | I/O tasks (API, file)                     | CPU tasks (calculations)                |
# | Communication | Easy (shared data)                        | Complex (IPC needed)                    |
# | Crash impact  | One thread crash affects program          | One process crash doesn’t affect others |




##import asyncio
##
##async def task(name, delay):
##    print(f"{name} started")
##    await asyncio.sleep(delay)   # non-blocking sleep
##    print(f"{name} finished after {delay} seconds")
##
##async def main():
##    await asyncio.gather(
##        task("Task 1", 1),
##        task("Task 2", 1),
##        task("Task 3", 1),
##    )
##
##asyncio.run(main())
##


##'f' → float
##'i' → signed integer---it accepts +ve & -ve 
##'I' → unsigned integer-----only +ve 
##'u' → unicode character---letters,symbols allow

#Array---->>>Array is used to store collection of
##elements but similar data type...enclosed by array literal-->[]
##
##print(type([1,2,3,4]))
##from array import array
##
##data = array('i', [1,2,3])
##
##print(type(data))



import array
##
##
##
####
####data=array.array('f',[-12,23.8,3,445,56,7])
####print(data)
####
####print(data.buffer_info())  #it returns two value (address, length)
##
####
data=array.array('i',[12,23,-3,445,0,56,-7,True])
####print(data)
####
###data=array.array('I',[12,23,3,445,0,56,7])
####print(data)
##
####data=array.array('u',['@','a','r','a'])
####print(data)
####
#print(data[-4])

#print(data[-4::-1])
##data.reverse()
##print(data)
##data.append(890900)
##print(data)
##data.remove(445)
##print(data)
##
##print(type(data))
####
k=[1,2,3,4]
##print(id(k[0]))
##print(id(k[1]))
####
##import sys
##print(sys.getsizeof(k))
##
##for i in data:
##    print(i)
##
##zxc=int(input("Enter how many values to store in array:"))
##
##data=array.array('i',[])
##
##for i in range(zxc):
##    asd=int(input("enter a element:"))
##    data.append(asd)
##print(data)
##
####
##from array import array 
##print(array("I",[1,2,3,4,5,-6]))


###NumPy is a Python library used for working with
###arrays and performing fast mathematical operations
####👉 Data Science
####👉 Machine Learning
####👉 AI
####👉 Scientific calculations


from numpy import*
#qwer=array([[12,23,34],[45,4,6],[5,6,7]])
#qwer=array([1,2,3,4])
#print(qwer.ndim)
##print(qwer.shape)#how many rows and columns

##
agal=array([[1,2,13],[4,5,7],[90,6,9]])
##print(agal.reshape(9,1))






##agal=array([122,22,33,44])
##print(agal.sort())
##print(agal.min())
##print(agal.max())

##print(arange(1,100))
##print(zeros(5,"i"))
##print(ones(33))
##print(linspace(1,50,5))
####
saravanan=array([[4,3,2],[5,6,7],[1,2,3]])
##print(saravanan.flatten())
##print(matrix(agal))
##print(matrix(saravanan))
##print(matrix(agal)*matrix(saravanan))
##
##a=array([1,2,3,4,5])
##b=array([6,7,8,9,10])
####

##print(a+b)



#Pandas is a Python library used for data manipulation and
#analysis using structured data like tables
#Series → 1D data
#DataFrame → 2D table (rows & columns)


# 1. DataFrame Create
import pandas as pd
#
df = pd.DataFrame({
   "Name": ["Ram","Sam"],
   "Age": [20,21]
})
# print(df)


# # 2. Column Select
# print(df["Name"])


# # 3. Row Select
# print(df.loc[1])


# # 4. Add New Column
# df["Marks"] = [80, 90]
# print(df)


# # 5. Delete Column
df = pd.DataFrame({
   "Name": ["Ram","Sam"],
   "Age": [20,21],
   "Marks":[435,60]
})

# df.drop("Age", axis=1, inplace=True)
# print(df)


# # 6. Filter Data
# print(df[df["Marks"] > 80])


# # 7. Mean Calculation
# print(df["Marks"].mean())


# # 8. Sort Values
# print(df.sort_values("Marks"))


# # 9. Head Function
# print(df.head())


# # 10. Describe
# print(df.describe())


# import pandas as pd

# # 1. Tail (last rows)
# print(df.tail())


# # 2. Shape (rows, columns)
# print(df.shape)


# # 3. Columns list
# print(df.columns)


# # 4. Rename column
# df.rename(columns={"Marks": "Score"}, inplace=True)
# print(df)


# # 5. Add new row
# df.loc[0] = ["john", 15,70]
# print(df)
# df.loc[3] = ["sunil", 45,76]
# print(df)
# # ##
# df.loc[4] = ["sunil", 45,76]
# print(df)


# # 6. Check null values
# print(df.isnull())


# # 7. Fill null values
# df.fillna(5, inplace=False)
# print(df)


# # 8. Unique values
# print(df["Name"].unique())


# # 9. Value counts
# print(df["Marks"].value_counts())

# import pandas as pd

# # Create DataFrame
# df = pd.DataFrame({
#     "Name": ["Ram", "Sam"],
#     "Age": [20, 21],
#     "Marks": [80, 90]
# })

# # Save to CSV file
# df.to_csv("students.csv", index=False)

# print("CSV file created successfully!")

































##

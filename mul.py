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

## import threading
## import time
##
##def task1():
##     for i in range(5):
##         print(f"square of {i}: {i*i}")
##         #time.sleep(1)
##
##def task2():
##     for j in range(5):
##         print(f"cube of {j}: {j**3}")
##         time.sleep(1)
##
## t1 = threading.Thread(target=task1)
## t2 = threading.Thread(target=task2)
##
## # t1.start()
## # t2.start()
##
## # t1.join()
## # t2.join()
##
## print("this is completed")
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



##print(41 & 25)
##print(41 | 25)
##print(41 ^ 25)
##print(~4)
##print(~-3)

print(10>>2)

print(10<<2)

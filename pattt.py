##
##
###Right Triangle Pattern
##n = 5
##
##for i in range(1, n+1):
##    for j in range(i):
##        print("*", end=" ")
##    print()
##
###2. Inverted Right Triangle
##
##n = 5
##
##for i in range(n, 0, -1):
##    for j in range(i):
##        print("*", end=" ")
##    print()
##
##
##
###3. Pyramid Pattern
##n = 5
##
##for i in range(1, n+1):
##    for j in range(n-i): #spaces
##        print(" ", end=" ")
##    for k in range(2*i-1): #rows
##        print("*", end=" ")
##    print()
##
###4. Inverted Pyramid
##
##n = 5
##
##for i in range(n, 0, -1):
##    for j in range(n-i):
##        print(" ", end=" ")
##    for k in range(2*i-1):
##        print("*", end=" ")
##    print()
##
##
##5. Diamond Pattern
##
n = 5
##
### Upper part
##for i in range(1, n+1):
##    for j in range(n-i):
##        print(" ", end=" ")
##    for k in range(2*i-1):
##        print("*", end=" ")
##    print()
##
### Lower part
##for i in range(n-1, 0, -1):
##    for j in range(n-i):
##        print(" ", end=" ")
##    for k in range(2*i-1):
##        print("*", end=" ")
##    print()
##
##
###1. Simple Increasing Triangle
##
##    
##
##n = 5
##
##for i in range(1, n+1):
##    for j in range(1, i+1):
##        print(j, end=" ")
##    print()
##
##
###2. Repeated Row Numbers
##
##n = 5
##
##for i in range(1, n+1):
##    for j in range(i):
##        print(i, end=" ")
##    print()
##
###3. Continuous Numbers Pattern
####
##n = 4
##num = 1
##
##for i in range(1, n+1):
##    for j in range(i):
##        print(num, end=" ")
##        num += 1
##    print()
##
##
##
##
##
##i = 1
##while i <= 3:
##    j = 1
##    while j <= 3:
##        print(i, j)
##        j += 1
##    i += 1
##
##
##i = 1
##while i <= 4:
##    j = 1
##    while j <= i:
##        print("*", end=" ")
##        j += 1
##    print()
##    i += 1
##
##
##
##i = 1
##while i <= 4:
##    j = 1
##    while j <= i:
##        print(j, end=" ")
##        j += 1
##    print()
##    i += 1

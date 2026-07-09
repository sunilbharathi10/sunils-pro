##'f' → float
##'i' → signed integer---it accepts +ve & -ve 
##'I' → unsigned integer-----only +ve 
##'u' → unicode character---letters,symbols allow

#Array---->>>Array is used to store collection of
##elements but similar data type...enclosed by array literal-->[]
# ##

# print(type([1,2,3,4]))




from array import array
# # ##
# data = array('i', [1,2,3])
# # ##
# print(type(data))


import array

##
# data=array.array('f',[-12,23.8,3,445,56,7])
# print(data)
# ##
# print(data.buffer_info())  #it returns two value (address, length)


# data=array.array('i',[12,23,-3,445,0,56,-7,True])
# print(data)

data=array.array('I',[12,23,3,445,0,56,7])
# print(data)

# data=array.array('u',['@','a','r','a',])
# print(data)
##

# print(data[-4])
# print(data[-4::-1])
# data.reverse()
# print(data)
# data.append(890900)
# print(data)

# data.remove(445)
# print(data)

# print(type(data))


# k=[1,2,3,4]
# print(id(k[0]))
# print(id(k[1]))




# import sys
# print(sys.getsizeof(k))
# ####

# for i in data:
#     print(i)

# zxc=int(input("Enter how many values to store in array:"))

# data=array.array('i',[])

# for i in range(zxc):
#    asd=int(input("enter a element:"))
#    data.append(asd)
# print(data)


# from array import array 
# print(array("I",[1,2,3,4,5,6]))

#pip install numpy
#pip install pandas
#NumPy is a Python library used for working with
#arrays and performing fast mathematical operations
##👉 Data Science
##👉 Machine Learning
##👉 AI
##👉 Scientific calculations

from numpy import *
qwer=array([[12,23,34],[45,4,6],[5,6,7]])
#qwer=array([1,2,3,4])



#print(qwer.ndim)
#print(qwer.shape)#how many rows and columns

##agal=array([[1,2,13,44],[4,5,7,13],[90,6,9,44]])
##print(agal.reshape(3,4))
##print(agal.reshape(4,3))

##agal=array([122,22,33,44])
####
##print(agal.min())
##print(agal.max())

#print(arange(1,100))

#print(zeros(5,"i"))
#print(ones(33))

##print(linspace(1,50,5))


##agal=array([[1,2,3],[2,3,5],[4,5,6]])
##saravanan=array([[4,3,2],[5,6,7],[1,2,3]])
###print(saravanan.flatten())
##print(matrix(agal))
##print(matrix(saravanan))
##print(matrix(agal)*matrix(saravanan))

##a=array([1,2,3,4,5])
##b=array([6,7,8,9,10])
##
##print(a+b)





#Pandas is a Python library used for data manipulation and
#analysis using structured data like tables
#Series → 1D data
#DataFrame → 2D table (rows & columns)


# 1. DataFrame Create
# import pandas as pd
# #
# df = pd.DataFrame({
#    "Name": ["Ram","Sam"],
#    "Age": [20,21]
# })
# print(df)


# # 2. Column Select
#print(df["Name"])


# # 3. Row Select
#print(df.loc[1])


# # 4. Add New Column
#df["Marks"] = [80, 90]
# print(df)


# # 5. Delete Column
# df = pd.DataFrame({
#    "Name": ["Ram","Sam"],
#    "Age": [20,21],
#    "Marks":[435,60]
# })

# df.drop("Age", axis=1, inplace=True)
# print(df)


# # 6. Filter Data
#print(df[df["Marks"] > 80])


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
# # print(df)
# ##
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

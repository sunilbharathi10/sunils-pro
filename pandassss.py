#Pandas is a Python library used for data manipulation and
#analysis using structured data like tables
#Series → 1D data
#DataFrame → 2D table (rows & columns)


# 1. DataFrame Create
#import pandas as pd
##
##df = pd.DataFrame({
##    "Name": ["Ram","Sam"],
##    "Age": [20,21]
##})
#print(df)


# # 2. Column Select
#print(df["Name"])


# # 3. Row Select
#print(df.loc[1])


# # 4. Add New Column
##df["Marks"] = [80, 90]
##print(df)


# # 5. Delete Column
##df = pd.DataFrame({
##    "Name": ["Ram","Sam"],
##    "Age": [20,21],
##    "Marks":[435,90]
##})
##
##df.drop("Age", axis=1, inplace=True)
##print(df)


# # 6. Filter Data
#print(df[df["Marks"] > 80])


# # 7. Mean Calculation
#print(df["Marks"].mean())


# # 8. Sort Values
#print(df.sort_values("Marks"))


# # 9. Head Function
#print(df.head())


# # 10. Describe
#print(df.describe())


# import pandas as pd

# # 1. Tail (last rows)
#print(df.tail())


# # 2. Shape (rows, columns)
#print(df.shape)


# # 3. Columns list
#print(df.columns)


# # 4. Rename column
##df.rename(columns={"Marks": "Score"}, inplace=True)
##print(df)


# # 5. Add new row
##df.loc[0] = ["john", 15,70]
##print(df)
##df.loc[3] = ["sunil", 45,76]
##print(df)
##
##df.loc[4] = ["sunil", 45,76]
##print(df)


# # 6. Check null values
##print(df.isnull())


# # 7. Fill null values
##df.fillna(5, inplace=True)
##print(df)


# # 8. Unique values
#print(df["Name"].unique())


# # 9. Value counts
#print(df["Marks"].value_counts())











#NumPy is a Python library used for working with arrays and performing fast mathematical operations
##👉 Data Science
##👉 Machine Learning
##👉 AI
##👉 Scientific calculations
# from numpy import*
# ##qwer=array([[12,23,34],[45,4,6],[5,6,7]])
# ####qwer=array([1,2,3,4])
# ##print(qwer.ndim)
# ##print(qwer.shape)#how many rows and columns
# agal=array([[1,2,3],[4,5,67],[90,6,7]])
# ##print(agal.reshape(3,4))

##print(agal.sort())
##print(agal.min())
##print(agal.max())
##print(arange(1,10))
##print(zeros(5,"i"))
##print(ones(10))
##print(linspace(1,50,5))

##saravanan=array([[4,3,2],[5,6,7],[1,2,3]])
##print(saravanan.flatten())
##print(matrix(agal))
##print(matrix(saravanan))
##print(matrix(agal)*matrix(saravanan))

##a=array([1,2,3,4,5])
##b=array([6,7,8,9,10])
##
##print(a+b)
##saf=array.concatenate((a,b))
##print(saf)

##print(numpy.array([1,2,3]))
##

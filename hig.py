##zip() → Combines multiple iterables element-wise into tuples
##Unzip (zip(*...)) → Splits paired/zipped data back into separate sequences
##map() → Applies a function to each item in an iterable
##filter() → Selects items from an iterable based on a condition
##sorted() → Returns a new sorted list from an iterable
##eval() → Executes a string as a Python expression (use carefully)
##enumerate() → Adds an index counter to an iterable
##reduce() → Applies a function cumulatively to reduce iterable to one value
##ord() → Converts a character to its Unicode integer value
##chr() → Converts a Unicode integer to its character
##min() → Returns the smallest item in an iterable
##max() → Returns the largest item in an iterable
##sum() → Returns the total of all elements in an iterable


















##zip()
##
##Combines multiple iterables
##
##Example 1
##a = [1, 2, 3]
##b = ['a', 'b', 'c']
##
##print(list(zip(a, b)))


###[(1, 'a'), (2, 'b'), (3, 'c')]



##Example 2
##names = ["Ram", "Sam"]
##marks = [90, 80]
##
##print(dict(zip(names, marks)))





### {'Ram': 90, 'Sam': 80}



##🔹 2. Unzip (zip(*...))
##
##Separates zipped data
##
##Example 1
##pairs = [(1, 'a'), (2, 'b')]
####
##x, y = zip(*pairs)
##print(x)  # (1, 2)
##print(y)  # ('a', 'b')



##Example 2
##data = [(10, 20), (30, 40)]
##
##a, b = zip(*data)
##print(a)  # (10, 30)
##print(b)  # (20, 40)


##🔹 3. map()
##Example 1
##
##nums = [1, 2, 3,4,5]
##print(list(map(lambda x: x*2, nums))



### [2, 4, 6]
##Example 2
##names = ["sunil", "ram"]
##print(list(map(str.upper, names)))


### ['SUNIL', 'RAM']



##🔹 4. filter()
####Example 1
##nums = [1, 2, 3, 4]
##print(list(filter(lambda x: x%2==0, nums)))
### [2, 4]




####Example 2
##names = [1,2,3,4,5,6,7,8,9,15,10,11,12,13,14]
##print(list(filter(lambda x:  x%11==0, names)))








##🔹 5. sorted()
##Example 1

##nums = [4, 1, 3]
##print(sorted(nums))












### [1, 3, 4]



##Example 2

##
##names = ["sunil", "ram", "alex"]
##print(sorted(names, key=len))


### ['ram', 'alex', 'sunil']
##🔹 6. eval() (⚠️ use carefully)
##Example 1

##print(eval("2 + 3 * 4"))

### 14
##Example 2





##
##x = 10
##print(eval("x + 5"))









### 15
##🔹 7. enumerate()
##Example 1
##names = ["a", "b", "c"]
##
##for i, val in enumerate(names):
##    print(i, val)
##Example 2
##for i, val in enumerate(["x", "y"], start=1):
##    print(i, val)


##🔹 8. reduce() (from functools)
##Example 1
##from functools import reduce
##
##nums = [1, 2, 3, 4]
##print(reduce(lambda x, y: x + y, nums))
### 10


##Example 2
##print(reduce(lambda x, y: x * y, [1, 2, 3, 4]))
### 24
##🔹 9. ord()
##Example 1
##print(ord('A'))  # 65
##Example 2
##print(ord('a'))  # 97
##🔹 10. chr()
##Example 1
##print(chr(65))  # 'A'
##Example 2
##print(chr(97))  # 'a'
##🔹 11. min()
##Example 1
##print(min([3, 1, 5]))
### 1
##Example 2
##print(min("sunil"))
### 'i'
##🔹 12. max()
##Example 1
##print(max([3, 1, 5]))
### 5
##Example 2
##print(max("sunil"))
### 'u'
##🔹 13. sum()
##Example 1
##print(sum([1, 2, 3]))
### 6
##Example 2
##print(sum([10, 20, 30], 5))
### 65
##
##
##
####Built-in vs Higher-Order Functions
####
####Built-in function = Already available in Python
#### Higher-order function (HOF) = Works with another
####function (takes/returns function)
##
##
##
##
##
##
####| Function      | Built-in         | Higher-Order                       |
####| ------------- | ---------------- | ---------------------------------- |
####| `zip()`       | ✅ Yes            | ❌ No                               |
####| `unzip`       | ❌ No (technique) | ❌ No                               |
####| `map()`       | ✅ Yes            | ✅ Yes                              |
####| `filter()`    | ✅ Yes            | ✅ Yes                              |
####| `sorted()`    | ✅ Yes            | ✅ Yes (key=func)                   |
####| `eval()`      | ✅ Yes            | ❌ No                               |
####| `enumerate()` | ✅ Yes            | ❌ No                               |
####| `reduce()`    | ❌ (in functools) | ✅ Yes                              |
####| `ord()`       | ✅ Yes            | ❌ No                               |
####| `chr()`       | ✅ Yes            | ❌ No                               |
####| `min()`       | ✅ Yes            | ❌ No *(can act like HOF with key)* |
####| `max()`       | ✅ Yes            | ❌ No *(can act like HOF with key)* |
####| `sum()`       | ✅ Yes            | ❌ No                               |
##
####
####Higher-Order Functions (Main ones)
####
####These definitely use functions inside:
####
####map()
####filter()
####reduce()
####sorted() (because of key=)

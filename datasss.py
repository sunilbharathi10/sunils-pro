# 1. What is a List? 
# ● A list is an ordered, mutable (changeable) collection of items. 
# ● It can store different data types together. 
# ● Lists are written inside square brackets []. 
# 2. Creating Lists 
# # Empty list 
# empty_list = [] 
# # List with integers 
#numbers = [1, 2, 3, 4] 
# Mixed data types 
##mixed = [1, "hello", 3.14, True] 
### Nested list (list inside a list) 
##nested = [1, [2, 3], ["a", "b"]] 
##print(numbers) 
##print(mixed) 
##print(nested) 
# ✅
# You can store anything in a list — even other lists. 
# 3. Indexing 
# ● Indexing means accessing an element by its position. 
# ● Index starts at 0 in Python. 
# ● You can use negative indexing to access from the end.


##
##fruits = ["apple", "banana", "cherry", "date"] 
##print(fruits[0])   # First element → apple 
##print(fruits[1])   # Third element → cherry 
##print(fruits[-1])  # Last element → date 
##print(fruits[-2])  # Second last → cherry

##a=[[1,2],[3,4],[5,6]]
##print(a[1][1])

# 4. Slicing 
# ● Slicing is getting a portion of the list. 
# ● Syntax: list[start:end:step] 
# ● start → index where slice begins (inclusive) 
# ● end → index where slice stops (exclusive) 
# ● step → skip interval 
##numbers = [10, 20, 30, 40, 50, 60] 
##print(numbers[1:4])    
##print(numbers[:3])     
##print(numbers[2:])     
##print(numbers[::2])    
# # From index 1 to 3 → [20, 30, 40] 
# # From start to index 2 → [10, 20, 30] 
# # From index 2 to end → [30, 40, 50, 60] 
# # Every 2nd element → [10, 30, 50] 
# print(numbers[::-1])   # Reverse list → [60, 50, 40, 30, 20, 10]


# 5. Common List Methods 
# Here are important methods with examples: 

# a) append() 
# ● Adds one item at the end of the list. 
##fruits = ["apple", "banana"] 
##fruits.append("cherry")
##
##print(fruits)  # ['apple', 'banana', 'cherry']


# b) extend() 
# ● Adds multiple items from another list. 
# fruits = ["apple", "banana"] 
# fruits.extend(["cherry", "orange"]) 
# print(fruits)  # ['apple', 'banana', 'cherry', 'Orange']


# c) insert() 
# ● Inserts at a specific index. 
# fruits = ["apple", "banana"] 
# fruits.insert(1, "mango") 
# print(fruits)  # ['apple', 'mango', 'banana']


# d) remove() 
# ● Removes the first occurrence of a value. 
# fruits = ["apple", "banana", "cherry", "banana"] 
# fruits.remove("banana") 
# print(fruits)  # ['apple', 'cherry', 'banana']


# e) pop() 
# ● Removes and returns an element by index (default last). 
# fruits = ["apple", "banana", "cherry"] 
# last = fruits.pop() 
# print(last)     
# # cherry 
# print(fruits)   # ['apple', 'banana']



# f) index() 
# ● Returns first index of a value. 
# numbers = [10, 20, 30, 20] 
# print(numbers.index(20))  # 1


# g) count() 
# ● Counts how many times a value appears. 
# numbers = [10, 20, 20, 30, 20,20] 
# Abc = numbers.count(20) 
# print(abc)  # 4

# h) sort() 
# ● Sorts the list in place. 
# numbers = [4, 1, 3, 2] 
# numbers.sort() 
# print(numbers)  # [1, 2, 3, 4]
# numbers.sort(reverse=True) 
# print(numbers)  # [4, 3, 2, 1]


# i) reverse() 
# ● Reverses the list in place. 
# fruits = ["apple", "banana", "cherry"] 
# fruits.reverse() 
# print(fruits)  # ['cherry', 'banana', 'apple'] 


# j) copy() 
#● Creates a shallow copy of the list. 
##import copy
##
##original = [[1,2],[3,4]]
##
##shallow = copy.copy(original)
##
##shallow[0][0] = 100
##
##print(original)
##print(shallow)







#unpacking
##a=["gvprakash","adiyee",36]
##name,song,age=a
##print(name)
##
##
##a=("gvprakash","adiyee",36)
##name,song,age=a
##print(name)
##
##
# a=("gvprakash","adiyee",36,55) #error---ValueError: too many values to unpack (expected 3, got 4)
# name,song,age=a
# print(name)




#In Python, **tuples** are **immutable**
#(once created, you cannot change them).
#Because of this, tuples have only **two built-in methods**.

### 1️⃣ `count()`


##t = (1, 2, 3, 2, 4, 2)
##
##print(t.count(2))

### 2️⃣ `index()`

# Returns the **index position of the first occurrence** of the value.

# **Syntax**

# ```python
# tuple_name.index(value)
# ```

# **Example**

# ```python
##t = (10, 20, 30, 20, 40)
##
##print(t.index(20))
# ```

# | Method    | Purpose                                   |
# | --------- | ----------------------------------------- |
# | `count()` | Counts how many times an element appears  |
# | `index()` | Returns the index of the first occurrence |

# ---

# ### Quick Example

# ```python
# t = (5, 10, 15, 10, 20)

# print(t.count(10))  # 2
# print(t.index(15))  # 2




##
##A set in Python is a collection of unique elements (no duplicates)
##that is unordered and mutable.
##________________________________________
## Key Points
##•	❌ No duplicate values
##•	🔀 Unordered (no indexing like list)
##•	🔄 Mutable (you can add/remove elements)
##•	🔒 Elements must be immutable (int, string, tuple)
##________________________________________
##

##a=[1,2,3,(1,2,3)]
##print(a)
##b=(1,2,3,[1,2,3])
##print(b)
##c={1,2,3,[5,6]}
##print(c)

##s = {1, 2, 3, 4,5,6,1,2} #👉 Sets do not allow duplicates.
##print(s)
##
##a={1,2,3,4,5}
##print(a[1])
##set methods---->
#add-to add single element
##s = {1, 2, 3}
##s.add(4)
##print(s)
##
##s = {1, 2, 3}
##s.add([4,5])#--error
##print(s)


#update-to add multiple items
##s = {1, 2,"suriya",(1,2,3)}
##s.update([3, 4, 5,"vijay",(3,3,4)])
##print(s)
##
##
##s = {1, 2,"suriya",(1,2,3),[11,33,44]}#error
##s.update([3, 4, 5,"vijay",(3,3,4)])
##print(s)


##s={1,2,4}
##s.remove(4)
##print(s)
##
##
##s={1,2,4}
##s.remove(3)#KeyError: 3
##print(s)

#discard-it is used to removen the elements safetely
#if there no elements in the set means it's dosen't raise error
##s = {1, 2, 3}
##s.discard(3)
##print(s)
##
##s = {1, 2, 3}
##s.discard(6)
##print(s)
##pop it removes the element randomly
##s = {1, 2, 3}
##print(s.pop())
##print(s)
#clear--it removes all the elements from set and give as empty set
##
##s = {1, 2, 3}
##s.clear()
##print(s)

#union-combine the two sets
##a = {1, 2,3,4}
##b = {2, 3,6}
##print(a.union(b))


#intersection--it'stakes the common elements only
##a = {1, 2, 3,5}
##b = {2, 3, 4,1}
##print(a.intersection(b))
#difference-it gives uniq elements from the first set
##a = {1, 2, 3}
##b = {2, 3, 4}
##print(b.difference(a))
##
##a = {1, 2, 3}
##b = {2, 3, 4}
##print(a.difference(b))

#symmetric_difference---it gives uncommon from the both sets
##a = {1, 2, 3}
##b = {2, 3, 4}
##print(a.symmetric_difference(b))


#issubset---->it checks all the elements in first set on second set also.....
##a = {1, 2}
##b = {1, 2, 3}
##print(a.issubset(b))
##
##
##a = {1, 2}
##b = {1, 4, 3}
##print(a.issubset(b))

#issuperset---->if elements in the first set also
#any common elements of first set in second set
##a = {1, 2, 3}
##b = {1,2}
##print(a.issuperset(b))
##
##a = {1, 2, 3}
##b = {1,2,4}
##print(a.issuperset(b)) #false





##
##Method	Use
##add()	Add one element
##update()	Add multiple
##remove()	Remove (error if not found)
##discard()	Remove safely
##pop()	Remove random
##clear()	Empty set
##union()	Combine
##intersection()	Common
##difference()	Unique
##symmetric_difference()	Not common














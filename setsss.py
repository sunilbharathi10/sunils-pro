#unpacking
##a=["gvprakash","adiyee",36]
##name,song,age=a
##print(name)
##print(age)
##print(song)

##
##a=("gvprakash","adiyee",36)
##name,song,age=a
##print(name)


# a=("gvprakash","adiyee",36,55) #error---ValueError: too many values to unpack (expected 3, got 4)
# name,song,age=a
# print(name)




#In Python, **tuples** are **immutable** (once created, you cannot change them). Because of this, tuples have only **two built-in methods**.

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
#that is unordered and mutable.
##________________________________________
## Key Points
##•	❌ No duplicate values
##•	🔀 Unordered (no indexing like list)
##•	🔄 Mutable (you can add/remove elements)
##•	🔒 Elements must be immutable (int, string, tuple)
##________________________________________
##
##
##a=[1,2,3,(1,2,3)]
##print(a)


##b=(1,2,3,[1,2,3])
##print(b)

##c={1,2,3,[5,6]}
##print(c) #TypeError: cannot use 'list' as a set element (unhashable type: 'list')

##s = {1, 2, 3, 4,5,6,1,2} #👉 Sets do not allow duplicates.
##print(s)


##a={1,2,3,4,5}
##print(a[1]) #typeError: 'set' object is not subscriptable


##set methods---->
#add-to add single element

##s = {1, 2, 3}
##s.add(4)
##print(s)


##
##s = {1, 2, 3}
##s.add(4,5)#--error
##print(s)


#update-to add multiple items

##s = {1, 2,"suriya",(1,2,3)}
##s.update([3, 4, 5,"vijay",(3,3,4)])
##print(s)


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

#discard-it is used to remove the elements safetely if there no elements in the set means it's dosen't raise error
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
###print(s.pop(1)) #TypeError: set.pop() takes no arguments (1 given)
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

#issuperset---->if elements in the first set also any common elements of first set in second set
##a = {1, 2, 3}
##b = {1,2}
##print(a.issuperset(b))


 ##a = {1, 2, 3}
##b = {1,2,4}
##print(a.issuperset(b)) #false

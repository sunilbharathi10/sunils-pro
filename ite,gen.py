#### Iterator Definition (Python)
##
##An iterator is an object that allows you to
##access elements one at a time from a collection
##
##### Formal Definition
## An iterator is an object that:
##
##* Implements `__iter__()` → returns the iterator object
##* Implements `__next__()` → returns the next value
##
##---
##
##
##
##Iterator = “one-by-one value provider
##
##---
##
##
####
##nums = [10, 20, 30]
##
##it = iter(nums)
##print(it) #<list_iterator object at 0x000002612B1D3460>
##
##print(next(it))   
##print(next(it))   
##print(next(it))
##print(next(it))   #StopIteration

##var.__next__(),__iter__==special,dunder,magic method---->
##
##a=[1,2,{1,2},{"s":"ora oru vaipu kudunga"},2026,True,["mask","task","flask"],30.0]
##b=iter(a)
##print(b)
##
##print(b.__next__())
##print(b.__next__())
##print(b.__next__())
##print(b.__next__())
##print(b.__next__())
##print(b.__next__())
##print(b.__next__())
##print(b.__next__())
##print(b.__next__())


#####Key Point
##
##* It remembers its position
##* Stops when no elements left → `StopIteration`
##
##
##
### 📘 Generator – Definition (Notes)
##
#### 🔹 Definition
##
##A generator is a special type of function that
##returns values one at a time using `yield` instead of `return`.
##
##---
##
#### key Points
##
##* Uses `yield` keyword
##* Produces values one by one (lazy evaluation)
##* Does *not store all values in memory
##* Maintains its state between calls
##Automatically implements iterator protocol (`__iter__`, `__next__`)
##
###Syntax
##
##```python
##def generator_name():
##    yield value
##
##
##
##
##def count(n):
##    for i in range(1, n+1):
##        yield i
##
##g = count(3)
##
##print(next(g))  
##print(next(g))  
##print(next(g))
##print(next(g))

##
##def cm2026():
##    yield 33,{1,2}
##    yield {1,2}
##    yield {"s":11}
##    yield "sunil"
##    yield [22,44]
##
##for i in cm2026():
##    print(i)





##
##
##
##
##
##
##
#### 🔹 Generator Expression
##
##
####  Advantages
##
##* Memory efficient
##* Faster for large data
##* Easy to implement iterators
##* Suitable for streaming data
##
##---
##
####  Difference (Generator vs Function)
##
##| Function           | Generator          |
##| ------------------ | ------------------ |
##| Uses `return`      | Uses `yield`       |
##| Returns all values | Returns one by one |
##| No state memory    | Remembers state    |
##   it termiates      |
##  after return       |
##    function           |
##
#### 🔹 Use Cases
##
##* Reading large files
##* Data streaming
##* APIs handling
##* Infinite sequences
##

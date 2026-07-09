##student = {
##    "name": "Sunil",
##    "age": 21,
##    "course": "Python"
##}
##print(student)


##a=[1,2,4,{"sunil","bharathi"}]
##a=[1,2,4,{1:["sunil","vijay"]}]
##print(a)

##mask={"ansari":"bheemanagar","vinarasi":"airport","shalini":"kaverynagar"}
##print(mask.keys())
##print(mask.values())
##print(mask.items())
##print(mask)

##A={"[1,2,3]":1,"[1,2,3]":2,"[1,2,3]":3}
##print(a) #NameError: name 'a' is not defined. Did you mean: 'A'?

##A={"[1,2,3]":1,"[1,2,3]":2,"[1,2,3]":3}
##print(A) #dictionary does not allows duplicates

##a={"user1":"instagram","user2":"youtube",'user3': "whatsapp"}
##print(a)
##print(a["user1"])
##print(a["user2"])
##print(a['user3'])
##print(a["user4"]) #KeyError: 'user4'
##
##print(a.get("user1"))
##print(a.get("user3"))
##print(a.get("user2"))
##print(a.get("user1"))
##print(a.get("user4")) #None

##student = {
##    "name": "Sunil",
##    "age": 21,
##    "course": "Python"
##}
##
##student.update({"age": 22, "grade": "A"})
##print(student)
#remove--Removes the key and returns its value.
##removed_value = student.pop("course")
##print(removed_value)
##print(student)

#clear=empty dictionary
##student.clear()
##print(student)


##copy as another object
##student = {"name": "Sunil", "age": 22}
##student_copy = student.copy()

##
##print(id(student))
##print(id(student_copy)) 
##
##student_copy ["name"]="bharathi" #student_copy is a separate copy of student.
##print(student_copy)
##print(student)

##
##student = {
## "name": "Sunil",
##  "age": 21,
##  "course": "Python"
##}

####setdefault--->grade is added because it didn’t exist;
#age remains 22 because it already exists.
##student.setdefault("grade", "B")
##student.setdefault("age", 25)
##print(student)

##popitem--->Removes the last inserted item and returns it as a tuple.
##last_item = student.popitem()
##print(last_item)
##print(student)

##school = { 
##    "class": "10th", 
##    "students": [ 
##        {"name": "elisha", "marks": {"Math": 85, "Science": 92}}, 
##        {"name": "leo", "marks": {"Math": 78, "Science": 88}} 
##    ],
##    "students1":[
##        {"name": "antony", "marks": {"Math": 825, "Science": 892}}, 
##        {"name": "harload", "marks": {"acting": 778, "maths": 888}} #find---->maths
##        ]
##}
####print(school)
####print(school ["students"] [0] ["name"])
####
##print(school ["students1"] [0] ["marks"] ["Math"])
##print(school ["students"] [1] ["marks"] ["Science"])
##

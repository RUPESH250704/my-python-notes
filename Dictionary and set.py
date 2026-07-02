diary = {
    "name" :  "chennareddy rupesh",
    "age" : 21,
    "subjects" : ["maths","history","science","tamil"],
    "marks" : (12,45,47,49),
}
print(diary)
print(type(diary))
print(diary["name"])

diary["age"] = 22
diary["name"] = "rupesh"
diary["surname"] = "chennareddy"

print(diary)

#mutable, unordered


#nested dictionaries
student = {
    "name": "chennareddy rupesh",
    "marks" : {
        "maths": 45,
        "history": 49,
        "science": 47,
        "tamil": 12
    },
    "age" : 22
}
print(student)
print(list(student.keys()))
print(list(student.values()))
print(student.get("name"))
student.update(diary)
print(student)
print(tuple(student.items()))

#sets 
set={1,2,2,3,4}
print(set) #no duplicate values#

set.add(5)
set.remove(3)
print(set)
set2 = {3,5,1,9}
print(set.union(set2))
print(set.intersection(set2))


problem ={"table":["a piece of furniture","list of facts and figures"],
          "cat":"a small animal",}

print(problem)

problem2 ={"java","python","c++","c","javascript","java","python","c","c++","python"}
print(len(problem2))

#problem 3

marks ={}
e = int(input("enter the english marks"))
m = int(input("enter the maths marks"))
t = int(input("enter the tamil marks"))
marks.update({"english":e})
marks.update({"maths":m})
marks.update({"tamil":t})
print(marks)

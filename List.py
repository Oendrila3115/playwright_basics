
names=["Alice", "Bob", "Charlie", "David", "Eve"]
print(names)

empData=["John", 25, "Male", 50000.0, True]
print(empData)

## List slicing
print(names[0:3]) # prints first three names
print(names[2:]) # prints names from index 2 to end
print(names[:3]) # prints names from start to index 2

#mutable: we can change the values of a list
names[0] = "Zara"
print(names)


#allows duplicate values
#adding at the end of the list
names.append("Alice")
print(names)

#adding at a specific index
names.insert(1, "Frank")
print(names)

#removing an element
names.remove("Bob")
print(names)

#length of the list
print(len(names))



#indexed based operation
print(names[0]) # prints first name


#ordered: the order of the elements in a list is preserved

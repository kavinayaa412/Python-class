myList = [10,20,30,40,50,20,50]

print(myList)

# used to store multiple elements in a single variable
studentData = ["St001","demo","demo@gmail.com",4983578476, True, 5.5]
print(studentData,"studentData")
# list constructor
listWithCons = list((1,2,3))
print(listWithCons,"listWithCons")



# changable, allow duplicates, ordered, indexed


# accessing the list

print(myList[3])
print(myList[1:3])
print(myList[:2])
print(myList[2:])

myList[1] = 200
print(myList,"after change")


# append - used to add element in the last index
myList.append(350)
print(myList,"after append")

# insert() - used to add ele in specific index

myList.insert(4,12)
print(myList,"after insert()")

#pop() - used to remove ele
myList.pop()
print(myList,"pop()")

myList.pop(2)
print(myList,"pop()")


# remove(element): Removes the first occurrence of a specific value from the list.

myList.remove(50)
print(myList,"remove()")

# extend(iterable): Adds all elements from another iterable (like a list or tuple) to the end.


myList.extend(listWithCons)
print(myList,"extend")

# clear(): Removes every single item from the list, leaving it completely empty

# myList.clear()
# print(myList,"clear()")


# count()

countData = myList.count(200)
print(countData,"count()")

#Returns the index position of the first occurrence of a specific value
specificIndex = myList.index(12)
print(specificIndex,"index()")

# myList.sort()
print(myList)

myList.reverse()
print(myList)


# for i in myList:
#     print(i)


for i in myList:
    if i%2 == 0:
        print(i)



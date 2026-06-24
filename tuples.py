myTuple = (10,20,30,10,40)
print(myTuple)
print(type(myTuple))

tuple1 = ("aaa",)
print(type(tuple1))

tupleConst = tuple(("aaa","aaa@gmail.com",98769456,False))
print(tupleConst)


# allow duplicates, ordered, indexed, unchangable

data = True + 10
print(data)

data1 = 2.6 + 3
print(data1)


print(myTuple[4])
print(myTuple[2:4])
print(myTuple[:3])
print(myTuple[1:])


# age, name = (10,"demo")
# print(age,name)


print(myTuple.count(10))
print(myTuple.index(30))


# for i in myTuple:
#     print(i)


convertingList = list(myTuple)
print(convertingList)


convertingTuple = tuple(convertingList)
print(convertingTuple)

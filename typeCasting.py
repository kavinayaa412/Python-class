# typecasting

# implicit   - automatic
# explicit   - manually

# implicit

x = 100
y = 10.5
addedValue = x + y
print(addedValue)
print(type(addedValue))

n = True
print(n +  x)
print(type(n +  x))


# explicit
# int to str
intToStr = str(x)
print(intToStr)
print(type(intToStr))

# str to int
mobile = "9857435"
print(type(mobile))
strToInt = int(mobile)
print(type(strToInt))

##name = "aaa"
##res = int(name)
##print(res)


# int to bool
n1 = 1
intToBool = bool(n1)
print(intToBool,"intToBool")

# list to tuple
myList = [1,2,3,4,5]
print(myList)
listToTuple = tuple(myList)
print(listToTuple)
print(type(listToTuple))


# set to tuple
mySet = {"CSE","IT","ECE"}

setToTuple = tuple(mySet)
print(setToTuple)








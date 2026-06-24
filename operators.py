# operator

# arithmetic ( +,-,*, /,%, //, **)
a = 10
b = 5
print( a + b)
print(a - b)
print(a * b)
print(a / b)
print( a // b)
print(a % b)
print(2 ** 4)

# assignment ( =, +=,-=,*=,/=)

a += 10   # a = a + 10
print(a,"        +=")
a -=5   # a = a-5
print(a)

# comparison ( < , > , <= , >= , == , != )
# it returns only boolean ( True, False)

print(a < b)
print( a > b)
print( a == b)
print(a != b)
print( a <= 15)
print( 150 >= 100)

# Logical operator ( And, or, not)
# True = 1 , False = 0
print( True and False)
print( (a == 10) and ( b > a),"logical AND")


print((100 == 100) or (True or False))

print(not(False))
print( not(a > b))







# membership operator ( in , not in)

myList = [20,10,50,600,40]
print(20 in myList)
print(4 in myList)
print(50 not in myList)
print(12 not in myList)


courseName = "Python"
print("g" not in courseName)

myDict = {
    "name":"test",
    "email":"test@gmail.com",
    "age":10
}

print("age" in myDict)
print(10 in myDict)


# identity operator ( is , is not)

a = 100
b = 200
print(a is b)
print(a is not b)

n1 = [1,2,3]  
n2 = [1,2,3]  
n3 = n1
print(n1 == n2)
print(n1 is n2)
print( n1 is n3 )
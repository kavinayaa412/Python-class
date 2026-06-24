# def myFunction():
#     print("Function is working....")

# myFunction()

# def f1():
#     a = 10
#     b = 20
#     c = a + b
#     print(c)

# f1()

# arguments and parameter

# def displayName(userName):
#     print(userName) 

# displayName("ramya")


# sName = "ramya"

# def displayName(userName):
#     print(userName) 

# displayName(sName)



# def add(a,b,c):

#     print(b)
#     d = a + b + c
#     print(d)

# # add(10,20,30)

# arbitary arguments - *args

# def numbers(a, b,c, d,):
#     print(a+b+c+d)

# numbers(10,20,30,40,50,60,70)

# def numbers(*args):
#     print(args)
#     sum = 0
#     for i in args:
#         sum += i
#     print(sum)


# numbers(10,20,30,40,50,60,70,4,76,34,2,89)

# **kwargs

# def studentData(**data):
#     print(data)

# studentData(name="aaa", email= "aa@gmail.com")



# local scope

# def scope():
#     a = 100
#     print(a,"inside the fun")

# scope()
# print(a,"outside the fun")


# global scope

# b = 200
# def scope():
#     print(b,"inside the fun")

# scope()
# print(b,"outside the fun")



# enclosing scope

# def outerFun():
#     a = 100
#     def innerFun():
#         print(a,"inner fun")
#     innerFun()
    
# outerFun()


# def fun(a,b):
#     return a + b
#     print("after the return statement")

# print(fun(10,20))


# lambda arguments : expression

myData = lambda x,y : x+y

print(myData(3,6))
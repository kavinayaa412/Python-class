courseName = "Python Programming"

print(len(courseName),"length")
print(courseName.upper(),"uppercase")
print(courseName.lower(),"lowercase")
print(courseName.casefold())
print(courseName.capitalize())
print(courseName.count("a"))
print(courseName.center(50))
print(courseName.index("y"))
print(courseName.index("g"))


print(courseName[0:6])
print(courseName[7:])
print(courseName[:10])

for i in courseName:
    print(i)


name = "     demoname     "
print(name)
print(name.strip()) 
print(name.lstrip()) 
print(name.rstrip())


replacedValue = courseName.replace("Python","Java")
print(replacedValue,"replacedValue")

print("mithra".isalpha())
print("mi#hfdjf".isalpha())

print(courseName.endswith("g"))
print(courseName.endswith("m"))
print(courseName.endswith("G"))


print(courseName.startswith("p"))
print(courseName.startswith("P"))



# for i in range(10):
#     pass


for i  in range(10):
    # if i == 2:
    #     break
    print(i)

else:
    print("else block is working")


# for i  in range(10):
#     if i == 2:
#         continue
#     print(i)
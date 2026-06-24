# key - value pairs
# mutable, ordered, unique keys
studentData = {
    "name":"ramya",
    "email":"ramya@gmail.com",
    "mobile":597694567,
    "isActive":True
}

print(studentData)
print(type(studentData))
print(len(studentData))

print(studentData["email"])
print(studentData.get("email"))

print(studentData.keys())
print(studentData.values())

studentData["total"] = 500
print(studentData)

studentData.update({"mobile":1234567890})
print(studentData)

# studentData.pop("isActive")

studentData.pop("isActive")
print(studentData,"pop")

studentData["name"] = "mithra"
print(studentData)

studentData["marks"] = [100,89,78,72,99]
print(studentData)


# for i in studentData:
#     print(i)



# for i in studentData.values():
#     print(i)


for key, val in studentData.items():
    print(f"{key} = {val}")
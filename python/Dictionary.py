#dictionary , key and value me data store horeha hota hia 
# keys must be uniqww
#dictionary me differnet data typyes ka data hota hai 
#dictionary me changes krskty hai , un order data hota hia 

#Creating dictionary 

Student = {
    "Name":"Amna",
    "Age" : 18,
    "Marks" : 93
}

print(Student)
print(Student["Name"])

#add / update values
#marks update 
Student["Marks"] = 94
print(Student["Marks"])

#add new key values pair

Student["Grade"] = "A"
print(Student["Grade"])

#delete items
Student.pop("Age")

for abc in Student:
    print(abc)
    
 
for key, value in Student.items():
    print(key, value)
    
for value in Student.values():
    print(value)
    
for key in Student:
    print(key)         
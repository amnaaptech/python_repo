# # 100 students
# #id, name , age , contact, address , email
# # print the dat student (structure)

# class Student:
#     id
#     #name
#     #age
#     #contact
#     #address
#     #email
#  #add student data
#  #create obj for stud1       '
# # stud1 = Student()
# # stud1 = Student()


# #add record
# def __init__(self,id , name,age,contact,address,email):
#     self.id=id
#     self.name=name
#     self.age= age
#     self.contact=contact
#     self.address=address
#     self.email=email
 
 
# def display(self):
#     print(f"Id is {self.id} Name is {self.name} Age is {self.age} Contact is {self.contact}    address {self.address}  Email is {self.email}") 
    
# s2 = Student(1, "Mishal" , 18, "031242344", "steeet 123,road abc , karachi" , "mishal@gmail.com" )

# s2.display()           



# #task
# class Empolyee:
#    def __init__(self,id,name,email,department,designation,salary,contact):
#        self.id=id
#        self.name=name
#        self.email=email
#        self.department=department
#        self.designation=designation
#        self.contact=contact
 
 
#     def show(self):
#     print(f"Empolyee Id is {self.id} , Name is {self.name}  Email is {self.email} and department is  {self.department}, designation {self.designation}   Contact is {self.contact}    ") 
    
# s2 = Empolyee(1, "Saad" , 19, "031242344", "steeet 123,road abc , karachi" , "Saad@gmail.com" )

# s2.show()           




# Student Class Definition
class Student:
    def __init__(self, id, name, age, contact, address, email):
        self.id = id
        self.name = name
        self.age = age
        self.contact = contact
        self.address = address
        self.email = email

    def display(self):
        print(f"Id: {self.id}, Name: {self.name}, Age: {self.age}, "
              f"Contact: {self.contact}, Address: {self.address}, Email: {self.email}")

# Create object for stud1
s1 = Student(1, "Mishal", 18, "031242344", "steeet 123,road abc , karachi", "mishal@gmail.com")
s1.display()

# Task: Employee Class Definition
class Employee:
    def __init__(self, id, name, email, department, designation, salary, contact):
        self.id = id
        self.name = name
        self.email = email
        self.department = department
        self.designation = designation
        self.salary = salary
        self.contact = contact

    def show(self):
        print(f"Employee Id: {self.id}, Name: {self.name}, Email: {self.email}, "
              f"Dept: {self.department}, Desig: {self.designation}, "
              f"Salary: {self.salary}, Contact: {self.contact}")

e1 = Employee(1, "Saad", "saad@gmail.com", "IT", "Developer", 50000, "031242344")
e1.show()

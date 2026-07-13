class Employee:
    def __init__(self,id,name,email,desig,contact):
        self.id = id
        self.name = name
        self.email = email
        self.desig = desig
        self.contact = contact
        
    def displayinfo(self):
        print("Employee Id: ", self.id)    
        print("Employee Name: ", self.name)    
        print("Employee Email: ", self.email)    
        print("Employee Designation: ", self.desig)    
        print("Employee contact : ", self.contact)    
    
    
#1st child class
#permenent class
class PermenentEmployee(Employee):
    def add(self,salary,hours):
        self.salary = salary
        self.hours = hours
       
        
    def display_hours(self):
        print("Permanent Employee Salary: ", self.salary)    
        print(" Permanent Employee hours: ", self.hours)    


#2nd child class
class PartTimeEmployee(Employee):
    def add(self,salary,hours):
        self.salary = salary
        self.hours = hours
       
        
    def display_hours(self):
        print("Part Time Employee Salary: ", self.salary)    
        print(" Part Time Employee hours: ", self.hours)    
    
       


#3rd class
class VisitingEmployee(Employee):
    def add(self,salary,hours):
        self.salary =  salary
        self.hours = hours
       
        
    def display_hours(self):
        print(" Visiting Employee Salary: ", self.salary)    
        print("  Visiting Employee hours: ", self.hours)    
    
 #creating object of PermenentEmployee        
emp1= PermenentEmployee(1,"Anabia","anabia@gmail.com","web developer","031235242")
emp1.add(9 , 6000)
emp1.displayinfo()
emp1.display_hours()
       
        
        
#creating object of Part time Employee        
emp2= PermenentEmployee(2,"Misbha","Misbha123@gmail.com","ui/ux","039345672")
emp2.display_hours()
emp2.displayinfo()



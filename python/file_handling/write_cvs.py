import  csv

data = [
["User ID","First Name","Last Name","gender","Email","Phone","Date of birth"],
["1","Rahul,Sharma","Male","rahul@example.com","9876543210","1990-05-15"]   , 
["2","Amit,Verma","Male","amit@example.com","9876543212","1988-12-01"]   , 
["2","Minahil,Ali","female","minahil@example.com","9876543212","1988-12-01"]   , 
]



with open("student.csv" , "w" , newline="") as file:
    write = csv.writer(file)
    write.writerows(data)
    
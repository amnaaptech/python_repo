import  csv

with open("student.csv" , "r") as file:    
     data = csv.reader(file)
     for row in data:
        print(row)
          
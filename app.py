#beforre run the application run these pacakages
#pip install flask pymongo scikit-learn

from flask import Flask , render_template , request , redirect , url_for , jsonify
from pymongo import MongoClient
from bson import ObjectId  

# data base connecttion
client = MongoClient("mongodb://localhost:27017")
#for collection
db = client["flas_s_curd"]
Student_collection = db["Student"]


#app instancce
app =Flask(__name__)


#routing add students

@app.route("/addStudent", methods=["GET" , "POST"])
def AddStudent():
    if request.method == "POST":
        StudentName = request.form["firstname"] 
        FatherName = request.form["fname"] 
        CourseName = request.form["course"] 
        StudentContact = request.form["contact"]
       #mongoDb add record 
        Student_collection.insert_one({"firstname":StudentName , "fname" :FatherName, "course" : CourseName , "contact" :StudentContact }) 
        return """
            <script>
            alert("Record Added Sucessfully");
            window.location.href="/";
            </script>
        """
           

    return render_template("AddStudent.html")

@app.route("/" , methods=["GET"])
def ShowStudent():
     # Fetch all students from MongoDB
    students = list(Student_collection.find())
    
    # Render HTML template and pass students list
    return render_template("ShowStudent.html", students=students)



#edit student
@app.route("/editStudent/<id>" , methods=["GET","POST"])
def Edit_Student(id):
    std = Student_collection.find_one({"_id" : ObjectId(id)})
    if request.method == "POST":
        StudentName = request.form["firstname"] 
        FatherName = request.form["fname"] 
        CourseName = request.form["course"] 
        StudentContact = request.form["contact"]
        Student_collection.update_one({"_id" :ObjectId(id)},
        {"$set" :{
            "firstname": StudentName,
            "fname":FatherName,
            "course":CourseName,
            "contact":StudentContact 
        }})
        return redirect(url_for("ShowStudent"))
    else:
        return render_template("EditStudent.html", student= std)
    #now update the geted data
 
 
 #delete student
@app.route("/delete/<id>" , methods=["GET"])
def Delete_Student(id):
    delete_quary = Student_collection.delete_one({"_id" :ObjectId(id)})
    
    return redirect(url_for("ShowStudent" , delete_quary = delete_quary))
    
#app run code
if __name__ == "__main__" :
    app.run(debug=True , port=5001)
    
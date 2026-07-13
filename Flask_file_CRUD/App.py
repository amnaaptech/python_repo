#pip install flask scikit-learn pymongo

from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
import os
from werkzeug.utils import secure_filename
from bson.objectid import ObjectId

# database connection
client = MongoClient("mongodb://localhost:27017")
db = client["flask_file_crud"]
profile_collection = db["profile"]

# create instance
app = Flask(__name__)

# file directory code
UPLOAD_FOLDER = 'static/img'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# routing of add profile
@app.route('/add', methods=['GET', 'POST'])
def addProfile():

    if request.method == 'POST':

        Name = request.form['fname']
        Phone = request.form['contact']
        Experience = request.form['experience']

        Image = request.files.get('file')

        filename = ""

        if Image and Image.filename != "":
            filename = secure_filename(Image.filename)

            Image.save(
                os.path.join(app.config['UPLOAD_FOLDER'], filename)
            )

        # insert record in mongodb
        profile_collection.insert_one({
            'fname': Name,
            'contact': Phone,
            'experience': Experience,
            'file': filename
        })

        return redirect(url_for('get_profile'))

    return render_template("Add.html")


@app.route("/")
def get_profile():
 
    profiles = list(profile_collection.find())

    return render_template("Show.html", profiles=profiles)


@app.route("/Edit/<id>" , methods=["GET" , "POST"])
def edit_profile(id):

    #find record
    find = profile_collection.find_one({"_id" : ObjectId(id)})

    if request.method == 'POST':
        Name = request.form['fname']
        Phone = request.form['contact']
        Experience = request.form['experience']
        Image = request.files.get('file')
        filename = ""
        if Image and Image.filename!= "":
            filename = secure_filename(Image.filename)
            Image.save(os.path.join(app.config['UPLOAD_FOLDER']  , filename))

        profile_collection.update_one({"_id" : ObjectId(id)},
        {"$set": {
            'fname': Name,
            'contact': Phone,
            'experience': Experience,
            'file': filename
        }})
        return redirect(url_for('get_profile'))
    else:
            return render_template("Edit.html", find = find)



#delete prfile
@app.route("/Delete/<id>" , methods=["GET"])
def delete_profile(id):
    findId = profile_collection.delete_one({"_id" : ObjectId(id)})
    return redirect(url_for('get_profile') )


# app run
if __name__ == '__main__':
    app.run(debug=True, port=5001)
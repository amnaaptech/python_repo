from flask import Flask , render_template , request
import pickle
import numpy as np 



#instant object
app = Flask(__name__)

#pickle model reads
model = pickle.load(open('model_pickle' , 'rb'))

#prediction routing
#pip install scikit-learn
#pip install numpy

@app.route('/predict' , methods=['POST'])
def predict():
    area = float(request.form['area'])
    features = np.arry([[area]])
    prediction = model.predict(features)
    result = prediction[0][0]
    return render_template("home.html" , Predication_text = f'Predication House Price :{result}')


@app.route('/')
def home():
    return render_template("home.html")

@app.route('/about')
def about():
    return render_template("about.html")


@app.route('/contact')
def contact():
    return render_template("contact.html")



@app.route('/shop')
def shop():
    category=['Mobile','Laptop','Tab','keyboard','Mouse']
    return render_template("shop.html" , category=category)


if __name__ == '__main__':
    app.run(debug=True)
    
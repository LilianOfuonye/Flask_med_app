# Creating a web application with login and registration pages
# A virtual environment has been created for best practice

from flask import Flask, render_template

app = Flask(__name__) 

@app.route('/')
def home():
    return render_template('index.html', title="Login", message="Welcome")

@app.route('/register')
def register():
    return render_template('register.html', title="Registration")


if __name__ =='__main__':
    app.run(debug=True)
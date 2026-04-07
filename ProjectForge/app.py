from flask import Flask, render_template, request, url_for
import datamanagement

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@app.route('/about', methods=['GET', 'POST'])
def about():
    return render_template('about.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    return render_template('login.html', a=False)

@app.route('/logout', methods=['GET', 'POST'])
def logout():
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    return render_template('signup.html')


@app.route('/home', methods=['POST'])
def home():
    if request.form["type"] == "Login":
        username, password = request.form["username"], request.form["password"]
        if datamanagement.checkuser(username, password):
            return render_template('home.html')
        return render_template('login.html', a=True)
    elif request.form["type"] == "signup":
        username,password = request.form["username"],request.form["password"]


app.run(debug=True)
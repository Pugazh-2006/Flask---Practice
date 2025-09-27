from flask import Flask,render_template


app = Flask(__name__)

@app.route('/')
@app.route("/<name>")
def index(name = None):
    print(name)
    return render_template('index.html', name=name)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')


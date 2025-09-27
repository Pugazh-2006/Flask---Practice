from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "Welcome to flask framework"


@app.route('/hello')
def hello():
    return "Hello, World!"

@app.route("/contact")
def contact():
    return "Hello contact"


@app.route('/user/<username>')
def showuser(username):
    return f'Hello {username}'


@app.route('/post/<int:_id>')
def postuser(_id):
    return f'Hello Post {_id}'


@app.route('/path/<path:subpath>')
def showpath(subpath):
    return f'hello path is  {subpath}'
from flask import Flask, render_template, redirect, request, url_for, make_response, abort

app = Flask(__name__)

@app.route("/")
def index():
    response = make_response(render_template("cookie.html"))
    response.set_cookie('username', "Anees")
    response.set_cookie('Password', "Anees122")
    username = request.cookies.get('username')
    password = request.cookies.get('Password')
    print(username, password)
    return response


@app.route('/test/')
def test():
    return redirect(url_for('login'))


@app.route('/login')
def login():
    abort(401)



from flask import Flask
from functools import wraps

app = Flask(__name__)

def makebold(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"
    return wrapper

def makeemphisis(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<em>{func(*args, **kwargs)}</em>"
    return wrapper

def makeunderline(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<u>{func(*args, **kwargs)}</u>"
    return wrapper


@app.route('/bye')
@makebold
@makeemphisis
@makeunderline
def bye():
    return "bye!"


@app.route("/<name>/<number>")
@makebold
@makeemphisis
@makeunderline
def greet(name, number):
    return f"hello {name} how r u doing? your number is this: {number}"


if __name__ == '__main__':
    app.run(debug=True)

def make_bold(function):
    def wrapper():
        return "<b>" + function() + "</b>"
    return wrapper

def make_emphasis(function):
    def wrapper():
        return "<em>" + function() + "</em>"
    return wrapper

def make_underlined(function):
    def wrapper():
        return "<u>" + function() + "</u>"
    return wrapper

app = Flask(__name__)


@app.route('/bye')
@make_bold
@make_emphasis
@make_underlined
def bye():
    return 'bye!'

@app.route("/<name>/<number>")
@make_bold
@make_emphasis
@make_underlined
def greet(name , number):
    return({f"hello {name} how r u doing? your number is this:{number}"})

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask
import random

random_number = random.randint(0, 9)
print(random_number)

app = Flask(__name__)


@app.route('/')
def home():
    return "<h1>Guess a number between 0 and 9</h1>" \
           "<img src='https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif'/>"


@app.route("/<int:guess>")
def guess_number(guess):
    if guess > random_number:
        return f"""
            <h1 style='color: purple'>Too high, try again!</h1>
            <img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExcXBzeHl2dzk2cGVkaHYwd3Fua3l3ajluZWt5bHlpM24xYmV0MWp4MyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/BXHtzkBTqd9dAemgCL/giphy.gif'/>
            <img src='https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExYjh6d3k4ZmYyYnZlaHQ0YmU1d2xnb3g0dnF0M3k1YnBwbG1scHhoNCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/1LnQKc4eh8BP2/giphy.gif'/>
            <img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExcXBzeHl2dzk2cGVkaHYwd3Fua3l3ajluZWt5bHlpM24xYmV0MWp4MyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/44Eq3Ab5LPYn6/giphy.gif'/>
            """

    elif guess < random_number:
        return "<h1 style='color: red'>Too low, try again!</h1>"\
               "<img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExcXBzeHl2dzk2cGVkaHYwd3Fua3l3ajluZWt5bHlpM24xYmV0MWp4MyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/dIBzteMy7M5H6iy7CX/giphy.gif'/>"
    else:
        return "<h1 style='color: green'>You found me!</h1>" \
               "<img src='https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExdDludXdzNTZrb3RvZ3BoeWJzbmdjNWhpbzc5aGFoeDQzNmQ5bDJicSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/lS6v4CrctoiXgld8tt/giphy.gif'/>"


if __name__ == "__main__":
    app.run(debug=True)
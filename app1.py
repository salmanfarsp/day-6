from flask import Flask


app = Flask(__name__)


@app.route('/hello/<name>')
def hello(name):
    return "Hello salman faris"


@app.route('/student/<student_name>')
def student(student_name):
    return "Welcome salman faris"


if __name__ == "__main__":
    app.run(debug=True)


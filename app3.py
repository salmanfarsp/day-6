from flask import Flask, request, jsonify

app = Flask(__name__)

# Route 1
@app.route('/student')
def student():
    return jsonify({
        "name": "Salman",
        "age": 20,
        "college": "ABC College"
    })

# Route 2
@app.route('/course')
def course():
    return jsonify({
        "course_name": "Python Full Stack",
        "duration": "6 Months"
    })

# Route 3
@app.route('/trainer')
def trainer():
    return jsonify({
        "trainer_name": "John",
        "experience": "5 Years"
    })

# Route 4
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()

    return jsonify({
        "message": "Student added successfully",
        "student": data
    })

if __name__ == '__main__':
    app.run(debug=True)
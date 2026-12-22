from flask import Flask, jsonify
from service import StudentService

app = Flask(__name__)

service = StudentService()
service.load_from_file()

@app.route("/students")
def get_students():
    data = []
    for student in service.students:
        data.append(student.to_dict())
    return jsonify(data)

@app.route("/students/<int:student_id>")
def get_students(student_id):
    result = service.search_student(student_id)
    if result is None:
        return jsonify({"error": "Student not found"})
    else:
        return jsonify(student.to_dict())


if __name__ == "__main__":
    app.run(debug=True)
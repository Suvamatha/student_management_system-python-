from flask import Flask, jsonify, request, render_template
from service import StudentService
from models import Student

app = Flask(__name__)

service = StudentService()
service.load_from_file()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/students")
def get_students():
    data = []
    for student in service.students:
        data.append(student.to_dict())
    return jsonify(data)

@app.route("/students/<int:student_id>")
def get_student(student_id):
    result = service.search_student(student_id)
    if result is None:
        return jsonify({"error": "Student not found"}), 404
    else:
        return jsonify(result.to_dict())

@app.route("/students",methods = ["POST"])
def add_student():
    data = request.get_json()
    student = Student(data["student_id"],data["courses"],data["name"],data["email"])
    sucess = service.add_student(student)
    if sucess is False:
        return jsonify({"error": "Student already exist"}), 409
    else:
        service.save_to_file()
        return jsonify({"message": "Student registered"}),201

@app.route("/students/<int:student_id>",methods = ["DELETE"])
def delete_student(student_id):
    sucess = service.delete_student(student_id)
    if sucess is False:
        return jsonify({"error":"Student not found"}),404
    else:
        service.save_to_file()
        return jsonify({"message":"Student deleted"})

if __name__ == "__main__":
    app.run(debug=True)
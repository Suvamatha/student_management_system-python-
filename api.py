from flask import Flask, jsonify, request, render_template
from service import StudentService
from models import Student

app = Flask(__name__)

service = StudentService()
service.load_from_file()

def check_student_data(data):
    if data is None:
        return "Send the student data as JSON"

    for key in ["student_id", "name", "email", "courses"]:
        if key not in data:
            return "Missing field: " + key

    if not isinstance(data["student_id"], int):
        return "student_id must be a whole number"

    if not isinstance(data["name"], str) or data["name"].strip() == "":
        return "Name cannot be empty"

    if not isinstance(data["email"], str) or "@" not in data["email"] or "." not in data["email"]:
        return "Enter a valid email address"

    if not isinstance(data["courses"], list) or len(data["courses"]) == 0:
        return "courses must be a list with at least one course"

    return None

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
    data = request.get_json(silent=True)
    error = check_student_data(data)
    if error:
        return jsonify({"error": error}),400

    student = Student(data["student_id"],data["courses"],data["name"],data["email"])
    sucess = service.add_student(student)
    if sucess is False:
        return jsonify({"error": "Student already exists"}), 409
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

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)
    error = check_student_data(data)
    if error:
        return jsonify({"error": error}), 400

    if data["student_id"] != student_id:
        return jsonify({"error": "student_id in the data must match the address"}), 400

    success = service.update_student(student_id, data["name"], data["email"], data["courses"])
    if success is False:
        return jsonify({"error": "Student not found"}), 404

    service.save_to_file()
    return jsonify({"message": "Student updated"})

if __name__ == "__main__":
    app.run(debug=True)
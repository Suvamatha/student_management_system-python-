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

if __name__ == "__main__":
    app.run(debug=True)
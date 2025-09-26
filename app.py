from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# --- Database Configuration ---
# SQLite file students.db
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# --- Model ---
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    rollno = db.Column(db.String(50), unique=True, nullable=False)
    student_class = db.Column(db.String(50), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "rollno": self.rollno,
            "class": self.student_class
        }


# --- Create Database ---
with app.app_context():
    db.create_all()


# --- CRUD Routes ---

# Add new student
@app.post("/students")
def add_student():
    data = request.get_json()

    # اگر list ہے تو loop کرو
    if isinstance(data, list):
        for item in data:
            student = Student(
                name=item["name"],
                rollno=item["rollno"],
                student_class=item["class"]
            )
            db.session.add(student)
    else:
        # Single student
        student = Student(
            name=data["name"],
            rollno=data["rollno"],
            student_class=data["class"]
        )
        db.session.add(student)

    db.session.commit()
    return {"message": "Student(s) added successfully!"}



# Get all students
@app.get("/students")
def get_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students])


# Get student by ID
@app.get("/students/<int:student_id>")
def get_student(student_id):
    student = Student.query.get_or_404(student_id)
    return jsonify(student.to_dict())


# Update student
@app.put("/students/<int:student_id>")
def update_student(student_id):
    data = request.get_json()
    student = Student.query.get_or_404(student_id)

    student.name = data.get("name", student.name)
    student.rollno = data.get("rollno", student.rollno)
    student.student_class = data.get("class", student.student_class)

    db.session.commit()
    return jsonify(student.to_dict())


# Delete student
@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    student = Student.query.get_or_404(student_id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({"message": "Student deleted"})


if __name__ == "__main__":
    app.run(debug=True)


        



# Temporary change for PR
print("Testing PR branch")


    
        



    
    
        
    
 









      
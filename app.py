"""
Automated Examination Hall Seating Arrangement System
Main Flask Application - Routes, Database Models, and Initialization
"""

from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///seating_system.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'seating-arrangement-secret-key-2025'

db = SQLAlchemy(app)

# ============ DATABASE MODELS ============

class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll_number = db.Column(db.String(20), unique=True, nullable=False)
    department = db.Column(db.String(50), nullable=False)
    semester = db.Column(db.String(10), nullable=False)
    email = db.Column(db.String(120), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    assignments = db.relationship('SeatingAssignment', backref='student', lazy=True)

    def to_dict(self):
        return {
            'id': self.id, 'name': self.name, 'roll_number': self.roll_number,
            'department': self.department, 'semester': self.semester,
            'email': self.email
        }


class ExaminationHall(db.Model):
    __tablename__ = 'examination_halls'
    id = db.Column(db.Integer, primary_key=True)
    hall_name = db.Column(db.String(100), nullable=False)
    hall_code = db.Column(db.String(20), unique=True, nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    rows = db.Column(db.Integer, default=10)
    columns = db.Column(db.Integer, default=10)
    location = db.Column(db.String(100))
    floor = db.Column(db.String(10))
    is_active = db.Column(db.Boolean, default=True)

    def to_dict(self):
        return {
            'id': self.id, 'hall_name': self.hall_name, 'hall_code': self.hall_code,
            'capacity': self.capacity, 'rows': self.rows, 'columns': self.columns,
            'location': self.location, 'floor': self.floor, 'is_active': self.is_active
        }


class Subject(db.Model):
    __tablename__ = 'subjects'
    id = db.Column(db.Integer, primary_key=True)
    subject_code = db.Column(db.String(20), unique=True, nullable=False)
    subject_name = db.Column(db.String(200), nullable=False)
    department = db.Column(db.String(50), nullable=False)
    semester = db.Column(db.String(10), nullable=False)
    total_students = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            'id': self.id, 'subject_code': self.subject_code,
            'subject_name': self.subject_name, 'department': self.department,
            'semester': self.semester, 'total_students': self.total_students
        }


class Examination(db.Model):
    __tablename__ = 'examinations'
    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    exam_date = db.Column(db.Date, nullable=False)
    exam_time = db.Column(db.String(20), nullable=False)
    duration = db.Column(db.Integer, nullable=False)  # in minutes
    exam_type = db.Column(db.String(20), default='theory')  # theory, practical
    semester = db.Column(db.String(10), nullable=False)
    subject = db.relationship('Subject', backref='examinations', lazy=True)

    def to_dict(self):
        return {
            'id': self.id, 'subject_id': self.subject_id,
            'subject_name': self.subject.subject_name if self.subject else '',
            'exam_date': str(self.exam_date), 'exam_time': self.exam_time,
            'duration': self.duration, 'exam_type': self.exam_type,
            'semester': self.semester
        }


class SeatingAssignment(db.Model):
    __tablename__ = 'seating_assignments'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    hall_id = db.Column(db.Integer, db.ForeignKey('examination_halls.id'), nullable=False)
    exam_id = db.Column(db.Integer, db.ForeignKey('examinations.id'), nullable=False)
    seat_number = db.Column(db.String(10), nullable=False)
    row_number = db.Column(db.Integer, nullable=False)
    column_number = db.Column(db.Integer, nullable=False)
    assigned_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_confirmed = db.Column(db.Boolean, default=False)
    hall = db.relationship('ExaminationHall', backref='assignments', lazy=True)
    exam = db.relationship('Examination', backref='assignments', lazy=True)

    def to_dict(self):
        return {
            'id': self.id, 'student_id': self.student_id,
            'student_name': self.student.name if self.student else '',
            'hall_id': self.hall_id, 'hall_name': self.hall.hall_name if self.hall else '',
            'exam_id': self.exam_id, 'seat_number': self.seat_number,
            'row_number': self.row_number, 'column_number': self.column_number
        }


class AllocationLog(db.Model):
    __tablename__ = 'allocation_logs'
    id = db.Column(db.Integer, primary_key=True)
    exam_id = db.Column(db.Integer, nullable=False)
    total_students = db.Column(db.Integer, nullable=False)
    halls_used = db.Column(db.Integer, nullable=False)
    total_capacity = db.Column(db.Integer, nullable=False)
    capacity_utilization = db.Column(db.Float, default=0.0)
    duplicate_prevented = db.Column(db.Integer, default=0)
    generated_at = db.Column(db.DateTime, default=datetime.utcnow)


# ============ FLASK ROUTES ============

@app.route('/')
def index():
    """Home page with system overview"""
    student_count = Student.query.count()
    hall_count = ExaminationHall.query.filter_by(is_active=True).count()
    exam_count = Examination.query.count()
    assignment_count = SeatingAssignment.query.count()
    
    stats = {
        'total_students': student_count,
        'active_halls': hall_count,
        'total_exams': exam_count,
        'total_assignments': assignment_count,
        'system_status': 'operational',
        'last_updated': datetime.utcnow().isoformat()
    }
    return jsonify(stats)


@app.route('/api/students', methods=['GET', 'POST'])
def handle_students():
    """Manage student records"""
    if request.method == 'POST':
        data = request.get_json()
        student = Student(
            name=data['name'],
            roll_number=data['roll_number'],
            department=data['department'],
            semester=data['semester'],
            email=data.get('email', '')
        )
        db.session.add(student)
        db.session.commit()
        return jsonify(student.to_dict()), 201
    
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students])


@app.route('/api/halls', methods=['GET', 'POST'])
def handle_halls():
    """Manage examination halls"""
    if request.method == 'POST':
        data = request.get_json()
        hall = ExaminationHall(
            hall_name=data['hall_name'],
            hall_code=data['hall_code'],
            capacity=data['capacity'],
            rows=data.get('rows', 10),
            columns=data.get('columns', 10),
            location=data.get('location', ''),
            floor=data.get('floor', '')
        )
        db.session.add(hall)
        db.session.commit()
        return jsonify(hall.to_dict()), 201
    
    halls = ExaminationHall.query.filter_by(is_active=True).all()
    return jsonify([h.to_dict() for h in halls])


@app.route('/api/examinations', methods=['GET', 'POST'])
def handle_examinations():
    """Manage examination schedules"""
    if request.method == 'POST':
        data = request.get_json()
        exam = Examination(
            subject_id=data['subject_id'],
            exam_date=data['exam_date'],
            exam_time=data['exam_time'],
            duration=data['duration'],
            exam_type=data.get('exam_type', 'theory'),
            semester=data['semester']
        )
        db.session.add(exam)
        db.session.commit()
        return jsonify(exam.to_dict()), 201
    
    exams = Examination.query.all()
    return jsonify([e.to_dict() for e in exams])


@app.route('/api/arrange/<int:exam_id>', methods=['POST'])
def arrange_seating(exam_id):
    """Generate seating arrangement for an examination"""
    from seating_generator import SeatingGenerator
    generator = SeatingGenerator(db)
    result = generator.generate_seating(exam_id)
    return jsonify(result)


@app.route('/api/assignments/<int:exam_id>', methods=['GET'])
def get_assignments(exam_id):
    """Get all seating assignments for an examination"""
    assignments = SeatingAssignment.query.filter_by(exam_id=exam_id).all()
    return jsonify([a.to_dict() for a in assignments])


@app.route('/api/duplicates/<int:exam_id>', methods=['GET'])
def check_duplicates(exam_id):
    """Check for duplicate seat assignments"""
    assignments = SeatingAssignment.query.filter_by(exam_id=exam_id).all()
    seen = {}
    duplicates = []
    
    for assignment in assignments:
        key = f"{assignment.hall_id}_{assignment.seat_number}"
        if key in seen:
            duplicates.append({
                'seat': assignment.seat_number,
                'hall': assignment.hall.hall_name if assignment.hall else '',
                'student1': seen[key],
                'student2': assignment.student.name if assignment.student else ''
            })
        else:
            seen[key] = assignment.student.name if assignment.student else ''
    
    return jsonify({
        'exam_id': exam_id,
        'total_assignments': len(assignments),
        'duplicate_count': len(duplicates),
        'duplicates': duplicates
    })


@app.route('/api/utilization/<int:exam_id>', methods=['GET'])
def get_utilization(exam_id):
    """Get hall utilization statistics for an examination"""
    assignments = SeatingAssignment.query.filter_by(exam_id=exam_id).all()
    halls = ExaminationHall.query.filter_by(is_active=True).all()
    
    total_capacity = sum(h.capacity for h in halls)
    assigned = len(assignments)
    utilization = (assigned / total_capacity * 100) if total_capacity > 0 else 0
    
    hall_utilization = []
    for hall in halls:
        hall_assignments = sum(1 for a in assignments if a.hall_id == hall.id)
        hall_utilization.append({
            'hall': hall.hall_name,
            'capacity': hall.capacity,
            'assigned': hall_assignments,
            'utilization': (hall_assignments / hall.capacity * 100) if hall.capacity > 0 else 0
        })
    
    return jsonify({
        'total_capacity': total_capacity,
        'total_assigned': assigned,
        'overall_utilization': round(utilization, 2),
        'hall_details': hall_utilization
    })


@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get system-wide analytics"""
    from analytics_service import generate_all_charts
    generate_all_charts()
    
    stats = {
        'total_students': Student.query.count(),
        'total_halls': ExaminationHall.query.filter_by(is_active=True).count(),
        'total_exams': Examination.query.count(),
        'total_assignments': SeatingAssignment.query.count(),
        'charts_generated': True,
        'chart_files': [
            'hall_capacity_distribution.png',
            'seat_utilization_summary.png',
            'examination_schedule.png',
            'department_distribution.png',
            'duplicate_prevention_results.png',
            'monthly_allocation_trends.png',
            'capacity_optimization_comparison.png'
        ]
    }
    return jsonify(stats)


@app.route('/api/print/hall/<int:exam_id>/<int:hall_id>', methods=['GET'])
def print_hall_chart(exam_id, hall_id):
    """Generate printable hall seating chart"""
    assignments = SeatingAssignment.query.filter_by(
        exam_id=exam_id, hall_id=hall_id
    ).all()
    
    hall = ExaminationHall.query.get(hall_id)
    chart = {
        'hall_name': hall.hall_name,
        'exam_date': str(Examination.query.get(exam_id).exam_date) if Examination.query.get(exam_id) else '',
        'total_seats': hall.capacity,
        'assigned_seats': len(assignments),
        'assignments': [a.to_dict() for a in assignments]
    }
    return jsonify(chart)


@app.route('/api/print/attendance/<int:exam_id>', methods=['GET'])
def print_attendance_sheet(exam_id):
    """Generate printable attendance sheet"""
    assignments = SeatingAssignment.query.filter_by(exam_id=exam_id).all()
    exam = Examination.query.get(exam_id)
    
    attendance = {
        'exam_name': exam.subject.subject_name if exam and exam.subject else '',
        'exam_date': str(exam.exam_date) if exam else '',
        'exam_time': exam.exam_time if exam else '',
        'total_students': len(assignments),
        'students': []
    }
    
    for a in assignments:
        attendance['students'].append({
            'seat_number': a.seat_number,
            'name': a.student.name if a.student else '',
            'roll_number': a.student.roll_number if a.student else '',
            'department': a.student.department if a.student else '',
            'hall': a.hall.hall_name if a.hall else '',
            'attendance': ''
        })
    
    return jsonify(attendance)


# ============ INITIALIZE ============

def init_db():
    """Initialize the database with sample data"""
    with app.app_context():
        db.create_all()
        
        # Add sample data if empty
        if Student.query.count() == 0:
            students = [
                Student(name='Amit Kumar', roll_number='2025CS001', department='Computer Science', semester='6', email='amit@university.edu'),
                Student(name='Priya Sharma', roll_number='2025CS002', department='Computer Science', semester='6', email='priya@university.edu'),
                Student(name='Rahul Verma', roll_number='2025CS003', department='Computer Science', semester='6', email='rahul@university.edu'),
                Student(name='Sneha Patel', roll_number='2025CS004', department='Computer Science', semester='6', email='sneha@university.edu'),
                Student(name='Vikram Singh', roll_number='2025IT001', department='Information Technology', semester='6', email='vikram@university.edu'),
                Student(name='Ananya Gupta', roll_number='2025IT002', department='Information Technology', semester='6', email='ananya@university.edu'),
                Student(name='Karthik Reddy', roll_number='2025IT003', department='Information Technology', semester='6', email='karthik@university.edu'),
                Student(name='Deepika Nair', roll_number='2025IT004', department='Information Technology', semester='6', email='deepika@university.edu'),
                Student(name='Rohan Mehta', roll_number='2025EC001', department='Electronics', semester='6', email='rohan@university.edu'),
                Student(name='Kavya Joshi', roll_number='2025EC002', department='Electronics', semester='6', email='kavya@university.edu'),
                Student(name='Aditya Sharma', roll_number='2025EC003', department='Electronics', semester='6', email='aditya@university.edu'),
                Student(name='Meera Agarwal', roll_number='2025EC004', department='Electronics', semester='6', email='meera@university.edu'),
                Student(name='Suresh Kumar', roll_number='2025ME001', department='Mechanical', semester='6', email='suresh@university.edu'),
                Student(name='Divya Patel', roll_number='2025ME002', department='Mechanical', semester='6', email='divya@university.edu'),
                Student(name='Manoj Reddy', roll_number='2025ME003', department='Mechanical', semester='6', email='manoj@university.edu'),
                Student(name='Pooja Singh', roll_number='2025CE001', department='Civil Engineering', semester='6', email='pooja@university.edu'),
                Student(name='Rajesh Kumar', roll_number='2025CE002', department='Civil Engineering', semester='6', email='rajesh@university.edu'),
                Student(name='Nisha Gupta', roll_number='2025CE003', department='Civil Engineering', semester='6', email='nisha@university.edu'),
                Student(name='Arjun Nair', roll_number='2025EE001', department='Electrical', semester='6', email='arjun@university.edu'),
                Student(name='Sanjana Verma', roll_number='2025EE002', department='Electrical', semester='6', email='sanjana@university.edu'),
            ]
            db.session.add_all(students)
        
        if ExaminationHall.query.count() == 0:
            halls = [
                ExaminationHall(hall_name='Hall A - Main Block', hall_code='HA', capacity=60, rows=6, columns=10, location='Main Block', floor='1st Floor'),
                ExaminationHall(hall_name='Hall B - Science Block', hall_code='HB', capacity=50, rows=5, columns=10, location='Science Block', floor='2nd Floor'),
                ExaminationHall(hall_name='Hall C - Engineering Block', hall_code='HC', capacity=40, rows=5, columns=8, location='Engineering Block', floor='1st Floor'),
                ExaminationHall(hall_name='Hall D - Arts Block', hall_code='HD', capacity=35, rows=5, columns=7, location='Arts Block', floor='Ground Floor'),
                ExaminationHall(hall_name='Hall E - Annex', hall_code='HE', capacity=30, rows=5, columns=6, location='Annex', floor='Ground Floor'),
            ]
            db.session.add_all(halls)
        
        if Subject.query.count() == 0:
            subjects = [
                Subject(subject_code='CS301', subject_name='Data Structures and Algorithms', department='Computer Science', semester='6', total_students=50),
                Subject(subject_code='CS302', subject_name='Operating Systems', department='Computer Science', semester='6', total_students=45),
                Subject(subject_code='CS303', subject_name='Database Management Systems', department='Computer Science', semester='6', total_students=48),
                Subject(subject_code='IT301', subject_name='Web Technologies', department='Information Technology', semester='6', total_students=42),
                Subject(subject_code='IT302', subject_name='Software Engineering', department='Information Technology', semester='6', total_students=40),
                Subject(subject_code='EC301', subject_name='Digital Electronics', department='Electronics', semester='6', total_students=38),
                Subject(subject_code='EC302', subject_name='Communication Systems', department='Electronics', semester='6', total_students=35),
                Subject(subject_code='ME301', subject_name='Thermodynamics', department='Mechanical', semester='6', total_students=30),
                Subject(subject_code='CE301', subject_name='Structural Analysis', department='Civil Engineering', semester='6', total_students=28),
                Subject(subject_code='EE301', subject_name='Power Systems', department='Electrical', semester='6', total_students=25),
            ]
            db.session.add_all(subjects)
        
        db.session.commit()
        print("Database initialized with sample data.")


if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)

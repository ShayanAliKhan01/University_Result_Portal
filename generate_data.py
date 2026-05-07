import json

courses_data = {
    1: [
        {"code": "CT-153", "title": "Programming Fundamentals", "credits": 4},
        {"code": "CT-162", "title": "Discrete Structures", "credits": 3},
        {"code": "MT-114", "title": "Calculus", "credits": 3},
        {"code": "HS-104", "title": "Functional English", "credits": 3},
        {"code": "PH-122", "title": "Applied Physics", "credits": 4},
        {"code": "HS-105", "title": "Pakistan Studies", "credits": 2},
    ],
    2: [
        {"code": "CT-157", "title": "Object Oriented Programming", "credits": 4},
        {"code": "CT-258", "title": "Financial Accounting", "credits": 3},
        {"code": "MT-215", "title": "Differential Equations", "credits": 3},
        {"code": "EE-119", "title": "Fundamentals of Electrical Engg", "credits": 4},
        {"code": "HS-205", "title": "Islamic Studies", "credits": 2},
        {"code": "CT-161", "title": "Computing Essentials", "credits": 3},
    ],
    3: [
        {"code": "CT-251", "title": "Data Structures and Algorithms", "credits": 4},
        {"code": "CT-255", "title": "Assembly Language Programming", "credits": 4},
        {"code": "MT-331", "title": "Probability & Statistics", "credits": 3},
        {"code": "EA-204", "title": "Engineering Economics", "credits": 3},
        {"code": "EE-221", "title": "Basic Electronics", "credits": 4},
        {"code": "HS-218", "title": "Business Communication", "credits": 3},
    ],
    4: [
        {"code": "CT-257", "title": "Database Management Systems", "credits": 4},
        {"code": "CT-254", "title": "Operating Systems", "credits": 4},
        {"code": "CT-259", "title": "Software Engineering", "credits": 3},
        {"code": "MT-442", "title": "Numerical Methods", "credits": 3},
        {"code": "CT-260", "title": "Computer Architecture", "credits": 3},
        {"code": "HS-219", "title": "Professional Ethics", "credits": 2},
    ]
}

semesters = [
    {"id": 1, "name": "Fall 2023", "sd": "2023-10-01", "ed": "2024-02-15"},
    {"id": 2, "name": "Spring 2024", "sd": "2024-03-01", "ed": "2024-07-15"},
    {"id": 3, "name": "Fall 2024", "sd": "2024-10-01", "ed": "2025-02-15"},
    {"id": 4, "name": "Spring 2025", "sd": "2025-03-01", "ed": "2025-07-15"}
]

sql = """-- Dummy Data for NED Result Portal Database (BCIT)

INSERT INTO roles (name) VALUES ('Admin'), ('Instructor'), ('Student');
INSERT INTO users (username, password_hash, role_id) VALUES
('admin', 'hash1', 1), ('dr_smith', 'hash2', 2), ('dr_jones', 'hash3', 2),
('student1', 'hash4', 3), ('student2', 'hash5', 3);

INSERT INTO faculties (name) VALUES ('Information Sciences and Humanities');
INSERT INTO departments (name, faculty_id) VALUES ('Computer Science & IT', 1), ('Mathematics', 1);
INSERT INTO programs (name, department_id, total_semesters) VALUES ('BCIT', 1, 8);

INSERT INTO students (user_id, first_name, last_name, email, dob, program_id, enrollment_date) VALUES
(4, 'Ali', 'Khan', 'ali.khan@neduet.edu.pk', '2004-01-15', 1, '2023-10-01'),
(5, 'Aisha', 'Ahmed', 'aisha.ahmed@neduet.edu.pk', '2004-05-20', 1, '2023-10-01');

INSERT INTO instructors (user_id, first_name, last_name, email, department_id, hire_date) VALUES
(2, 'Robert', 'Smith', 'r.smith@neduet.edu.pk', 1, '2015-08-01'),
(3, 'Emily', 'Jones', 'e.jones@neduet.edu.pk', 2, '2018-01-15');

INSERT INTO assessment_types (name) VALUES ('Quiz'), ('Midterm'), ('Final'), ('Assignment');
INSERT INTO grade_scales (letter_grade, min_percentage, max_percentage, gpa_point) VALUES
('A', 90.00, 100.00, 4.00), ('B+', 85.00, 89.99, 3.50), ('B', 80.00, 84.99, 3.00),
('C+', 75.00, 79.99, 2.50), ('C', 70.00, 74.99, 2.00), ('D', 60.00, 69.99, 1.00),
('F', 0.00, 59.99, 0.00);

INSERT INTO exam_venues (room_number, capacity, building) VALUES ('Room 101', 50, 'CS Dept'), ('Main Hall', 200, 'Admin Block');

"""

for sem in semesters:
    sql += f"INSERT INTO semesters (name, start_date, end_date, is_active) VALUES ('{sem['name']}', '{sem['sd']}', '{sem['ed']}', FALSE);\n"

sql += "\n"

# Variables to keep track of IDs
c_id = 1
co_id = 1
enroll_id = 1
ass_id = 1
res_id = 1

mock_courses = []
mock_results = []

import random

for sem_id, courses in courses_data.items():
    for c in courses:
        # insert course
        sql += f"INSERT INTO courses (code, title, credits, department_id) VALUES ('{c['code']}', '{c['title']}', {c['credits']}, 1);\n"
        mock_courses.append({"id": c_id, "code": c["code"], "title": c["title"], "credits": c["credits"], "semesterId": sem_id})
        
        # insert offering
        sql += f"INSERT INTO course_offerings (course_id, semester_id, instructor_id, section) VALUES ({c_id}, {sem_id}, 1, 'A');\n"
        
        # enroll students
        sql += f"INSERT INTO enrollments (student_id, course_offering_id, status) VALUES (1, {co_id}, 'Completed');\n"
        e1 = enroll_id; enroll_id += 1
        sql += f"INSERT INTO enrollments (student_id, course_offering_id, status) VALUES (2, {co_id}, 'Completed');\n"
        e2 = enroll_id; enroll_id += 1
        
        # insert assessments
        sql += f"INSERT INTO assessments (course_offering_id, assessment_type_id, title, max_marks, weightage, assessment_date) VALUES ({co_id}, 2, 'Midterm', 100, 30, '2023-11-01');\n"
        a_mid = ass_id; ass_id += 1
        sql += f"INSERT INTO assessments (course_offering_id, assessment_type_id, title, max_marks, weightage, assessment_date) VALUES ({co_id}, 3, 'Final', 100, 50, '2023-12-01');\n"
        a_fin = ass_id; ass_id += 1
        sql += f"INSERT INTO assessments (course_offering_id, assessment_type_id, title, max_marks, weightage, assessment_date) VALUES ({co_id}, 4, 'Assignment', 50, 20, '2023-10-15');\n"
        a_ass = ass_id; ass_id += 1
        
        # generate results for student 1
        m1 = random.randint(70, 95); f1 = random.randint(70, 95); as1 = random.randint(35, 48)
        sql += f"INSERT INTO results (assessment_id, enrollment_id, marks_obtained) VALUES ({a_mid}, {e1}, {m1}), ({a_fin}, {e1}, {f1}), ({a_ass}, {e1}, {as1});\n"
        mock_results.append({"studentId": 1, "courseId": c_id, "semesterId": sem_id, "assessmentType": "Midterm", "marksObtained": m1, "maxMarks": 100, "weight": 30})
        mock_results.append({"studentId": 1, "courseId": c_id, "semesterId": sem_id, "assessmentType": "Final", "marksObtained": f1, "maxMarks": 100, "weight": 50})
        mock_results.append({"studentId": 1, "courseId": c_id, "semesterId": sem_id, "assessmentType": "Assignment", "marksObtained": as1, "maxMarks": 50, "weight": 20})
        
        # generate results for student 2
        m2 = random.randint(65, 90); f2 = random.randint(65, 90); as2 = random.randint(30, 45)
        sql += f"INSERT INTO results (assessment_id, enrollment_id, marks_obtained) VALUES ({a_mid}, {e2}, {m2}), ({a_fin}, {e2}, {f2}), ({a_ass}, {e2}, {as2});\n"
        mock_results.append({"studentId": 2, "courseId": c_id, "semesterId": sem_id, "assessmentType": "Midterm", "marksObtained": m2, "maxMarks": 100, "weight": 30})
        mock_results.append({"studentId": 2, "courseId": c_id, "semesterId": sem_id, "assessmentType": "Final", "marksObtained": f2, "maxMarks": 100, "weight": 50})
        mock_results.append({"studentId": 2, "courseId": c_id, "semesterId": sem_id, "assessmentType": "Assignment", "marksObtained": as2, "maxMarks": 50, "weight": 20})
        
        c_id += 1
        co_id += 1
        
with open("c:/Users/a/Desktop/database/seed.sql", "w") as f:
    f.write(sql)

mock_js = f'''
export const mockStudents = [
  {{ id: 1, firstName: "Ali", lastName: "Khan", email: "ali.khan@neduet.edu.pk", program: "BCIT (Bachelors in Computer & IT)" }},
  {{ id: 2, firstName: "Aisha", lastName: "Ahmed", email: "aisha.ahmed@neduet.edu.pk", program: "BCIT (Bachelors in Computer & IT)" }}
];

export const mockSemesters = {json.dumps(semesters, indent=2)};

export const mockCourses = {json.dumps(mock_courses, indent=2)};

export const mockResults = {json.dumps(mock_results, indent=2)};

export const mockFeeStatus = {{
  1: {{ amountDue: 45000, amountPaid: 45000, isCleared: true }},
  2: {{ amountDue: 45000, amountPaid: 30000, isCleared: false }}
}};

export const mockAttendance = [
  {{ studentId: 1, present: 95, total: 100 }},
  {{ studentId: 2, present: 85, total: 100 }}
];
'''

with open("c:/Users/a/Desktop/database/frontend/src/mockData.js", "w") as f:
    f.write(mock_js)

print("Data generation complete.")

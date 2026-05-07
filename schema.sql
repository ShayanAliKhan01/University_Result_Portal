-- Database Schema for Result Portal
-- Entities: 21

-- 1. Roles
CREATE TABLE roles (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL UNIQUE -- e.g., Admin, Student, Instructor
);

-- 2. Users
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id)
);

-- 3. Faculties
CREATE TABLE faculties (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- 4. Departments
CREATE TABLE departments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE,
    faculty_id INT NOT NULL,
    FOREIGN KEY (faculty_id) REFERENCES faculties(id)
);

-- 5. Programs
CREATE TABLE programs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE, -- e.g., Bachelor of Computer Science
    department_id INT NOT NULL,
    total_semesters INT NOT NULL,
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

-- 6. Students
CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    dob DATE NOT NULL,
    program_id INT NOT NULL,
    enrollment_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (program_id) REFERENCES programs(id)
);

-- 7. Instructors
CREATE TABLE instructors (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    department_id INT NOT NULL,
    hire_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

-- 8. Semesters
CREATE TABLE semesters (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL, -- e.g., Fall 2024
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    is_active BOOLEAN DEFAULT FALSE
);

-- 9. Courses
CREATE TABLE courses (
    id INT PRIMARY KEY AUTO_INCREMENT,
    code VARCHAR(20) NOT NULL UNIQUE, -- e.g., CS101
    title VARCHAR(100) NOT NULL,
    credits INT NOT NULL,
    department_id INT NOT NULL,
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

-- 10. Course_Prerequisites
CREATE TABLE course_prerequisites (
    course_id INT NOT NULL,
    prerequisite_id INT NOT NULL,
    PRIMARY KEY (course_id, prerequisite_id),
    FOREIGN KEY (course_id) REFERENCES courses(id),
    FOREIGN KEY (prerequisite_id) REFERENCES courses(id)
);

-- 11. Course_Offerings
CREATE TABLE course_offerings (
    id INT PRIMARY KEY AUTO_INCREMENT,
    course_id INT NOT NULL,
    semester_id INT NOT NULL,
    instructor_id INT NOT NULL,
    section VARCHAR(10) NOT NULL, -- e.g., Section A
    FOREIGN KEY (course_id) REFERENCES courses(id),
    FOREIGN KEY (semester_id) REFERENCES semesters(id),
    FOREIGN KEY (instructor_id) REFERENCES instructors(id),
    UNIQUE (course_id, semester_id, section)
);

-- 12. Enrollments
CREATE TABLE enrollments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    course_offering_id INT NOT NULL,
    status VARCHAR(20) DEFAULT 'Enrolled', -- Enrolled, Dropped, Completed
    enrollment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_offering_id) REFERENCES course_offerings(id),
    UNIQUE (student_id, course_offering_id)
);

-- 13. Assessment_Types
CREATE TABLE assessment_types (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL UNIQUE -- Quiz, Midterm, Final, Assignment
);

-- 14. Assessments
CREATE TABLE assessments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    course_offering_id INT NOT NULL,
    assessment_type_id INT NOT NULL,
    title VARCHAR(100) NOT NULL,
    max_marks DECIMAL(5,2) NOT NULL,
    weightage DECIMAL(5,2) NOT NULL, -- Percentage weight in final grade (e.g., 20.00 for 20%)
    assessment_date DATE NOT NULL,
    FOREIGN KEY (course_offering_id) REFERENCES course_offerings(id),
    FOREIGN KEY (assessment_type_id) REFERENCES assessment_types(id)
);

-- 15. Results
CREATE TABLE results (
    id INT PRIMARY KEY AUTO_INCREMENT,
    assessment_id INT NOT NULL,
    enrollment_id INT NOT NULL,
    marks_obtained DECIMAL(5,2) NOT NULL,
    grading_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (assessment_id) REFERENCES assessments(id),
    FOREIGN KEY (enrollment_id) REFERENCES enrollments(id),
    UNIQUE (assessment_id, enrollment_id)
);

-- 16. Grade_Scales
CREATE TABLE grade_scales (
    id INT PRIMARY KEY AUTO_INCREMENT,
    letter_grade VARCHAR(2) NOT NULL UNIQUE,
    min_percentage DECIMAL(5,2) NOT NULL,
    max_percentage DECIMAL(5,2) NOT NULL,
    gpa_point DECIMAL(3,2) NOT NULL
);

-- 17. Attendance
CREATE TABLE attendance (
    id INT PRIMARY KEY AUTO_INCREMENT,
    enrollment_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status VARCHAR(10) NOT NULL, -- Present, Absent, Late
    FOREIGN KEY (enrollment_id) REFERENCES enrollments(id),
    UNIQUE (enrollment_id, attendance_date)
);

-- 18. Exam_Venues
CREATE TABLE exam_venues (
    id INT PRIMARY KEY AUTO_INCREMENT,
    room_number VARCHAR(20) NOT NULL UNIQUE,
    capacity INT NOT NULL,
    building VARCHAR(100) NOT NULL
);

-- 19. Exam_Schedules
CREATE TABLE exam_schedules (
    id INT PRIMARY KEY AUTO_INCREMENT,
    assessment_id INT NOT NULL,
    venue_id INT NOT NULL,
    start_time DATETIME NOT NULL,
    end_time DATETIME NOT NULL,
    FOREIGN KEY (assessment_id) REFERENCES assessments(id),
    FOREIGN KEY (venue_id) REFERENCES exam_venues(id),
    UNIQUE (assessment_id)
);

-- 20. Fee_Records
CREATE TABLE fee_records (
    id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    semester_id INT NOT NULL,
    amount_due DECIMAL(10,2) NOT NULL,
    amount_paid DECIMAL(10,2) DEFAULT 0.00,
    is_cleared BOOLEAN DEFAULT FALSE,
    due_date DATE NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (semester_id) REFERENCES semesters(id)
);

-- 21. Grade_Appeals
CREATE TABLE grade_appeals (
    id INT PRIMARY KEY AUTO_INCREMENT,
    result_id INT NOT NULL,
    appeal_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    reason TEXT NOT NULL,
    status VARCHAR(20) DEFAULT 'Pending', -- Pending, Approved, Rejected
    resolution_notes TEXT,
    FOREIGN KEY (result_id) REFERENCES results(id)
);

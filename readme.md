# NED University Result Portal (BCIT)

## Overview
This database semester project models a comprehensive university **Result Portal** specifically tailored for **NED University of Engineering and Technology**, focusing on the **BCIT (Bachelor of Computer Science and Information Technology)** degree program.

It features a robust database schema with 21 entities and is bundled with a modern React/Vite front-end application to present the data beautifully. The dummy data scales across **4 distinct semesters** with **6 subjects per semester** (24 total courses).

## Proposed Entities (21 Total)

### Core Academic Structure
1. **Faculties**: Main university faculties (e.g., Faculty of Information Sciences and Humanities).
2. **Departments**: Sub-departments within faculties (e.g., Computer Science & IT).
3. **Programs**: Degree programs offered (e.g., BCIT).
4. **Semesters**: Academic terms (e.g., Fall 2023, Spring 2024, Fall 2024, Spring 2025).

### Users & People
5. **Roles**: Access levels (e.g., Admin, Student, Instructor).
6. **Users**: System login accounts for all individuals.
7. **Students**: Student-specific information.
8. **Instructors**: Teacher-specific information.

### Courses & Enrollments
9. **Courses**: Master catalog of all 24 BCIT subjects.
10. **Course_Prerequisites**: Rules for which courses must be taken first.
11. **Course_Offerings**: Instances of courses taught in a specific semester.
12. **Enrollments**: Mapping of students registered to specific course offerings.

### Results & Assessments (The Core Features)
13. **Assessment_Types**: Categories like Midterm, Final, Quiz, Assignment.
14. **Assessments**: Specific tests/assignments created for a course offering.
15. **Results**: Actual marks/scores obtained by students across all 24 courses.
16. **Grade_Scales**: Rules converting percentages to letter grades and GPA.

### Extra Features
17. **Attendance**: Tracking daily student attendance for courses.
18. **Exam_Venues**: Physical locations/rooms for exams.
19. **Exam_Schedules**: Timetable mapping assessments to venues and dates.
20. **Fee_Records**: Tracking if a student has cleared their dues.
21. **Grade_Appeals**: Tracking requests from students to recheck their exam papers.

## Running the Web UI
1. Navigate to the `frontend` directory.
2. Run `npm install` (if not done already).
3. Run `npm run dev`.
4. Open the `localhost` URL in your browser to view the beautiful NED Result Portal!

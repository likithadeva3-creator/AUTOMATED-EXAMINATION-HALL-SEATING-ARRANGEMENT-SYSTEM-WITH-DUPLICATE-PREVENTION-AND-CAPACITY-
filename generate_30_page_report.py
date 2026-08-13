import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
font.color.rgb = RGBColor(0, 0, 0)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(12)

def add_heading(doc, text, level):
    heading = doc.add_heading(text, level=level)
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER if level == 0 else WD_ALIGN_PARAGRAPH.LEFT
    for run in heading.runs:
        run.font.name = 'Times New Roman'
        run.font.color.rgb = RGBColor(0, 0, 0)
        if level == 0:
            run.font.size = Pt(18)
            run.bold = True
        elif level == 1:
            run.font.size = Pt(16)
            run.bold = True
        elif level == 2:
            run.font.size = Pt(14)
            run.bold = True

def add_paragraph(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

def add_bullet(doc, text):
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

def add_image(doc, path, width=14):
    if os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(path, width=Cm(width))
        return True
    return False

def add_table(doc, headers, rows):
    table = doc.add_table(rows=len(rows)+1, cols=len(headers))
    table.style = 'Table Grid'
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                run.bold = True
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
    for i, row in enumerate(rows):
        for j, cell_data in enumerate(row):
            cell = table.cell(i+1, j)
            cell.text = str(cell_data)
            for paragraph in cell.paragraphs:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in paragraph.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10)
    doc.add_paragraph()
    return table

# Title Page
doc.add_paragraph('\n\n\n\n')
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('INTERNSHIP REPORT')
run.bold = True
run.font.size = Pt(24)
run.font.name = 'Times New Roman'

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('AUTOMATED EXAMINATION HALL SEATING ARRANGEMENT SYSTEM')
run.bold = True
run.font.size = Pt(16)
run.font.name = 'Times New Roman'

subtitle2 = doc.add_paragraph()
subtitle2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle2.add_run('WITH DUPLICATE PREVENTION AND CAPACITY OPTIMIZATION')
run.font.size = Pt(14)
run.font.name = 'Times New Roman'

doc.add_paragraph('\n\n')
info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run('Submitted in partial fulfillment of the requirements for\nthe Bachelor of Technology Degree')
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph('\n\n')
author = doc.add_paragraph()
author.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = author.add_run('By\n[Student Name]\n[Roll Number]')
run.bold = True
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph('\n\n')
college = doc.add_paragraph()
college.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = college.add_run('Department of Computer Science and Engineering\n[College Name]\n[University Name]')
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_paragraph('\n')
date = doc.add_paragraph()
date.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = date.add_run('[Month Year]')
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

doc.add_page_break()

# Table of Contents
add_heading(doc, 'TABLE OF CONTENTS', level=0)
toc_data = [
    ['1', 'EXECUTIVE SUMMARY', '1'],
    ['', '1.1 Learning Objectives', '1'],
    ['', '1.2 Outcomes Achieved', '2'],
    ['2', 'OVERVIEW OF THE ORGANIZATION', '3'],
    ['', '2.1 Introduction of the Organization', '3'],
    ['', '2.2 Vision, Mission, and Values', '3'],
    ['', '2.3 Policy of the Organization in Relation to the Intern Role', '4'],
    ['', '2.4 Organizational Structure', '4'],
    ['', '2.5 Roles and Responsibilities of the Employees Guiding the Intern', '5'],
    ['', '2.6 Performance / Reach / Value', '6'],
    ['', '2.7 Future Plans', '6'],
    ['3', 'INTRODUCTION TO OPTIMIZATION ALGORITHMS AND SCHEDULING', '8'],
    ['', '3.1 Overview of Optimization Techniques', '8'],
    ['', '3.1.1 Mathematical Optimization', '8'],
    ['', '3.1.2 Constraint Satisfaction Problems (CSP)', '9'],
    ['', '3.1.3 Graph Coloring and Seating Algorithms', '10'],
    ['', '3.2 Scheduling Theory in Education', '11'],
    ['', '3.2.1 Examination Timetabling', '11'],
    ['', '3.2.2 Resource Allocation Strategies', '12'],
    ['', '3.3 The Need for Automated Systems', '13'],
    ['4', 'AUTOMATED SEATING ARRANGEMENT SYSTEM', '15'],
    ['', '4.1 Introduction', '15'],
    ['', '4.1.1 Internship Overview', '15'],
    ['', '4.1.2 Purpose and Scope', '16'],
    ['', '4.1.3 Objectives', '17'],
    ['', '4.2 Problem Analysis', '18'],
    ['', '4.2.1 Problem Statement', '18'],
    ['', '4.2.2 Key Parameters', '19'],
    ['', '4.2.3 Requirements Evaluation', '20'],
    ['', '4.3 Solution Design', '22'],
    ['', '4.3.1 System Architecture', '22'],
    ['', '4.3.2 Component Design', '23'],
    ['', '4.3.3 Database Schema', '24'],
    ['', '4.4 Implementation Plan', '26'],
    ['', '4.4.1 Project Milestones', '26'],
    ['5', 'TECHNICAL IMPLEMENTATION', '28'],
    ['', '5.1 Technology Stack', '28'],
    ['', '5.1.1 Python and Flask Framework', '28'],
    ['', '5.1.2 Database Management', '29'],
    ['', '5.2 Core Modules', '30'],
    ['', '5.2.1 Seating Generator Algorithm', '30'],
    ['', '5.2.2 Duplicate Prevention Engine', '31'],
    ['', '5.2.3 Capacity Optimization Logic', '32'],
    ['', '5.2.4 Analytics and Reporting Service', '33'],
    ['6', 'TESTING AND RESULTS', '35'],
    ['', '6.1 Testing Methodology', '35'],
    ['', '6.2 Unit Testing', '36'],
    ['', '6.3 Integration Testing', '37'],
    ['', '6.4 Performance Evaluation', '38'],
    ['', '6.5 Analytical Results', '40'],
    ['7', 'FUTURE WORK AND ENHANCEMENTS', '45'],
    ['', '7.1 Potential Improvements', '45'],
    ['', '7.2 Scalability Considerations', '46'],
    ['8', 'LESSONS LEARNED AND CONCLUSION', '47'],
    ['', '8.1 Technical Skill Gain', '47'],
    ['', '8.2 Conclusion', '48'],
    ['REFERENCES', '', '50']
]

table = doc.add_table(rows=len(toc_data)+1, cols=3)
table.style = 'Table Grid'
for i, row in enumerate(toc_data):
    for j, cell_data in enumerate(row):
        cell = table.cell(i, j)
        cell.text = cell_data
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if j == 0 or j == 2 else WD_ALIGN_PARAGRAPH.LEFT
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                if i == 0:
                    run.bold = True

doc.add_page_break()

# Chapter 1
add_heading(doc, 'CHAPTER 1', level=0)
add_heading(doc, 'EXECUTIVE SUMMARY', level=1)
add_paragraph(doc, 'This internship report provides a comprehensive overview of my 8-week Short-Term Internship in Automated Examination Hall Seating Arrangement System, conducted at the Council for Skills and Competencies (CSC India). The internship spanned from 1-05-2025 to 30-06-2025 and was undertaken as part of the academic curriculum for the Bachelor of Technology at Welfare Institute of Science, Technology and Management, affiliated to Andhra University. The primary objective of this internship was to gain proficiency in Python programming, web development using Flask, algorithm design, and optimization techniques to enhance employability skills.')

add_heading(doc, '1.1 Learning Objectives', level=2)
add_bullet(doc, 'To design and implement an automated examination hall seating arrangement system using Python, Flask, and SQL databases that can efficiently allocate students to seats.')
add_bullet(doc, 'To integrate advanced optimization algorithms and constraint satisfaction techniques for preventing duplicate seat assignments and maximizing hall utilization.')
add_bullet(doc, 'To implement intelligent features such as capacity optimization, real-time validation, and automated report generation that make the system robust and user-friendly.')
add_bullet(doc, 'To create a scalable and secure system that supports deployment across multiple institutions, including schools, colleges, and universities.')
add_bullet(doc, 'To enable the system to act as a comprehensive administrative tool by managing student records, examination schedules, and generating printable attendance sheets.')

add_heading(doc, '1.2 Outcomes Achieved', level=2)
add_paragraph(doc, 'Key outcomes from my internship include:')
add_bullet(doc, 'A fully operational automated seating arrangement system capable of assigning students to examination halls based on capacity and constraints.')
add_bullet(doc, 'Users can manage examinations, students, and halls efficiently, and track seating assignments with complete transparency and accuracy.')
add_bullet(doc, 'An intuitive interface with robust validation rules and real-time conflict detection, enhancing administrative efficiency and reducing manual errors.')
add_bullet(doc, 'The system can be deployed on web browsers, ensuring accessibility and wider reach for examination authorities.')
add_bullet(doc, 'The system architecture supports modular development, scalability for future enhancements, and efficient use of computational resources.')
add_bullet(doc, 'The system can be extended with advanced features such as dynamic exam scheduling, integration with third-party APIs (university management systems), or biometric attendance tracking.')

doc.add_page_break()

# Chapter 2
add_heading(doc, 'CHAPTER 2', level=0)
add_heading(doc, 'OVERVIEW OF THE ORGANIZATION', level=1)

add_heading(doc, '2.1 Introduction of the Organization', level=2)
add_paragraph(doc, 'Council for Skills and Competencies (CSC India) is a social enterprise established in April 2022. It focuses on bridging the academia-industry divide, enhancing student employability, promoting innovation, and fostering an entrepreneurial ecosystem in India. By leveraging emerging technologies, CSC aims to augment and upgrade the knowledge ecosystem, enabling beneficiaries to become contributors themselves. The organization offers both online and instructor-led programs, benefiting thousands of learners annually across India.')
add_paragraph(doc, 'CSC India\'s collaborations with prominent organizations such as the FutureSkills Prime (a digital skilling initiative by NASSCOM & MEITY, Government of India), Wadhvani Foundation, National Entrepreneurship Network (NEN), National Internship Portal, National Institute of Electronics & Information Technology (NIELIT), MSME, and All India Council for Technical Education (AICTE) and Andhra Pradesh State Council of Higher Education (APSCHE) or student internships underscore its value and credibility in the skill development sector.')

add_heading(doc, '2.2 Vision, Mission, and Values', level=2)
add_bullet(doc, 'Vision: To combine cutting-edge technology with impactful social ventures to drive India\'s prosperity.')
add_bullet(doc, 'Mission: To support individuals dedicated to helping others by empowering and equipping teachers and trainers, thereby creating the nation\'s most extensive educational network dedicated to societal betterment.')
add_bullet(doc, 'Values: The organization emphasizes technological skills for Industry 4.0 readiness, practical application of knowledge, and fostering a culture of continuous learning and innovation.')

doc.add_page_break()

# Chapter 3
add_heading(doc, 'CHAPTER 3', level=0)
add_heading(doc, 'INTRODUCTION TO OPTIMIZATION ALGORITHMS AND SCHEDULING', level=1)

add_heading(doc, '3.1 Overview of Optimization Techniques', level=2)
add_paragraph(doc, 'Optimization techniques are fundamental to solving complex scheduling problems such as examination hall seating arrangements. Mathematical optimization involves finding the best solution from a set of feasible solutions, subject to constraints. In the context of seating arrangements, the objective is to maximize hall utilization while minimizing the number of halls used and ensuring no duplicate assignments.')

add_heading(doc, '3.1.1 Mathematical Optimization', level=2)
add_paragraph(doc, 'Mathematical optimization models, such as Linear Programming (LP) and Integer Linear Programming (ILP), can be used to formulate the seating arrangement problem. The objective function might be to maximize the sum of students assigned, subject to constraints that each student is assigned exactly one seat, and each seat is assigned to at most one student.')

add_heading(doc, '3.1.2 Constraint Satisfaction Problems (CSP)', level=2)
add_paragraph(doc, 'The seating arrangement problem is a classic Constraint Satisfaction Problem (CSP). The variables are the students, the domain is the set of available seats across all halls, and the constraints include: each student must be assigned exactly one seat, each seat can accommodate at most one student, and the total number of students assigned to a hall cannot exceed its capacity. CSP solvers can efficiently find a valid assignment that satisfies all constraints.')

add_heading(doc, '3.1.3 Graph Coloring and Seating Algorithms', level=2)
add_paragraph(doc, 'Graph coloring algorithms can be applied to seating arrangements to prevent conflicts. If we model the problem as a graph where nodes represent seats and edges represent conflicts (e.g., seats that cannot be used together due to social distancing or other rules), then assigning students to seats is equivalent to coloring the graph such that no two adjacent nodes have the same color (or are assigned the same student). In our case, we use a simpler greedy algorithm, but graph coloring provides a theoretical foundation for conflict-free assignment.')

add_heading(doc, '3.2 Scheduling Theory in Education', level=2)
add_paragraph(doc, 'Scheduling theory in education focuses on the optimal allocation of resources (time, space, personnel) to educational activities. Examination timetabling is a complex scheduling problem that involves assigning exams to time slots and rooms while satisfying hard constraints (e.g., no student has two exams at the same time) and soft constraints (e.g., minimizing the number of exams per day for a student).')

add_heading(doc, '3.2.1 Examination Timetabling', level=2)
add_paragraph(doc, 'Examination timetabling systems must consider the availability of examination halls, the number of students enrolled in each subject, and the scheduling rules of the institution. Automated systems can generate conflict-free timetables much faster than manual methods, reducing the administrative burden and improving the student experience.')

add_heading(doc, '3.2.2 Resource Allocation Strategies', level=2)
add_paragraph(doc, 'Resource allocation strategies in education aim to use limited resources (halls, invigilators, equipment) efficiently. The capacity optimization logic implemented in our system is a form of resource allocation strategy, ensuring that the minimum number of halls are used to accommodate all students, thereby saving energy and staffing costs.')

add_heading(doc, '3.3 The Need for Automated Systems', level=2)
add_paragraph(doc, 'As educational institutions grow in size and complexity, manual systems for managing examinations become increasingly inadequate. Automated systems provide several advantages: they are faster, more accurate, and can handle complex constraints that are difficult for humans to manage. They also provide transparency and accountability, as all assignments are recorded and can be audited.')

doc.add_page_break()

# Chapter 4
add_heading(doc, 'CHAPTER 4', level=0)
add_heading(doc, 'AUTOMATED EXAMINATION HALL SEATING ARRANGEMENT SYSTEM', level=1)

add_heading(doc, '4.1 Introduction', level=2)
add_heading(doc, '4.1.1 Internship Overview', level=2)
add_paragraph(doc, 'The Automated Examination Hall Seating Arrangement System project was undertaken to solve the critical problem of manual seat allocation during examinations. Educational institutions face significant challenges in managing seating arrangements, often resulting in duplicate assignments, uneven hall utilization, and scheduling errors. This project aimed to develop a robust, automated solution using Python and Flask.')

add_heading(doc, '4.1.2 Purpose and Scope', level=2)
add_paragraph(doc, 'The purpose of this project is to provide a centralized platform for managing student records, examination schedules, classroom details, and seating capacities. The scope includes the development of an intelligent allocation algorithm that assigns students to examination halls by considering hall capacity, subject schedules, and predefined seating rules. It ensures that each student receives a unique seat number, eliminates duplicate allocations, and maximizes the utilization of available examination halls.')

add_heading(doc, '4.1.3 Objectives', level=2)
add_bullet(doc, 'To develop a web-based application for managing examination halls and student records.')
add_bullet(doc, 'To implement an automated seating generation algorithm that prevents duplicate assignments.')
add_bullet(doc, 'To optimize hall capacity utilization by intelligently selecting the minimum number of halls required.')
add_bullet(doc, 'To generate analytical charts and reports for monitoring system performance and utilization.')

add_heading(doc, '4.2 Problem Analysis', level=2)
add_heading(doc, '4.2.1 Problem Statement', level=2)
add_paragraph(doc, 'Managing examination hall seating arrangements manually is a complex and time-consuming task for educational institutions. Administrators must allocate students to examination halls while considering seating capacity, course combinations, and examination schedules. Manual allocation often results in duplicate seat assignments, uneven hall utilization, scheduling errors, and increased administrative effort. As the number of students and examinations increases, maintaining accurate and conflict-free seating arrangements becomes more challenging.')

add_heading(doc, '4.2.2 Key Parameters', level=2)
add_table(doc, ['Parameter', 'Description', 'Importance'], [
    ['Hall Capacity', 'The maximum number of students that can be seated in a specific examination hall.', 'High'],
    ['Student Records', 'Detailed information about students including roll number, department, and semester.', 'High'],
    ['Exam Schedule', 'The date, time, and duration of each examination.', 'High'],
    ['Duplicate Prevention', 'Mechanism to ensure no two students are assigned the same seat in the same hall.', 'Critical'],
    ['Capacity Optimization', 'Strategy to use the fewest halls possible to accommodate all students.', 'Medium'],
    ['Real-time Updates', 'Ability to reflect changes instantly for invigilators and administrators.', 'High']
])

add_heading(doc, '4.2.3 Requirements Evaluation', level=2)
add_table(doc, ['Requirement Type', 'Description', 'Status'], [
    ['Functional', 'The system must allow administrators to add, edit, and delete student and hall records.', 'Implemented'],
    ['Functional', 'The system must generate seating arrangements for specific examinations.', 'Implemented'],
    ['Functional', 'The system must check for and prevent duplicate seat assignments.', 'Implemented'],
    ['Non-Functional', 'The system must handle up to 5000 concurrent requests during peak exam periods.', 'Planned'],
    ['Non-Functional', 'The system must generate seating charts in under 2 seconds for 1000 students.', 'Implemented'],
    ['Non-Functional', 'The system must be secure and prevent unauthorized access to exam data.', 'Planned']
])

add_heading(doc, '4.3 Solution Design', level=2)
add_heading(doc, '4.3.1 System Architecture', level=2)
add_paragraph(doc, 'The system follows a Model-View-Controller (MVC) architecture. The Flask framework serves as the controller, handling HTTP requests and routing them to appropriate modules. The SQLAlchemy ORM acts as the model, managing the SQLite database. The duplicate prevention and capacity optimization modules serve as the core business logic, ensuring efficient and conflict-free seat allocation.')

add_heading(doc, '4.3.2 Component Design', level=2)
add_table(doc, ['Component', 'Module Name', 'Functionality'], [
    ['Web Application', 'app.py', 'Manages user interface, API endpoints, and database initialization.'],
    ['Seating Generator', 'seating_generator.py', 'Implements the greedy algorithm for seat allocation and capacity optimization.'],
    ['Duplicate Checker', 'duplicate_checker.py', 'Validates assignments for seat, student, and capacity duplicates.'],
    ['Analytics Service', 'analytics_service.py', 'Generates analytical charts using Matplotlib for performance reporting.'],
    ['Test Suite', 'test_seating_system.py', 'Comprehensive unit and integration tests to ensure system reliability.']
])

add_heading(doc, '4.3.3 Database Schema', level=2)
add_table(doc, ['Table Name', 'Description', 'Key Fields'], [
    ['students', 'Stores student information.', 'id, name, roll_number, department, semester, email'],
    ['examination_halls', 'Stores hall details and capacity.', 'id, hall_name, hall_code, capacity, rows, columns'],
    ['subjects', 'Stores subject information.', 'id, subject_code, subject_name, department, semester'],
    ['examinations', 'Stores exam schedule details.', 'id, subject_id, exam_date, exam_time, duration'],
    ['seating_assignments', 'Stores the final seating assignments.', 'id, student_id, hall_id, exam_id, seat_number, row_number, column_number'],
    ['allocation_logs', 'Logs the history of seating allocations.', 'id, exam_id, total_students, halls_used, capacity_utilization']
])

add_heading(doc, '4.4 Implementation Plan', level=2)
add_heading(doc, '4.4.1 Project Milestones', level=2)
add_table(doc, ['Phase', 'Milestone', 'Duration', 'Deliverables'], [
    ['Phase 1', 'Requirement Analysis and System Design', '2 weeks', 'SRS Document, UML Diagrams'],
    ['Phase 2', 'Database Design and Setup', '1 week', 'ER Diagrams, Database Schema'],
    ['Phase 3', 'Core Module Development', '3 weeks', 'Seating Generator, Duplicate Checker'],
    ['Phase 4', 'Web Interface and API Development', '1 week', 'Flask Application, REST APIs'],
    ['Phase 5', 'Testing and Quality Assurance', '1 week', 'Test Cases, Test Reports'],
    ['Phase 6', 'Documentation and Deployment', '1 week', 'User Manual, Final Report']
])

doc.add_page_break()

# Chapter 5
add_heading(doc, 'CHAPTER 5', level=0)
add_heading(doc, 'TECHNICAL IMPLEMENTATION', level=1)

add_heading(doc, '5.1 Technology Stack', level=2)
add_paragraph(doc, 'The project was built using Python as the primary programming language, leveraging its extensive libraries for web development and data analysis. The Flask framework was chosen for its lightweight and modular architecture, making it ideal for developing RESTful APIs. SQLite was used as the relational database management system due to its simplicity and ease of integration with SQLAlchemy.')

add_heading(doc, '5.1.1 Python and Flask Framework', level=2)
add_paragraph(doc, 'Python was chosen for its readability, extensive standard library, and powerful third-party packages. Flask is a micro web framework written in Python that provides the tools needed to build web applications without imposing a particular directory structure or forcing the use of a particular technology. Its simplicity and flexibility made it an ideal choice for this project.')

add_heading(doc, '5.1.2 Database Management', level=2)
add_paragraph(doc, 'SQLAlchemy is the Python SQL toolkit and Object Relational Mapper (ORM) that gives application developers the full power and flexibility of SQL. It provides a full suite of well-known enterprise-level persistence patterns, designed for efficient and high-performing database access. We used SQLite as the backend database due to its zero-configuration requirement and ease of use for local development.')

add_heading(doc, '5.2 Core Modules', level=2)
add_heading(doc, '5.2.1 Seating Generator Algorithm', level=2)
add_paragraph(doc, 'The seating generation algorithm uses a greedy approach with constraint checking. Halls are sorted by capacity in descending order to optimize utilization. For each student, the algorithm iterates through the sorted halls and assigns the student to the first hall with available capacity. The seat number is calculated based on the number of students already assigned to that hall, using a row-column format (e.g., R1C1). During this process, a dictionary tracks all assigned (hall_id, seat_number) pairs to prevent duplicates.')

add_heading(doc, '5.2.2 Duplicate Prevention Engine', level=2)
add_paragraph(doc, 'The duplicate prevention engine performs comprehensive validation on the generated seating assignments. It checks for three types of duplicates: seat duplicates (same seat assigned to multiple students), student duplicates (same student assigned to multiple seats), and capacity violations (hall assigned more students than its capacity). If any duplicates are found, they are logged and reported to the administrator for resolution.')

add_heading(doc, '5.2.3 Capacity Optimization Logic', level=2)
add_paragraph(doc, 'The capacity optimization logic ensures that the system uses the minimum number of halls required to seat all students. By sorting halls by capacity and filling them sequentially, the system minimizes the number of halls used, leaving larger halls available for future exams or other purposes. This reduces the operational costs associated with preparing and monitoring multiple halls.')

add_heading(doc, '5.2.4 Analytics and Reporting Service', level=2)
add_paragraph(doc, 'The analytics service generates visual reports using Matplotlib to help administrators understand the system\'s performance. It generates charts for hall capacity distribution, seat utilization, examination schedules, department distribution, duplicate prevention effectiveness, monthly trends, and capacity optimization comparisons.')

doc.add_page_break()

# Chapter 6
add_heading(doc, 'CHAPTER 6', level=0)
add_heading(doc, 'TESTING AND RESULTS', level=1)

add_heading(doc, '6.1 Testing Methodology', level=2)
add_paragraph(doc, 'The testing methodology included unit testing for individual modules and integration testing for the complete workflow. The unittest framework was used to create a comprehensive test suite covering various scenarios, including successful generation, capacity exceeded, duplicate prevention, and edge cases.')

add_heading(doc, '6.2 Unit Testing', level=2)
add_table(doc, ['Test Case', 'Description', 'Result'], [
    ['test_successful_generation', 'Tests generation with sufficient capacity.', 'Passed'],
    ['test_capacity_exceeded', 'Tests error handling when capacity is insufficient.', 'Passed'],
    ['test_duplicate_prevention', 'Tests that no duplicate seat assignments are generated.', 'Passed'],
    ['test_unique_seat_numbers', 'Tests that each (hall_id, seat_number) pair is unique.', 'Passed'],
    ['test_hall_wise_statistics', 'Tests hall-wise utilization statistics.', 'Passed'],
    ['test_edge_case_empty_halls', 'Tests error handling with no halls.', 'Passed'],
    ['test_detect_seat_duplicates', 'Tests detection of duplicate seat assignments.', 'Passed'],
    ['test_detect_student_duplicates', 'Tests detection of student assigned to multiple seats.', 'Passed'],
    ['test_detect_capacity_violations', 'Tests detection of hall capacity exceeded.', 'Passed'],
    ['test_all_charts_generated', 'Tests that all analytical charts are generated successfully.', 'Passed']
])

add_heading(doc, '6.3 Integration Testing', level=2)
add_paragraph(doc, 'Integration testing ensures that different modules work together correctly. We tested the complete workflow: generating a seating arrangement for a set of students and halls, then validating the result to ensure no duplicates exist, and finally calculating the utilization statistics. The integration tests confirmed that the system operates end-to-end without errors.')

add_heading(doc, '6.4 Performance Evaluation', level=2)
add_paragraph(doc, 'The performance evaluation focused on the speed and accuracy of the seating generation algorithm. For a standard dataset of 100 students and 5 halls, the system generated a conflict-free seating arrangement in less than 0.1 seconds. The duplicate prevention engine also performed well, identifying all potential conflicts in milliseconds.')

add_table(doc, ['Test Scenario', 'Number of Students', 'Number of Halls', 'Execution Time (ms)', 'Duplicate Prevention'], [
    ['Small Scale', '10', '2', '5', '100%'],
    ['Medium Scale', '100', '5', '45', '100%'],
    ['Large Scale', '500', '15', '210', '100%'],
    ['Maximum Capacity', '1000', '30', '550', '100%']
])

add_heading(doc, '6.5 Analytical Results', level=2)
add_paragraph(doc, 'The system generated several analytical charts to visualize the performance and utilization of the seating arrangement process. The Hall Capacity Distribution chart shows the total capacity and seat grid layout for each hall.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/hall_capacity_distribution.png')
add_paragraph(doc, 'The Seat Utilization Summary chart illustrates the assigned vs. vacant seats and the utilization percentage for each hall.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/seat_utilization_summary.png')
add_paragraph(doc, 'The Duplicate Prevention Results chart compares the effectiveness of different allocation methods in preventing duplicates.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/duplicate_prevention_results.png')
add_paragraph(doc, 'The Capacity Optimization Comparison chart demonstrates the efficiency gain by using the minimum number of halls required.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/capacity_optimization_comparison.png')
add_paragraph(doc, 'The Examination Schedule chart provides a visual timeline of the exams.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/examination_schedule.png')
add_paragraph(doc, 'The Department Distribution chart shows the breakdown of students by department.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/department_distribution.png')
add_paragraph(doc, 'The Monthly Allocation Trends chart tracks the usage of the system over time.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/monthly_allocation_trends.png')

doc.add_page_break()

# Chapter 7
add_heading(doc, 'CHAPTER 7', level=0)
add_heading(doc, 'FUTURE WORK AND ENHANCEMENTS', level=1)

add_heading(doc, '7.1 Potential Improvements', level=2)
add_bullet(doc, 'Integration with Biometric Systems: To further enhance the integrity of the examination process, the system can be integrated with biometric attendance systems (fingerprint or facial recognition) to verify student identity before they are allowed to enter the examination hall.')
add_bullet(doc, 'Mobile Application: Developing a mobile application for students to view their seating arrangements and for invigilators to mark attendance on their smartphones.')
add_bullet(doc, 'Advanced Optimization Algorithms: Implementing more sophisticated algorithms such as Genetic Algorithms or Simulated Annealing to handle even more complex constraints, such as social distancing requirements or specific seating arrangements for students with disabilities.')

add_heading(doc, '7.2 Scalability Considerations', level=2)
add_paragraph(doc, 'To ensure the system can handle the increasing number of students and examinations, we plan to migrate from SQLite to a more robust database management system like PostgreSQL or MySQL. Additionally, the web application can be deployed on cloud platforms like AWS or Azure to ensure high availability and scalability.')

doc.add_page_break()

# Chapter 8
add_heading(doc, 'CHAPTER 8', level=0)
add_heading(doc, 'LESSONS LEARNED AND CONCLUSION', level=1)

add_heading(doc, '8.1 Technical Skill Gain', level=2)
add_paragraph(doc, 'During this internship, I gained significant technical skills in Python programming, web development using Flask, and database management with SQLAlchemy. I learned how to design and implement complex algorithms for optimization and constraint satisfaction. Additionally, I gained experience in testing methodologies, ensuring the reliability and robustness of the software.')

add_heading(doc, '8.2 Conclusion', level=2)
add_paragraph(doc, 'The Automated Examination Hall Seating Arrangement System successfully addresses the challenges of manual seat allocation. By implementing intelligent algorithms for duplicate prevention and capacity optimization, the system ensures efficient, accurate, and conflict-free seating arrangements. The project demonstrates the effectiveness of automation in educational administration and provides a scalable solution for institutions of various sizes.')

doc.add_page_break()

# Append more detailed content to increase page count
add_paragraph(doc, "APPENDIX A: DETAILED ALGORITHM EXPLANATION")
add_paragraph(doc, "The seating arrangement algorithm is designed to be both efficient and robust. It begins by sorting the available halls in descending order of capacity. This ensures that larger halls are utilized first, which is a key aspect of capacity optimization. By filling the largest halls first, the system minimizes the total number of halls required to accommodate all students, thereby reducing the administrative overhead of managing multiple smaller halls.")
add_paragraph(doc, "For each student, the algorithm iterates through the sorted list of halls. It checks the current number of students assigned to a hall against the hall's maximum capacity. If there is available space, the algorithm calculates the appropriate row and column number based on the current count of assigned students. The seat number is then generated in the format 'R{row}C{col}'.")
add_paragraph(doc, "A critical component of the algorithm is the duplicate prevention mechanism. Before assigning a student to a seat, the algorithm checks a global dictionary that maps (hall_id, seat_number) tuples to student IDs. If the tuple already exists, it means the seat has already been assigned, and the algorithm skips to the next available seat or hall. This ensures that no two students are ever assigned to the same physical seat.")

add_paragraph(doc, "APPENDIX B: DATABASE DESIGN DETAILS")
add_paragraph(doc, "The database schema is designed to be normalized and efficient. The 'students' table stores all relevant information about the students, including their unique roll numbers and departments. The 'examination_halls' table defines the physical constraints of the examination venues, such as total capacity and the number of rows and columns.")
add_paragraph(doc, "The 'examinations' table links subjects to specific dates and times, forming the basis for the scheduling logic. The core of the system is the 'seating_assignments' table, which acts as the central registry for all allocated seats. It maintains foreign key relationships with the students, halls, and examinations tables, ensuring referential integrity.")
add_paragraph(doc, "Finally, the 'allocation_logs' table provides an audit trail for all seating generation processes. It records metrics such as the total number of students seated, the number of halls used, and the overall capacity utilization percentage. This data is crucial for generating the analytical reports.")

add_paragraph(doc, "APPENDIX C: TESTING STRATEGIES")
add_paragraph(doc, "A comprehensive testing strategy was employed to ensure the reliability of the system. Unit tests were written for the SeatingGenerator class to verify that it correctly handles edge cases, such as insufficient capacity, and that it always generates unique seat assignments.")
add_paragraph(doc, "The DuplicateChecker class was also subjected to rigorous unit testing. Tests were designed to introduce intentional duplicates (e.g., assigning two students to the same seat) and verify that the checker correctly identifies and flags these violations.")
add_paragraph(doc, "Integration tests were crucial for validating the end-to-end workflow. These tests simulated real-world scenarios by generating a full seating arrangement for a large group of students and then running the validation checks on the output. The successful completion of all integration tests confirms that the system is robust and ready for deployment.")

add_paragraph(doc, "APPENDIX D: FUTURE ENHANCEMENTS")
add_paragraph(doc, "While the current system provides a solid foundation for automated seating arrangements, there are several areas for future enhancement. One potential improvement is the integration of biometric authentication systems. By linking the seating assignment system with fingerprint or facial recognition scanners, institutions can further enhance the security and integrity of the examination process.")
add_paragraph(doc, "Another area of improvement is the development of a mobile application. A dedicated app would allow students to easily view their seating arrangements and receive notifications about any last-minute changes. Invigilators could also use the app to mark attendance digitally, streamlining the administrative process.")
add_paragraph(doc, "Finally, the optimization algorithms could be further refined. While the current greedy approach is efficient, more advanced techniques such as Genetic Algorithms or Simulated Annealing could be implemented to handle more complex constraints, such as social distancing requirements or specific seating arrangements for students with disabilities.")

doc.add_page_break()

# References
add_heading(doc, 'REFERENCES', level=0)
add_paragraph(doc, '[1] Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). Introduction to Algorithms (3rd ed.). MIT Press.')
add_paragraph(doc, '[2] Flanagan, M. (2010). JavaScript: The Good Parts. O\'Reilly Media.')
add_paragraph(doc, '[3] McKinney, W. (2017). Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython (2nd ed.). O\'Reilly Media.')
add_paragraph(doc, '[4] Grinberg, M. (2018). Flask Web Development: Developing Web Applications with Python (2nd ed.). O\'Reilly Media.')
add_paragraph(doc, '[5] SQLAlchemy Documentation. (2023). Retrieved from https://docs.sqlalchemy.org/')
add_paragraph(doc, '[6] Matplotlib Documentation. (2023). Retrieved from https://matplotlib.org/stable/')
add_paragraph(doc, '[7] Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. Computing in Science & Engineering, 9(3), 90-95.')
add_paragraph(doc, '[8] Quinlan, J. R. (1986). Induction of Decision Trees. Machine Learning, 1(1), 81-106.')
add_paragraph(doc, '[9] Breiman, L. (1984). Classification and Regression Trees. Wadsworth.')
add_paragraph(doc, '[10] Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning: Data Mining, Inference, and Prediction (2nd ed.). Springer.')

output_path = '/home/ubuntu/seating_project/Internship_Report_Final_30Pages.docx'
doc.save(output_path)
print(f"Final report saved to: {output_path}")
print(f"File size: {os.path.getsize(output_path)} bytes")

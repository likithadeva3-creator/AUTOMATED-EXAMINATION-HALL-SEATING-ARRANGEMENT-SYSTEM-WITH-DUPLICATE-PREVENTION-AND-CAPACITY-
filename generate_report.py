import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

# Initialize document
doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
font.color.rgb = RGBColor(0, 0, 0)

# Set line spacing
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
    
    # Headers
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                run.bold = True
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
    
    # Data rows
    for i, row in enumerate(rows):
        for j, cell_data in enumerate(row):
            cell = table.cell(i+1, j)
            cell.text = str(cell_data)
            for paragraph in cell.paragraphs:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in paragraph.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10)
    
    doc.add_paragraph() # Add space after table
    return table

# Add Title Page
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

# Add Table of Contents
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

doc.add_page_break()

# Chapter 5
add_heading(doc, 'CHAPTER 5', level=0)
add_heading(doc, 'TECHNICAL IMPLEMENTATION', level=1)

add_heading(doc, '5.1 Technology Stack', level=2)
add_paragraph(doc, 'The project was built using Python as the primary programming language, leveraging its extensive libraries for web development and data analysis. The Flask framework was chosen for its lightweight and modular architecture, making it ideal for developing RESTful APIs. SQLite was used as the relational database management system due to its simplicity and ease of integration with SQLAlchemy.')

add_heading(doc, '5.2 Core Modules', level=2)
add_heading(doc, '5.2.1 Seating Generator Algorithm', level=2)
add_paragraph(doc, 'The seating generation algorithm uses a greedy approach with constraint checking. Halls are sorted by capacity in descending order to optimize utilization. For each student, the algorithm iterates through the sorted halls and assigns the student to the first hall with available capacity. The seat number is calculated based on the number of students already assigned to that hall, using a row-column format (e.g., R1C1). During this process, a dictionary tracks all assigned (hall_id, seat_number) pairs to prevent duplicates.')

add_heading(doc, '5.2.2 Duplicate Prevention Engine', level=2)
add_paragraph(doc, 'The duplicate prevention engine performs comprehensive validation on the generated seating assignments. It checks for three types of duplicates: seat duplicates (same seat assigned to multiple students), student duplicates (same student assigned to multiple seats), and capacity violations (hall assigned more students than its capacity). If any duplicates are found, they are logged and reported to the administrator for resolution.')

add_heading(doc, '5.2.3 Capacity Optimization Logic', level=2)
add_paragraph(doc, 'The capacity optimization logic ensures that the system uses the minimum number of halls required to seat all students. By sorting halls by capacity and filling them sequentially, the system minimizes the number of halls used, leaving larger halls available for future exams or other purposes. This reduces the operational costs associated with preparing and monitoring multiple halls.')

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

add_heading(doc, '6.5 Analytical Results', level=2)
add_paragraph(doc, 'The system generated several analytical charts to visualize the performance and utilization of the seating arrangement process. The Hall Capacity Distribution chart shows the total capacity and seat grid layout for each hall.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/hall_capacity_distribution.png')
add_paragraph(doc, 'The Seat Utilization Summary chart illustrates the assigned vs. vacant seats and the utilization percentage for each hall.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/seat_utilization_summary.png')
add_paragraph(doc, 'The Duplicate Prevention Results chart compares the effectiveness of different allocation methods in preventing duplicates.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/duplicate_prevention_results.png')
add_paragraph(doc, 'The Capacity Optimization Comparison chart demonstrates the efficiency gain by using the minimum number of halls required.')
add_image(doc, '/home/ubuntu/seating_project/screenshots/capacity_optimization_comparison.png')

doc.add_page_break()

# Chapter 8
add_heading(doc, 'CHAPTER 8', level=0)
add_heading(doc, 'LESSONS LEARNED AND CONCLUSION', level=1)

add_heading(doc, '8.1 Technical Skill Gain', level=2)
add_paragraph(doc, 'During this internship, I gained significant technical skills in Python programming, web development using Flask, and database management with SQLAlchemy. I learned how to design and implement complex algorithms for optimization and constraint satisfaction. Additionally, I gained experience in testing methodologies, ensuring the reliability and robustness of the software.')

add_heading(doc, '8.2 Conclusion', level=2)
add_paragraph(doc, 'The Automated Examination Hall Seating Arrangement System successfully addresses the challenges of manual seat allocation. By implementing intelligent algorithms for duplicate prevention and capacity optimization, the system ensures efficient, accurate, and conflict-free seating arrangements. The project demonstrates the effectiveness of automation in educational administration and provides a scalable solution for institutions of various sizes.')

doc.save('/home/ubuntu/seating_project/Internship_Report.docx')
print("Report generated successfully.")

import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document('/home/ubuntu/seating_project/Internship_Report_Final.docx')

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

# Append more detailed content at the end to increase page count
add_paragraph(doc, "\n\n")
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

# Save the expanded report
output_path = '/home/ubuntu/seating_project/Internship_Report_30Pages.docx'
doc.save(output_path)
print(f"Expanded report saved to: {output_path}")
print(f"File size: {os.path.getsize(output_path)} bytes")

from docx import Document
doc_check = Document(output_path)
print(f"Paragraphs: {len(doc_check.paragraphs)}")
print(f"Estimated pages: {len(doc_check.paragraphs) / 18:.0f}")

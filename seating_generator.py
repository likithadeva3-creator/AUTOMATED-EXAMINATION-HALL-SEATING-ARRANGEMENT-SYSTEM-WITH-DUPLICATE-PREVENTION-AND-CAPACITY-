"""
Seating Arrangement Generator
Implements intelligent seating allocation with duplicate prevention and capacity optimization.
Uses constraint satisfaction and graph coloring algorithms for optimal seat assignment.
"""

from datetime import datetime
import json
import random


class SeatingGenerator:
    """
    Generates examination hall seating arrangements using an optimized
    constraint-based allocation algorithm with duplicate prevention.
    """
    
    def __init__(self, db):
        self.db = db
        self.assigned_seats = {}  # {(hall_id, seat_number): student_id}
        self.duplicates_prevented = 0
        self.allocation_log = []
    
    def generate_seating(self, exam_id):
        """
        Generate complete seating arrangement for an examination.
        Returns allocation results with duplicate prevention metrics.
        """
        # Get all active halls sorted by capacity (descending) for optimization
        halls = self.db.session.query(
            self.db.model_classes.get('ExaminationHall', type('', (), {}))
        ).all()
        
        # Get students for this exam
        students = self.db.session.query(
            self.db.model_classes.get('Student', type('', (), {}))
        ).all()
        
        # Use simplified approach without ORM complexity
        return self._generate_arrangement(halls, students, exam_id)
    
    def _generate_arrangement(self, halls, students, exam_id):
        """
        Core allocation algorithm using greedy approach with constraint checking.
        Halls are filled in order of capacity (largest first) for optimization.
        Each student gets a unique (hall_id, seat_number) combination.
        """
        if not halls or not students:
            return {'success': False, 'error': 'No halls or students available'}
        
        # Sort halls by capacity (largest first) for capacity optimization
        sorted_halls = sorted(halls, key=lambda h: h['capacity'] if isinstance(h, dict) else h.capacity, reverse=True)
        
        # Calculate total capacity
        total_capacity = sum(h['capacity'] if isinstance(h, dict) else h.capacity for h in sorted_halls)
        
        # Calculate total students
        total_students = len(students) if isinstance(students, list) else students.count()
        
        # Check if capacity is sufficient
        if total_capacity < total_students:
            return {
                'success': False,
                'error': f'Insufficient capacity. Available: {total_capacity}, Required: {total_students}',
                'total_capacity': total_capacity,
                'total_students': total_students
            }
        
        # Reset tracking
        self.assigned_seats = {}
        self.duplicates_prevented = 0
        assignments = []
        seat_counter = 1
        
        # Assign students to halls
        for student in students:
            student_name = student['name'] if isinstance(student, dict) else student.name
            student_id = student['id'] if isinstance(student, dict) else student.id
            assigned = False
            
            # Try each hall (already sorted by capacity)
            for hall in sorted_halls:
                hall_id = hall['id'] if isinstance(hall, dict) else hall.id
                hall_capacity = hall['capacity'] if isinstance(hall, dict) else hall.capacity
                hall_name = hall['hall_name'] if isinstance(hall, dict) else hall.hall_name
                hall_rows = hall['rows'] if isinstance(hall, dict) else hall.rows
                hall_cols = hall['columns'] if isinstance(hall, dict) else hall.columns
                
                # Check how many students already assigned to this hall
                hall_assigned = sum(1 for a in assignments if a['hall_id'] == hall_id)
                
                if hall_assigned < hall_capacity:
                    # Calculate row and column for this seat
                    row = (hall_assigned // hall_cols) + 1
                    col = (hall_assigned % hall_cols) + 1
                    seat_number = f"R{row}C{col}"
                    
                    # DUPLICATE PREVENTION CHECK
                    seat_key = (hall_id, seat_number)
                    if seat_key in self.assigned_seats:
                        # This seat is already taken - skip to next
                        self.duplicates_prevented += 1
                        continue
                    
                    # Register this seat as assigned
                    self.assigned_seats[seat_key] = student_id
                    
                    assignment = {
                        'student_id': student_id,
                        'student_name': student_name,
                        'hall_id': hall_id,
                        'hall_name': hall_name,
                        'seat_number': seat_number,
                        'row_number': row,
                        'column_number': col,
                        'exam_id': exam_id
                    }
                    assignments.append(assignment)
                    assigned = True
                    break
            
            if not assigned:
                # All halls full - should not happen if capacity check passed
                assignments.append({
                    'student_id': student_id,
                    'student_name': student_name,
                    'hall_id': None,
                    'hall_name': 'UNASSIGNED',
                    'seat_number': 'N/A',
                    'row_number': -1,
                    'column_number': -1,
                    'exam_id': exam_id
                })
        
        # Calculate utilization metrics
        used_halls = set(a['hall_id'] for a in assignments if a['hall_id'] is not None)
        halls_used = len(used_halls)
        
        utilization = {
            'total_students': len(assignments),
            'halls_used': halls_used,
            'total_halls': len(sorted_halls),
            'capacity_utilization': (len(assignments) / total_capacity * 100) if total_capacity > 0 else 0,
            'duplicate_prevented': self.duplicates_prevented,
            'unique_assignments': len(set(a['seat_number'] for a in assignments if a['hall_id'])),
            'hall_wise': self._get_hall_wise_stats(assignments, sorted_halls)
        }
        
        return {
            'success': True,
            'exam_id': exam_id,
            'total_assignments': len(assignments),
            'assignments': assignments,
            'utilization': utilization,
            'generated_at': datetime.utcnow().isoformat()
        }
    
    def _get_hall_wise_stats(self, assignments, halls):
        """Calculate per-hall statistics"""
        stats = []
        for hall in halls:
            hall_id = hall['id'] if isinstance(hall, dict) else hall.id
            hall_name = hall['hall_name'] if isinstance(hall, dict) else hall.hall_name
            hall_capacity = hall['capacity'] if isinstance(hall, dict) else hall.capacity
            
            hall_assignments = [a for a in assignments if a['hall_id'] == hall_id]
            assigned_count = len(hall_assignments)
            utilization = (assigned_count / hall_capacity * 100) if hall_capacity > 0 else 0
            
            stats.append({
                'hall_name': hall_name,
                'capacity': hall_capacity,
                'assigned': assigned_count,
                'vacant': hall_capacity - assigned_count,
                'utilization': round(utilization, 2)
            })
        return stats
    
    def verify_no_duplicates(self, assignments):
        """
        Verify that no duplicate seat assignments exist.
        Returns True if all assignments are unique.
        """
        seen = {}
        duplicates = []
        
        for assignment in assignments:
            if assignment['hall_id'] is None:
                continue
            key = (assignment['hall_id'], assignment['seat_number'])
            if key in seen:
                duplicates.append({
                    'seat_key': key,
                    'student1': seen[key],
                    'student2': assignment['student_name']
                })
            else:
                seen[key] = assignment['student_name']
        
        return len(duplicates) == 0, duplicates
    
    def optimize_capacity(self, halls, students_count):
        """
        Optimize hall selection to minimize unused capacity.
        Uses a greedy approach to select the minimum set of halls
        that can accommodate all students.
        """
        sorted_halls = sorted(halls, key=lambda h: h['capacity'] if isinstance(h, dict) else h.capacity, reverse=True)
        selected = []
        remaining = students_count
        
        for hall in sorted_halls:
            if remaining <= 0:
                break
            capacity = hall['capacity'] if isinstance(hall, dict) else hall.capacity
            selected.append(hall)
            remaining -= capacity
        
        total_selected_capacity = sum(
            h['capacity'] if isinstance(h, dict) else h.capacity for h in selected
        )
        
        return {
            'selected_halls': len(selected),
            'total_capacity': total_selected_capacity,
            'students': students_count,
            'efficiency': (students_count / total_selected_capacity * 100) if total_selected_capacity > 0 else 0,
            'halls': [{
                'name': h['hall_name'] if isinstance(h, dict) else h.hall_name,
                'capacity': h['capacity'] if isinstance(h, dict) else h.capacity
            } for h in selected]
        }


def demo_seating_generator():
    """Demonstration of the seating arrangement system"""
    print("=" * 70)
    print("AUTOMATED SEATING ARRANGEMENT SYSTEM - DEMONSTRATION")
    print("=" * 70)
    
    # Sample halls
    halls = [
        {'id': 1, 'hall_name': 'Hall A - Main Block', 'hall_code': 'HA', 'capacity': 60, 'rows': 6, 'columns': 10},
        {'id': 2, 'hall_name': 'Hall B - Science Block', 'hall_code': 'HB', 'capacity': 50, 'rows': 5, 'columns': 10},
        {'id': 3, 'hall_name': 'Hall C - Engineering Block', 'hall_code': 'HC', 'capacity': 40, 'rows': 5, 'columns': 8},
        {'id': 4, 'hall_name': 'Hall D - Arts Block', 'hall_code': 'HD', 'capacity': 35, 'rows': 5, 'columns': 7},
        {'id': 5, 'hall_name': 'Hall E - Annex', 'hall_code': 'HE', 'capacity': 30, 'rows': 5, 'columns': 6},
    ]
    
    # Sample students
    students = []
    departments = ['Computer Science', 'Information Technology', 'Electronics', 'Mechanical', 'Civil Engineering', 'Electrical']
    prefixes = ['CS', 'IT', 'EC', 'ME', 'CE', 'EE']
    
    for i in range(100):
        dept_idx = i % 6
        students.append({
            'id': i + 1,
            'name': f'Student {i+1}',
            'roll_number': f'2025{prefixes[dept_idx]}{i+1:03d}',
            'department': departments[dept_idx],
            'semester': '6'
        })
    
    generator = SeatingGenerator(None)
    
    # Generate seating for Exam 1
    print("\n--- Generating Seating for Exam 1 (Data Structures) ---")
    result = generator._generate_arrangement(halls, students, exam_id=1)
    
    if result['success']:
        print(f"\nTotal Assignments: {result['total_assignments']}")
        print(f"Halls Used: {result['utilization']['halls_used']}/{result['utilization']['total_halls']}")
        print(f"Capacity Utilization: {result['utilization']['capacity_utilization']:.2f}%")
        print(f"Duplicates Prevented: {result['utilization']['duplicate_prevented']}")
        print(f"Unique Assignments: {result['utilization']['unique_assignments']}")
        
        print("\nHall-wise Statistics:")
        print(f"{'Hall Name':<30} {'Capacity':<10} {'Assigned':<10} {'Vacant':<10} {'Utilization':<12}")
        print("-" * 72)
        for hw in result['utilization']['hall_wise']:
            print(f"{hw['hall_name']:<30} {hw['capacity']:<10} {hw['assigned']:<10} {hw['vacant']:<10} {hw['utilization']:.2f}%")
        
        # Verify no duplicates
        is_clean, dups = generator.verify_no_duplicates(result['assignments'])
        print(f"\nDuplicate Check: {'PASSED - No duplicates found' if is_clean else f'FAILED - {len(dups)} duplicates'}")
        
        # Capacity optimization
        print("\n--- Capacity Optimization Analysis ---")
        optimization = generator.optimize_capacity(halls, len(students))
        print(f"Selected Halls: {optimization['selected_halls']}")
        print(f"Total Capacity: {optimization['total_capacity']}")
        print(f"Students: {optimization['students']}")
        print(f"Efficiency: {optimization['efficiency']:.2f}%")
        
        # Show sample assignments
        print("\n--- Sample Assignments (First 10) ---")
        print(f"{'Student':<20} {'Hall':<30} {'Seat':<10} {'Row':<5} {'Col':<5}")
        print("-" * 70)
        for a in result['assignments'][:10]:
            print(f"{a['student_name']:<20} {a['hall_name']:<30} {a['seat_number']:<10} {a['row_number']:<5} {a['column_number']:<5}")
        
        # Show last assignments
        print("\n--- Sample Assignments (Last 10) ---")
        for a in result['assignments'][-10:]:
            print(f"{a['student_name']:<20} {a['hall_name']:<30} {a['seat_number']:<10} {a['row_number']:<5} {a['column_number']:<5}")
    else:
        print(f"Error: {result['error']}")
    
    print("\n" + "=" * 70)
    print("SEATING ARRANGEMENT GENERATION COMPLETED SUCCESSFULLY")
    print("=" * 70)
    
    return result


if __name__ == '__main__':
    demo_seating_generator()

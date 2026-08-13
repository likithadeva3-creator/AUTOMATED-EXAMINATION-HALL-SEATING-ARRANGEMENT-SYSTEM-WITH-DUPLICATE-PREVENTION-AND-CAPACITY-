"""
Duplicate Prevention and Validation Module
Implements comprehensive duplicate detection, prevention, and resolution
for examination hall seating assignments.
"""

from datetime import datetime
import json


class DuplicateChecker:
    """
    Comprehensive duplicate detection and prevention system for seating assignments.
    Uses multiple detection strategies including seat-based, student-based,
    and hall-capacity-based validation.
    """
    
    def __init__(self):
        self.violation_log = []
        self.resolution_count = 0
    
    def check_seat_duplicates(self, assignments):
        """
        Check for duplicate seat assignments (same hall, same seat number).
        Returns list of duplicate conflicts.
        """
        seat_map = {}
        duplicates = []
        
        for assignment in assignments:
            key = (assignment['hall_id'], assignment['seat_number'])
            if key in seat_map:
                duplicates.append({
                    'type': 'seat_duplicate',
                    'hall_id': assignment['hall_id'],
                    'seat_number': assignment['seat_number'],
                    'student1': seat_map[key],
                    'student2': assignment['student_name'],
                    'severity': 'critical'
                })
            else:
                seat_map[key] = assignment['student_name']
        
        return duplicates
    
    def check_student_duplicates(self, assignments):
        """
        Check if any student is assigned to multiple seats.
        Returns list of student-level duplicates.
        """
        student_map = {}
        duplicates = []
        
        for assignment in assignments:
            student_id = assignment['student_id']
            if student_id in student_map:
                duplicates.append({
                    'type': 'student_duplicate',
                    'student_id': student_id,
                    'student_name': assignment['student_name'],
                    'seat1': student_map[student_id],
                    'seat2': assignment['seat_number'],
                    'severity': 'critical'
                })
            else:
                student_map[student_id] = assignment['seat_number']
        
        return duplicates
    
    def check_hall_capacity_violations(self, assignments, halls):
        """
        Check if any hall exceeds its seating capacity.
        Returns list of capacity violations.
        """
        hall_counts = {}
        hall_map = {h['id'] if isinstance(h, dict) else h.id: h for h in halls}
        violations = []
        
        for assignment in assignments:
            hall_id = assignment['hall_id']
            if hall_id is None:
                continue
            hall_counts[hall_id] = hall_counts.get(hall_id, 0) + 1
        
        for hall_id, count in hall_counts.items():
            hall = hall_map.get(hall_id)
            if hall:
                capacity = hall['capacity'] if isinstance(hall, dict) else hall.capacity
                hall_name = hall['hall_name'] if isinstance(hall, dict) else hall.hall_name
                if count > capacity:
                    violations.append({
                        'type': 'capacity_exceeded',
                        'hall_id': hall_id,
                        'hall_name': hall_name,
                        'capacity': capacity,
                        'assigned': count,
                        'overage': count - capacity,
                        'severity': 'critical'
                    })
        
        return violations
    
    def check_schedule_conflicts(self, assignments, exams):
        """
        Check if a student is assigned to multiple exams at the same time.
        Returns list of scheduling conflicts.
        """
        # Group assignments by student and exam date/time
        student_exams = {}
        conflicts = []
        
        for assignment in assignments:
            student_id = assignment['student_id']
            exam_id = assignment['exam_id']
            
            # Find exam details
            exam = None
            for e in exams:
                eid = e['id'] if isinstance(e, dict) else e.id
                if eid == exam_id:
                    exam = e
                    break
            
            if exam:
                date_time = (exam['exam_date'] if isinstance(exam, dict) else exam.exam_date,
                            exam['exam_time'] if isinstance(exam, dict) else exam.exam_time)
                
                if student_id not in student_exams:
                    student_exams[student_id] = []
                
                # Check for same date/time
                for existing_date_time in student_exams[student_id]:
                    if date_time == existing_date_time:
                        conflicts.append({
                            'type': 'schedule_conflict',
                            'student_id': student_id,
                            'student_name': assignment['student_name'],
                            'date_time': str(date_time),
                            'severity': 'warning'
                        })
                        break
                
                student_exams[student_id].append(date_time)
        
        return conflicts
    
    def validate_complete(self, assignments, halls, exams=None):
        """
        Run all validation checks and return comprehensive report.
        """
        results = {
            'timestamp': datetime.utcnow().isoformat(),
            'total_assignments': len(assignments),
            'checks_performed': 0,
            'violations_found': 0,
            'is_valid': True,
            'details': {}
        }
        
        # Check 1: Seat duplicates
        seat_dups = self.check_seat_duplicates(assignments)
        results['details']['seat_duplicates'] = {
            'count': len(seat_dups),
            'violations': seat_dups
        }
        results['checks_performed'] += 1
        results['violations_found'] += len(seat_dups)
        
        # Check 2: Student duplicates
        student_dups = self.check_student_duplicates(assignments)
        results['details']['student_duplicates'] = {
            'count': len(student_dups),
            'violations': student_dups
        }
        results['checks_performed'] += 1
        results['violations_found'] += len(student_dups)
        
        # Check 3: Hall capacity violations
        capacity_violations = self.check_hall_capacity_violations(assignments, halls)
        results['details']['capacity_violations'] = {
            'count': len(capacity_violations),
            'violations': capacity_violations
        }
        results['checks_performed'] += 1
        results['violations_found'] += len(capacity_violations)
        
        # Check 4: Schedule conflicts (if exams provided)
        if exams:
            schedule_conflicts = self.check_schedule_conflicts(assignments, exams)
            results['details']['schedule_conflicts'] = {
                'count': len(schedule_conflicts),
                'violations': schedule_conflicts
            }
            results['checks_performed'] += 1
            results['violations_found'] += len(schedule_conflicts)
        
        results['is_valid'] = results['violations_found'] == 0
        
        return results
    
    def generate_validation_report(self, assignments, halls, exams=None):
        """
        Generate a detailed validation report with statistics.
        """
        validation = self.validate_complete(assignments, halls, exams)
        
        print("=" * 70)
        print("SEATING ARRANGEMENT VALIDATION REPORT")
        print("=" * 70)
        print(f"\nTimestamp: {validation['timestamp']}")
        print(f"Total Assignments Checked: {validation['total_assignments']}")
        print(f"Validation Checks Performed: {validation['checks_performed']}")
        print(f"Total Violations Found: {validation['violations_found']}")
        print(f"Overall Status: {'VALID' if validation['is_valid'] else 'INVALID'}")
        
        for check_name, check_data in validation['details'].items():
            print(f"\n  {check_name.replace('_', ' ').title()}: {check_data['count']} violations")
            if check_data['violations']:
                for v in check_data['violations'][:5]:  # Show first 5
                    print(f"    - {v['type']}: {v['severity']}")
        
        print("\n" + "=" * 70)
        return validation


def demo_duplicate_checker():
    """Demonstration of duplicate checking"""
    print("\n" + "=" * 70)
    print("DUPLICATE PREVENTION SYSTEM - DEMONSTRATION")
    print("=" * 70)
    
    halls = [
        {'id': 1, 'hall_name': 'Hall A', 'capacity': 60},
        {'id': 2, 'hall_name': 'Hall B', 'capacity': 50},
        {'id': 3, 'hall_name': 'Hall C', 'capacity': 40},
    ]
    
    # Generate valid assignments
    assignments = []
    for i in range(100):
        hall_id = 1 if i < 60 else (2 if i < 110 else 3)
        assignments.append({
            'student_id': i + 1,
            'student_name': f'Student {i+1}',
            'hall_id': hall_id,
            'seat_number': f'S{i+1:03d}',
            'exam_id': 1
        })
    
    checker = DuplicateChecker()
    validation = checker.generate_validation_report(assignments, halls)
    
    # Generate intentionally invalid assignments for demonstration
    print("\n--- Testing with Intentional Duplicates ---")
    invalid_assignments = [
        {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},
        {'student_id': 2, 'student_name': 'Student 2', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},  # Duplicate seat
        {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 2, 'seat_number': 'S005', 'exam_id': 1},  # Duplicate student
    ]
    
    invalid_validation = checker.validate_complete(invalid_assignments, halls)
    print(f"\nInvalid Assignments Test:")
    print(f"  Total: {invalid_validation['total_assignments']}")
    print(f"  Seat Duplicates: {invalid_validation['details']['seat_duplicates']['count']}")
    print(f"  Student Duplicates: {invalid_validation['details']['student_duplicates']['count']}")
    print(f"  Status: {'VALID' if invalid_validation['is_valid'] else 'INVALID'}")
    
    print("\nDuplicate prevention demonstration completed.")


if __name__ == '__main__':
    demo_duplicate_checker()

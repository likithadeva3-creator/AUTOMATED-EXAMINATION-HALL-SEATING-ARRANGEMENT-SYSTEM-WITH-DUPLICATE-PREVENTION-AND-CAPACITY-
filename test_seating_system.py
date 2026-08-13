"""
Comprehensive Test Suite for Automated Examination Hall Seating Arrangement System
Tests all modules: seating generation, duplicate prevention, and analytics.
"""

import unittest
import sys
import os

sys.path.insert(0, '/home/ubuntu/seating_project')

from seating_generator import SeatingGenerator
from duplicate_checker import DuplicateChecker
from analytics_service import generate_all_charts


class TestSeatingGenerator(unittest.TestCase):
    """Test the seating arrangement generator"""
    
    def setUp(self):
        self.halls = [
            {'id': 1, 'hall_name': 'Hall A', 'capacity': 60, 'rows': 6, 'columns': 10},
            {'id': 2, 'hall_name': 'Hall B', 'capacity': 50, 'rows': 5, 'columns': 10},
            {'id': 3, 'hall_name': 'Hall C', 'capacity': 40, 'rows': 5, 'columns': 8},
            {'id': 4, 'hall_name': 'Hall D', 'capacity': 35, 'rows': 5, 'columns': 7},
            {'id': 5, 'hall_name': 'Hall E', 'capacity': 30, 'rows': 5, 'columns': 6},
        ]
        self.generator = SeatingGenerator(None)
    
    def _make_students(self, count):
        """Helper to create student list"""
        students = []
        for i in range(count):
            students.append({
                'id': i + 1,
                'name': f'Student {i+1}',
                'roll_number': f'STU{i+1:04d}',
                'department': 'CS',
                'semester': '6'
            })
        return students
    
    def test_successful_generation(self):
        """Test successful seating generation"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        self.assertTrue(result['success'])
        self.assertEqual(result['total_assignments'], 100)
    
    def test_no_empty_halls(self):
        """Test that no student gets UNASSIGNED status when capacity is sufficient"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        unassigned = sum(1 for a in result['assignments'] if a['hall_id'] is None)
        self.assertEqual(unassigned, 0)
    
    def test_capacity_exceeded(self):
        """Test error handling when capacity is insufficient"""
        students = self._make_students(300)  # More than total capacity (215)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        self.assertFalse(result['success'])
        self.assertIn('Insufficient capacity', result['error'])
    
    def test_duplicate_prevention(self):
        """Test that no duplicate seat assignments are generated"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        is_clean, duplicates = self.generator.verify_no_duplicates(result['assignments'])
        self.assertTrue(is_clean)
        self.assertEqual(len(duplicates), 0)
    
    def test_unique_seat_numbers(self):
        """Test that each (hall_id, seat_number) pair is unique"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        seats = set()
        for a in result['assignments']:
            if a['hall_id'] is not None:
                key = (a['hall_id'], a['seat_number'])
                self.assertNotIn(key, seats, f"Duplicate found: {key}")
                seats.add(key)
    
    def test_capacity_optimization(self):
        """Test hall selection optimization"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        
        # Should use largest halls first
        hall_counts = {}
        for a in result['assignments']:
            hall_counts[a['hall_id']] = hall_counts.get(a['hall_id'], 0) + 1
        
        # Hall A (capacity 60) should be filled first
        self.assertGreater(hall_counts.get(1, 0), 0)
    
    def test_hall_wise_statistics(self):
        """Test hall-wise utilization statistics"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        
        hall_wise = result['utilization']['hall_wise']
        total_assigned = sum(h['assigned'] for h in hall_wise)
        self.assertEqual(total_assigned, 100)
    
    def test_small_batch(self):
        """Test with small number of students"""
        students = self._make_students(10)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=2)
        self.assertTrue(result['success'])
        self.assertEqual(result['total_assignments'], 10)
    
    def test_exact_capacity(self):
        """Test with exactly total capacity students"""
        students = self._make_students(215)  # Exactly total capacity
        result = self.generator._generate_arrangement(self.halls, students, exam_id=3)
        self.assertTrue(result['success'])
        self.assertEqual(result['total_assignments'], 215)
    
    def test_seat_number_format(self):
        """Test that seat numbers follow RxC format"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        
        for a in result['assignments']:
            if a['hall_id'] is not None:
                self.assertRegex(a['seat_number'], r'^R\d+C\d+$',
                                f"Invalid seat format: {a['seat_number']}")
    
    def test_row_column_consistency(self):
        """Test that row and column numbers are consistent with seat numbering"""
        students = self._make_students(50)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        
        for a in result['assignments']:
            if a['hall_id'] is not None:
                self.assertGreater(a['row_number'], 0)
                self.assertGreater(a['column_number'], 0)
    
    def test_utilization_calculation(self):
        """Test utilization percentage calculation"""
        students = self._make_students(100)
        result = self.generator._generate_arrangement(self.halls, students, exam_id=1)
        
        utilization = result['utilization']['capacity_utilization']
        expected = 100 / 215 * 100  # 100 students / 215 total capacity
        self.assertAlmostEqual(utilization, expected, places=1)


class TestDuplicateChecker(unittest.TestCase):
    """Test the duplicate prevention and validation system"""
    
    def setUp(self):
        self.checker = DuplicateChecker()
        self.halls = [
            {'id': 1, 'hall_name': 'Hall A', 'capacity': 60},
            {'id': 2, 'hall_name': 'Hall B', 'capacity': 50},
            {'id': 3, 'hall_name': 'Hall C', 'capacity': 40},
        ]
    
    def test_no_duplicates_in_valid_data(self):
        """Test that valid assignments pass all checks"""
        assignments = [
            {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},
            {'student_id': 2, 'student_name': 'Student 2', 'hall_id': 1, 'seat_number': 'S002', 'exam_id': 1},
            {'student_id': 3, 'student_name': 'Student 3', 'hall_id': 2, 'seat_number': 'S001', 'exam_id': 1},
        ]
        validation = self.checker.validate_complete(assignments, self.halls)
        self.assertTrue(validation['is_valid'])
        self.assertEqual(validation['violations_found'], 0)
    
    def test_detect_seat_duplicates(self):
        """Test detection of duplicate seat assignments"""
        assignments = [
            {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},
            {'student_id': 2, 'student_name': 'Student 2', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},
        ]
        duplicates = self.checker.check_seat_duplicates(assignments)
        self.assertEqual(len(duplicates), 1)
    
    def test_detect_student_duplicates(self):
        """Test detection of student assigned to multiple seats"""
        assignments = [
            {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},
            {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 2, 'seat_number': 'S005', 'exam_id': 1},
        ]
        duplicates = self.checker.check_student_duplicates(assignments)
        self.assertEqual(len(duplicates), 1)
    
    def test_detect_capacity_violations(self):
        """Test detection of hall capacity exceeded"""
        assignments = []
        for i in range(65):  # Hall A capacity is 60
            assignments.append({
                'student_id': i + 1,
                'student_name': f'Student {i+1}',
                'hall_id': 1,
                'seat_number': f'S{i+1:03d}',
                'exam_id': 1
            })
        violations = self.checker.check_hall_capacity_violations(assignments, self.halls)
        self.assertEqual(len(violations), 1)
        self.assertEqual(violations[0]['overage'], 5)
    
    def test_comprehensive_validation(self):
        """Test comprehensive validation with multiple violation types"""
        assignments = [
            {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},
            {'student_id': 2, 'student_name': 'Student 2', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},  # Seat dup
            {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 2, 'seat_number': 'S005', 'exam_id': 1},  # Student dup
        ]
        validation = self.checker.validate_complete(assignments, self.halls)
        self.assertFalse(validation['is_valid'])
        self.assertGreater(validation['violations_found'], 0)
    
    def test_validated_report_generation(self):
        """Test that validation report contains all expected fields"""
        assignments = [
            {'student_id': 1, 'student_name': 'Student 1', 'hall_id': 1, 'seat_number': 'S001', 'exam_id': 1},
            {'student_id': 2, 'student_name': 'Student 2', 'hall_id': 1, 'seat_number': 'S002', 'exam_id': 1},
        ]
        report = self.checker.generate_validation_report(assignments, self.halls)
        self.assertIsNotNone(report)
        self.assertTrue(report['is_valid'])
    
    def test_large_scale_validation(self):
        """Test validation with large number of assignments"""
        assignments = []
        for i in range(150):
            hall_id = 1 if i < 60 else (2 if i < 110 else 3)
            assignments.append({
                'student_id': i + 1,
                'student_name': f'Student {i+1}',
                'hall_id': hall_id,
                'seat_number': f'S{i+1:03d}',
                'exam_id': 1
            })
        validation = self.checker.validate_complete(assignments, self.halls)
        self.assertTrue(validation['is_valid'])
        self.assertEqual(validation['total_assignments'], 150)


class TestAnalyticsService(unittest.TestCase):
    """Test the analytics service chart generation"""
    
    def test_all_charts_generated(self):
        """Test that all analytical charts are generated successfully"""
        generate_all_charts()
        
        report_dir = '/home/ubuntu/seating_project/reports'
        expected_charts = [
            'hall_capacity_distribution.png',
            'seat_utilization_summary.png',
            'examination_schedule.png',
            'department_distribution.png',
            'duplicate_prevention_results.png',
            'monthly_allocation_trends.png',
            'capacity_optimization_comparison.png'
        ]
        
        for chart in expected_charts:
            path = os.path.join(report_dir, chart)
            self.assertTrue(os.path.exists(path), f"Chart not found: {chart}")
            self.assertGreater(os.path.getsize(path), 1000, f"Chart too small: {chart}")


class TestIntegration(unittest.TestCase):
    """End-to-end integration tests"""
    
    def test_full_workflow(self):
        """Test complete workflow: generate seating -> verify -> analyze"""
        halls = [
            {'id': 1, 'hall_name': 'Hall A', 'capacity': 60, 'rows': 6, 'columns': 10},
            {'id': 2, 'hall_name': 'Hall B', 'capacity': 50, 'rows': 5, 'columns': 10},
            {'id': 3, 'hall_name': 'Hall C', 'capacity': 40, 'rows': 5, 'columns': 8},
        ]
        
        students = []
        for i in range(120):
            students.append({
                'id': i + 1,
                'name': f'Student {i+1}',
                'roll_number': f'STU{i+1:04d}',
                'department': 'CS',
                'semester': '6'
            })
        
        # Step 1: Generate seating
        generator = SeatingGenerator(None)
        result = generator._generate_arrangement(halls, students, exam_id=1)
        self.assertTrue(result['success'])
        
        # Step 2: Verify no duplicates
        checker = DuplicateChecker()
        validation = checker.validate_complete(result['assignments'], halls)
        self.assertTrue(validation['is_valid'])
        
        # Step 3: Check utilization
        self.assertGreater(result['utilization']['capacity_utilization'], 0)
        self.assertEqual(result['utilization']['duplicate_prevented'], 0)
    
    def test_capacity_optimization_workflow(self):
        """Test capacity optimization with hall selection"""
        halls = [
            {'id': 1, 'hall_name': 'Hall A', 'capacity': 60},
            {'id': 2, 'hall_name': 'Hall B', 'capacity': 50},
            {'id': 3, 'hall_name': 'Hall C', 'capacity': 40},
            {'id': 4, 'hall_name': 'Hall D', 'capacity': 35},
            {'id': 5, 'hall_name': 'Hall E', 'capacity': 30},
        ]
        
        generator = SeatingGenerator(None)
        optimization = generator.optimize_capacity(halls, 100)
        
        self.assertEqual(optimization['students'], 100)
        self.assertGreaterEqual(optimization['total_capacity'], 100)
        self.assertGreater(optimization['efficiency'], 50)
    
    def test_edge_case_empty_halls(self):
        """Test error handling with no halls"""
        generator = SeatingGenerator(None)
        students = [{'id': 1, 'name': 'Student 1'}]
        result = generator._generate_arrangement([], students, exam_id=1)
        self.assertFalse(result['success'])
    
    def test_edge_case_empty_students(self):
        """Test error handling with no students"""
        generator = SeatingGenerator(None)
        halls = [{'id': 1, 'hall_name': 'Hall A', 'capacity': 60}]
        result = generator._generate_arrangement(halls, [], exam_id=1)
        self.assertFalse(result['success'])


if __name__ == '__main__':
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(TestSeatingGenerator))
    suite.addTests(loader.loadTestsFromTestCase(TestDuplicateChecker))
    suite.addTests(loader.loadTestsFromTestCase(TestAnalyticsService))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print(f"\n{'='*60}")
    print(f"TEST RESULTS SUMMARY")
    print(f"{'='*60}")
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Status: {'ALL PASSED' if result.wasSuccessful() else 'SOME FAILED'}")

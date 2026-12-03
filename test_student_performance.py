import unittest
import student_performance as app

class StudentPerformanceTests(unittest.TestCase):
    def test_average_and_grade(self):
        s = app.PerformanceStudent("Test Student", "T001", [88, 92, 84])
        self.assertAlmostEqual(s.average(), 88.0)
        self.assertEqual(s.grade(), "A")

    def test_top_grade_boundary(self):
        s = app.PerformanceStudent("Perfect Score", "T002", [100, 100, 100])
        self.assertEqual(s.average(), 100.0)
        self.assertEqual(s.grade(), "A+")

    def test_low_grade_boundary(self):
        s = app.PerformanceStudent("Pass Boundary", "T003", [40, 40, 40])
        self.assertEqual(s.grade(), "E")

    def test_marks_property_returns_copy(self):
        s = app.PerformanceStudent("Encapsulation", "T004", [70, 80, 90])
        external = s.marks
        external["Maths"] = 0
        self.assertEqual(s.marks["Maths"], 70)

    def test_csv_demo_dataset_shape(self):
        records = app.load_students()
        self.assertGreaterEqual(len(records), 1)
        self.assertTrue(all(0 <= mark <= 100 for student in records for mark in student.marks.values()))

if __name__ == "__main__":
    unittest.main()

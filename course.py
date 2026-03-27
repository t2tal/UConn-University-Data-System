
from __future__ import annotations

from collections import Counter
from typing import Any, Dict, List, Optional



GRADE_POINTS: Dict[str, float] = {
    "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D": 1.0,
    "F": 0.0
}


class Course:
    """
    Course Class (Task 1)
    Designed by: Yagiz Sarikayalar
    """

    def __init__(self, course_code: str, credits: int) -> None:
        if not isinstance(course_code, str) or not course_code.strip():
            raise ValueError("course_code must be a non-empty string.")
        if not isinstance(credits, int) or credits <= 0:
            raise ValueError("credits must be a positive integer.")

        self.course_code: str = course_code.strip()
        self.credits: int = credits

        # Must contain Student objects at runtime (kept as Any to avoid circular imports).
        self.students: List[Any] = []

        # Internal set to prevent duplicates efficiently.
        self._student_keys = set()

    def _make_student_key(self, student: Any) -> Any:
        """
        Create a stable key to detect duplicates.
        Prefer student.student_id when available; otherwise fall back to object identity.
        Designed by: Yagiz Sarikayalar
        """
        sid = getattr(student, "student_id", None)
        if isinstance(sid, str) and sid.strip():
            return ("student_id", sid.strip())
        return ("object_id", id(student))

    def add_student(self, student: Any) -> None:
        """
        Adds a Student object to the course roster.
        Prevents duplicate entries.
        Designed by: Yagiz Sarikayalar
        """
        if student is None:
            raise ValueError("student cannot be None.")

        key = self._make_student_key(student)
        if key in self._student_keys:
            return

        self.students.append(student)
        self._student_keys.add(key)

    def get_student_count(self) -> int:
        """Returns the number of students currently enrolled."""
        return len(self.students)

    def _grade_points_for_this_course(self) -> List[float]:
        """
        Designed by: Yagiz Sarikayalar
        """
        pts: List[float] = []

        for student in self.students:
            courses_dict = getattr(student, "courses", None)
            if not isinstance(courses_dict, dict):
                continue

            grade = courses_dict.get(self, None)
            if not isinstance(grade, str):
                continue

            grade = grade.strip()
            if grade not in GRADE_POINTS:
                continue

            pts.append(GRADE_POINTS[grade])

        return pts

    def mean_grade_points(self) -> Optional[float]:
        pts = self._grade_points_for_this_course()
        if not pts:
            return None
        return sum(pts) / len(pts)

    def median_grade_points(self) -> Optional[float]:
        """Median grade points for this course. Returns None if no valid grades.
        Designed by: Yagiz Sarikayalar """
        pts = self._grade_points_for_this_course()
        if not pts:
            return None

        pts.sort()
        n = len(pts)
        mid = n // 2
        if n % 2 == 1:
            return pts[mid]
        return (pts[mid - 1] + pts[mid]) / 2

    def mode_grade_points(self) -> Optional[List[float]]:

        pts = self._grade_points_for_this_course()
        if not pts:
            return None

        counts = Counter(pts)
        max_freq = max(counts.values())
        modes = [val for val, freq in counts.items() if freq == max_freq]
        return sorted(modes)

    def grade_stats(self) -> Dict[str, Any]:
        """Convenience method returning mean/median/mode together.
        Designed by: Yagiz Sarikayalar """
        return {
            "course_code": self.course_code,
            "mean": self.mean_grade_points(),
            "median": self.median_grade_points(),
            "mode": self.mode_grade_points(),
            "count": len(self._grade_points_for_this_course()),
        }

    def __str__(self) -> str:
        return f"{self.course_code} ({self.credits} credits)"
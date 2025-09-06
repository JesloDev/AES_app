import json

# Load course requirements JSON once
with open('data/course_requirements.json') as f:
    course_requirements = json.load(f)

# Grade points for comparison
GRADE_VALUES = {
    "A1": 8,
    "B2": 7,
    "B3": 6,
    "C4": 5,
    "C5": 4,
    "C6": 3,
    "D7": 2,
    "E8": 1,
    "F9": 0,
}


def meets_course_requirements(course, waec_grades):
    """
    Check if candidate meets subject and grade requirements for given course.

    Args:
      course (str): Course name.
      waec_grades (dict): Candidate's subject grades, e.g. {"Mathematics": "B3"}

    Returns:
      bool: True if requirements met, False otherwise.
    """
    # Search faculties for course requirements
    requirements = None
    for faculty_courses in course_requirements.values():
        if course in faculty_courses:
            requirements = faculty_courses[course]
            break

    # No specific requirements means assume passed
    if requirements is None:
        return True

    min_grade_val = GRADE_VALUES.get(requirements.get("minimum_grade", "F9"), 0)

    # Check each required subject is present with minimum grade
    for subject in requirements.get("required_subjects", []):
        candidate_grade = waec_grades.get(subject)
        if candidate_grade is None:
            return False  # Missing required subject
        if GRADE_VALUES.get(candidate_grade.upper(), 0) < min_grade_val:
            return False  # Grade below minimum required

    return True

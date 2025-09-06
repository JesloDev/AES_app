from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Course:
    name: str
    cutoff_mark: float  # e.g., percentage cutoff like 80.0
    area_of_interest: str

@dataclass
class Faculty:
    name: str
    courses: List[Course] = field(default_factory=list)

@dataclass
class University:
    name: str
    faculties: Dict[str, Faculty] = field(default_factory=dict)

    def add_course(self, faculty_name: str, course_name: str, cutoff_mark: float):
        faculty = self.faculties.setdefault(faculty_name, Faculty(name=faculty_name))
        course = Course(name=course_name, cutoff_mark=cutoff_mark, area_of_interest=faculty_name)
        faculty.courses.append(course)

    def to_dict(self):
        return {
            "name": self.name,
            "faculties": {
                fname: {
                    "name": faculty.name,
                    "courses": [course.__dict__ for course in faculty.courses]
                } for fname, faculty in self.faculties.items()
            },
        }

    @staticmethod
    def from_dict(data: dict):
        uni = University(name=data.get("name", ""))
        for fname, fdata in data.get("faculties", {}).items():
            faculty = Faculty(name=fname)
            for course_data in fdata.get("courses", []):
                faculty.courses.append(Course(**course_data))
            uni.faculties[fname] = faculty
        return uni

    def save_to_file(self, filepath: str):
        import json
        with open(filepath, "w") as f:
            json.dump(self.to_dict(), f, indent=2)

    @staticmethod
    def load_from_file(filepath: str):
        import json
        with open(filepath) as f:
            data = json.load(f)
        return University.from_dict(data)

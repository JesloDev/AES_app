# scoring.py

GRADE_POINTS = {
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

def calculate_olevel_points(olevel_results):
    points = []
    for grade in olevel_results.values():
        points.append(GRADE_POINTS.get(grade.strip().upper(), 0))
    points.sort(reverse=True)
    return sum(points[:5])

def calculate_score(waec_grades, jamb_scores):
    jamb_total = sum(float(score) for score in jamb_scores.values())
    jamb_component = jamb_total * 0.15
    olevel_component = calculate_olevel_points(waec_grades)
    return jamb_component + olevel_component

def calculate_jamb_aggregate(jamb_scores):
    try:
        total_score = sum(float(score) for score in jamb_scores.values())
    except Exception:
        total_score = 0.0
    return total_score

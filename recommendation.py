import json

# Load data files once
with open('data/university_data.json') as f:
    university_data = json.load(f)

with open('data/course_cutoff.json') as f:
    course_cutoffs = json.load(f)

def check_eligibility_and_suggest(candidate_score, course):
    """
    Check if candidate is eligible for a course based on score cutoff
    and suggest other courses in same faculty eligible for.

    Args:
      candidate_score (int or float): Candidate's aggregate score.
      course (str): Course name.

    Returns:
      dict: Eligibility info, probability, suggestions, cutoffs.
    """
    # Verify course exists and find faculty for suggestions
    found_course_cutoff = None
    found_faculty = None
    for faculty, courses in university_data.items():
        if course in courses:
            found_course_cutoff = courses[course]
            found_faculty = faculty
            break

    if found_course_cutoff is None:
        return {"error": f"Course '{course}' not found"}

    cutoff = found_course_cutoff

    # Check eligibility by score crossing cutoff
    eligibility = candidate_score >= cutoff
    probability = estimate_probability(candidate_score, course)

    # Suggest other courses in the same faculty that candidate qualifies for
    suggestions = []
    if not eligibility:
        faculty_courses = university_data.get(found_faculty, {})
        for c, cutoff_mark in faculty_courses.items():
            if candidate_score >= cutoff_mark:
                suggestions.append(c)
        suggestions.sort(key=lambda c: faculty_courses[c])

    return {
        "eligibility": eligibility,
        "probability": round(probability * 100, 2),
        "suggestions": suggestions,
        "candidate_score": candidate_score,
        "cutoff": cutoff
    }

def get_cutoff_for_course(course_name):
    """
    Fetch cutoff from course_cutoff.json for dynamic probability calculations.

    Args:
      course_name (str): Course name.

    Returns:
      int or float or None: cutoff value or None if not found.
    """
    for faculty_courses in course_cutoffs.values():
        if course_name in faculty_courses:
            return faculty_courses[course_name]
    return None

def estimate_probability(score, course_name):
    """
    Estimate admission probability based on score and course cutoff.

    Args:
      score (int or float): Candidate score.
      course_name (str): Course name.

    Returns:
      float: Probability [0.0, 1.0].
    """
    cutoff = get_cutoff_for_course(course_name)
    if cutoff is None:
        return 0.0
    if score >= cutoff:
        return min(1.0, 0.5 + (score - cutoff) / 100)
    else:
        return max(0.0, (score / cutoff) * 0.5 if cutoff else 0)

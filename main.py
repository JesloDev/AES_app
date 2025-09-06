from flask import Flask, render_template, request
from scoring import calculate_score, calculate_jamb_aggregate
from recommendation import check_eligibility_and_suggest
from requirements import meets_course_requirements
import json

app = Flask(__name__)

# Load university data once globally for efficiency
with open('data/university_data.json') as f:
    university_data = json.load(f)

def get_all_courses():
    courses = []
    for faculty_courses in university_data.values():
        courses.extend(faculty_courses.keys())
    return sorted(courses)

def get_cutoff_for_course(course):
    for faculty_courses in university_data.values():
        if course in faculty_courses:
            return faculty_courses[course]
    return None

@app.route('/', methods=['GET', 'POST'])
def index():
    courses = get_all_courses()

    if request.method == 'POST':
        try:
            # Parse WAEC grades (5 subjects)
            waec_grades = {}
            for i in range(1, 6):
                subj = request.form.get(f'waec_subject_{i}', '').strip()
                grade = request.form.get(f'waec_grade_{i}', '').strip().upper()
                if subj and grade:
                    waec_grades[subj] = grade

            # Parse JAMB scores (4 subjects)
            jamb_scores = {}
            for i in range(1, 5):
                subj = request.form.get(f'jamb_subject_{i}', '').strip()
                score = request.form.get(f'jamb_score_{i}', '').strip()
                if subj and score.isdigit():
                    jamb_scores[subj] = int(score)

            prospective_course = request.form.get('course', '').strip()

            if not prospective_course:
                return render_template('index.html', courses=courses, error="Please select a prospective course")

            # Check if candidate meets course requirements
            if not meets_course_requirements(prospective_course, waec_grades):
                return render_template('index.html', courses=courses,
                                       error=f"You do not meet the subject or grade requirements for {prospective_course}")

            candidate_score = calculate_score(waec_grades, jamb_scores)
            jamb_aggregate = calculate_jamb_aggregate(jamb_scores)

            cutoff = get_cutoff_for_course(prospective_course)
            if cutoff is None:
                return render_template('index.html', courses=courses, error="Selected course cut-off not found")

            eligibility = jamb_aggregate >= cutoff

            result = check_eligibility_and_suggest(candidate_score, prospective_course)
            result.update({
                'eligibility': eligibility,
                'jamb_aggregate': jamb_aggregate,
                'cutoff': cutoff
            })

            return render_template('results.html', result=result, course=prospective_course)
        except Exception as e:
            return render_template('index.html', courses=courses, error=f"Error processing input: {e}")

    return render_template('index.html', courses=courses)

if __name__ == '__main__':
    app.run(debug=True)

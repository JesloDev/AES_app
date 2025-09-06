LASU Admission Eligibility Software Documentation
=================================================

Project Overview
----------------
This project is a web-based education consulting software focused on Lagos State University (LASU) undergraduate admission screening. It calculates the candidate’s LASU screening aggregate score from O’Level results and JAMB scores, determines eligibility for prospective courses, and suggests alternative courses within the same faculty if the candidate is not eligible for the selected course.

The solution is implemented as a Flask web application with modular components, including scoring logic, recommendation, data models, user requirements validation, and user interface templates.

Features
---------
- Input WAEC/NECO (O’Level) grades using LASU grading scale (A1 to F9).
- Input JAMB results for four subjects with numeric scores.
- Calculate LASU admission screening aggregate using official LASU formula.
- Check eligibility against faculty-specific departmental cutoff percentages.
- Validate candidate’s WAEC/O’Level subject and grade requirements for each prospective course.
- Suggest alternative courses within the candidate’s area of interest when ineligible.
- Inputs are handled case-insensitively for robust user experience.
- Responsive web interface with data validation.
- Extensible data model using Python dataclasses.
- Configurable course cutoff data and course requirements via JSON files.

Development Process
-------------------
1. **Scoring Module (`scoring.py`)**
   - Implemented LASU's official aggregate calculation formula:
     Aggregate Score = (Sum of JAMB scores * 0.15) + Sum of best 5 O’Level subject points.
   - O’Level grading scale fully supports LASU grades (A1=8, B2=7, ..., F9=0).
   - Clean separation of logic to easily update formulas or grading scales.

2. **Recommendation Module (`recommendation.py`)**
   - Loads course cutoff data from a nested JSON file (`university_data.json`).
   - Checks if candidate meets the cutoff mark of the chosen course.
   - Calculates probability heuristically based on score proximity to cutoff.
   - Suggests alternative courses within the same faculty where eligible.
   - Function signature updated for proper parameter usage and consistency.

3. **Requirements Module (`requirements.py`)**
   - Validates candidate’s WAEC/O’Level subject and minimum grade requirements for prospective courses.
   - Uses `course_requirements.json` file to model course-specific subject prerequisites and minimum grades.
   - Ensures candidate meets subject and grade thresholds before eligibility checks.

4. **Data Models (`models.py`)**
   - Utilizes Python dataclasses to model entities: Course, Faculty, University.
   - Supports JSON serialization/deserialization for maintaining and editing university data offline.
   - Facilitates scalable project structure and future feature extension.

5. **Web Application (`main.py`)**
   - Flask backend providing request handling, input parsing, validation, and response rendering.
   - Parses WAEC and JAMB form inputs and normalizes them case-insensitively.
   - Integrates scoring, requirements validation, and recommendation modules for decision making.
   - Provides detailed error handling and user feedback on form submissions.

6. **Frontend Templates (`templates/index.html` and `templates/results.html`)**
   - Accessible and validated forms for inputting exam results and course choice.
   - Inputs and selections are handled case-insensitively on the backend.
   - Clear result displays indicating eligibility, probability, and alternative suggestions.
   - Styled with simple CSS for usability and clean layout.

7. **Data Files (`data/university_data.json`, `data/course_cutoff.json`, `data/course_requirements.json`)**
   - `university_data.json`: Holds LASU courses grouped by faculty with screening cutoff marks in percentages.
   - `course_cutoff.json`: Contains the dynamic cutoff scores for courses used in probability estimations.
   - `course_requirements.json`: Defines required subjects and minimum grades for each course.
   - All files are easily updated to reflect admission policy changes and requirements.

Setup and Usage Instructions
----------------------------
1. **Environment Setup:**
   - Install Python 3.7+.
   - Create and activate a virtual environment (recommended).
   - Install Flask (and any other dependencies if added):
     ```
     pip install -r requirement.txt
     ```

2. **Project Layout:**

    Omogiate Deborah Divine - 210831030/
    │
    ├── main.py                   # Flask application with normalized case-insensitive inputs
    ├── models.py                 # University, Course, Cutoff data models
    ├── scoring.py                # Scoring algorithms
    ├── recommendation.py         # Eligibility, probability, and suggestion logic
    ├── requirements.py           # Course subject and grade requirement validations
    ├── templates/
    │   ├── index.html            # Home/input form
    │   ├── results.html          # Results page
    ├── README.txt                # Documentation/Manual
    ├── requirement.txt           # dependencies
    └── data/
        ├── university_data.json  # University courses and cutoff info
        ├── course_cutoff.json    # Cutoff marks for probability calculations
        └── course_requirements.json # Course subject and grade requirements

3. **Running the Application:**
- Start the Flask app:
    ```
    python main.py
    ```
- Access the web interface by navigating to `http://127.0.0.1:5000/` within a browser.

4. **Using the Software:**
- Enter WAEC/NECO subject names and LASU grades for at least 5 subjects (case-insensitive).
- Enter JAMB subject names and scores for exactly 4 subjects (case-insensitive).
- Enter the prospective LASU course name (case-insensitive).
- Submit the form to calculate:
- The candidate’s aggregate score.
- Eligibility status for the selected course.
- Estimated admission probability.
- Alternative course suggestions if ineligible.

5. **Modifying University Data:**
- Edit JSON files in the `data/` directory (`university_data.json`, `course_cutoff.json`, `course_requirements.json`) to add/remove courses or adjust cutoff percentages and requirements.
- Use `models.py` to handle complex data modifications programmatically.

Development Notes & Future Enhancements
---------------------------------------
- Unit tests can be added to validate scoring, requirements, and recommendation logic.
- Integration with actual JAMB or WAEC APIs for automatic candidate data retrieval.
- Improved UI/UX with frameworks like Bootstrap or React.
- User authentication and profile management.
- RESTful API endpoints for programmatic access.
- Database persistence instead of JSON files for scalability.


---

End of Documentation

# Resume Review & Feedback Tool

## Description

This project is a simple command-line resume reviewer written in Python. It asks the user for resume details, checks the content against a junior-level skill checklist, and then prints a score with practical feedback.

The tool is designed to help users quickly spot missing resume sections, weak skill coverage, and areas that need clearer project or experience details.

## Features

- Interactive command-line input
- Resume score out of 100
- Target-role focused feedback
- Skill checklist for junior candidates
- Missing-section suggestions
- Project strength hints based on action words
- No external dependencies

## How It Works

1. The script asks for resume fields such as name, target role, education, experience, projects, skills, certifications, internships, portfolio link, and full resume text.
2. It normalizes the skill list and scans the text for common junior-level skills.
3. It builds feedback based on missing sections and weak skill coverage.
4. It calculates a score based on the completeness of the resume.
5. It prints a short HR-style review with strengths and improvement suggestions.

## Tech Stack

- Python 3
- Standard library only

## File

- `Resume Review & fedback coad.py` - main interactive resume review script

## Skill Checklist

The script checks for these recommended junior skills:

- Python
- JavaScript
- HTML
- CSS
- Git
- GitHub
- SQL
- REST API
- Flask
- Django
- Pandas
- NumPy
- Problem solving
- Communication
- Teamwork
- Data structures
- Algorithms
- OOP

## Requirements

- Python 3.8 or newer

No extra packages are required.

## Usage

Run the script from the terminal:

```bash
python "Resume Review & fedback coad.py"
```

Then answer the prompts with short, honest details about your resume.

## Example Flow

The program will ask for inputs like:

- Full name
- Target role
- Education details
- Work experience or internship summary
- Projects you have built
- Skills
- Certifications or courses
- Internships or volunteering
- GitHub or portfolio link
- Full resume text

After that, it prints:

- Candidate name
- Target role
- Resume score
- Strengths and improvements
- Best next improvements

## Scoring Guide

The score is based on how complete the resume looks.

Points are added for:

- target role clarity
- education details
- experience or internships
- projects
- portfolio or GitHub link
- at least five skills
- certifications
- keyword matches for junior-level skills

The final score is capped at 100.

## Example Output

```text
HR Review
========================================
Candidate: Zohaib Khan
Target role: Python Developer
Resume score: 78/100

Strengths / Improvements
- Add 2 to 4 projects. Junior resumes are stronger when projects show real work.
- Add a GitHub or portfolio link so employers can verify your work.
- Likely missing skills for a junior profile: sql, rest api, teamwork.

Best next improvements
- Keep the resume to one page.
- Add numbers to projects and experience, such as users served, features built, or time saved.
- Tailor keywords to the job description before applying.
```

## Customization

You can edit the `RECOMMENDED_JUNIOR_SKILLS` set in the script to match a different role, such as:

- frontend developer
- backend developer
- data analyst
- full-stack developer
- machine learning beginner

You can also adjust the scoring rules in `score_resume()` if you want stricter or softer scoring.

## Limitations

- The review is rule-based, not AI-based.
- It checks for keyword presence, not true resume quality.
- It does not parse a PDF or DOCX file.
- It does not compare against a live job description.

## Future Improvements

- Support resume upload from text files or PDF files
- Add job-description matching
- Improve keyword detection with synonym handling
- Export the review to a text or JSON report
- Add a simple GUI or web interface

## Recommended Next Step

Use this tool as a fast first-pass resume checker, then manually refine the resume for the specific job you want.
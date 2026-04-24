# main.py
# Flask backend for Resume Skill Extractor & Job Matcher

import os
import re
from flask import Flask, render_template, request, jsonify
from PyPDF2 import PdfReader
from skills_list import SKILLS_LIST, JOB_ROLES

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def extract_text_from_pdf(file):
    """Extract text from all pages of a PDF file."""
    try:
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
        return text.strip()
    except Exception as e:
        return None


def clean_text(text):
    """Clean extracted text by removing extra spaces and special characters."""
    # Replace newlines and tabs with spaces
    text = text.replace("\n", " ").replace("\t", " ")
    # Remove special characters but keep letters, numbers, spaces, +, #, .
    text = re.sub(r"[^a-zA-Z0-9\s\+\#\.]", " ", text)
    # Collapse multiple spaces into one
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text):
    """Extract matching skills from resume text (case-insensitive)."""
    # Convert text to lowercase for matching
    text_lower = clean_text(text).lower()

    found_skills = []
    for skill in SKILLS_LIST:
        # Use word boundary matching to avoid partial matches
        # e.g., "css" should not match inside "accessing"
        pattern = r"(?<![a-zA-Z])" + re.escape(skill) + r"(?![a-zA-Z])"
        if re.search(pattern, text_lower):
            found_skills.append(skill)

    # Remove duplicates (shouldn't happen, but just in case) and sort
    found_skills = sorted(set(found_skills))
    return found_skills


def match_roles(extracted_skills):
    """
    Match extracted skills against job roles.
    Returns top 2 roles sorted by match percentage,
    plus missing skills for the best role.
    """
    results = []

    for role, required_skills in JOB_ROLES.items():
        # Find which required skills the candidate has
        matched = [s for s in required_skills if s in extracted_skills]
        missing = [s for s in required_skills if s not in extracted_skills]

        # Calculate match percentage
        if len(required_skills) > 0:
            match_pct = round((len(matched) / len(required_skills)) * 100)
        else:
            match_pct = 0

        results.append({
            "role": role,
            "match_percent": match_pct,
            "matched_skills": matched,
            "missing_skills": missing
        })

    # Sort by match percentage (highest first)
    results.sort(key=lambda x: x["match_percent"], reverse=True)

    # Get top 2 roles
    top_roles = results[:2]

    # Missing skills for the best matching role
    best_missing = results[0]["missing_skills"] if results else []

    return top_roles, best_missing


@app.route("/")
def index():
    """Render the main page."""
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    """Analyze resume text or PDF and return results as JSON."""
    resume_text = ""

    # Check if a PDF file was uploaded
    if "pdf_file" in request.files:
        pdf_file = request.files["pdf_file"]
        if pdf_file and pdf_file.filename and pdf_file.filename.endswith(".pdf"):
            extracted = extract_text_from_pdf(pdf_file)
            if extracted:
                resume_text = extracted
            else:
                return jsonify({"error": "Could not extract text from the PDF. Please try pasting the text instead."}), 400

    # Check if text was provided in the textarea
    text_input = request.form.get("resume_text", "").strip()
    if text_input:
        # If both PDF and text are provided, combine them
        resume_text = (resume_text + " " + text_input).strip()

    # Validate that we have some input
    if not resume_text:
        return jsonify({"error": "Please paste your resume text or upload a PDF file."}), 400

    # Extract skills from the resume
    skills = extract_skills(resume_text)

    if not skills:
        return jsonify({
            "error": "No matching skills found in the resume. Try adding more technical skills to your resume."
        }), 400

    # Match against job roles
    top_roles, missing_skills = match_roles(skills)

    # Format skill names for display (capitalize properly)
    display_skills = [s.title() if s not in ["c++", "css", "html", "sql", "php", "aws"]
                      else s.upper() for s in skills]
    # Fix specific capitalization
    display_map = {
        "node.js": "Node.js", "spring boot": "Spring Boot", "rest api": "REST API",
        "mysql": "MySQL", "mongodb": "MongoDB", "graphql": "GraphQL",
        "react": "React", "flask": "Flask", "django": "Django",
        "docker": "Docker", "kubernetes": "Kubernetes", "git": "Git",
        "pandas": "Pandas", "numpy": "NumPy", "typescript": "TypeScript",
        "linux": "Linux", "javascript": "JavaScript", "python": "Python",
        "java": "Java"
    }
    display_skills = [display_map.get(s, s.upper()) for s in skills]

    display_missing = [display_map.get(s, s.upper()) for s in missing_skills]

    # Format top roles for display
    display_roles = []
    for role in top_roles:
        display_roles.append({
            "role": role["role"],
            "match_percent": role["match_percent"],
            "matched_skills": [display_map.get(s, s.upper()) for s in role["matched_skills"]],
            "missing_skills": [display_map.get(s, s.upper()) for s in role["missing_skills"]]
        })

    return jsonify({
        "skills": display_skills,
        "top_roles": display_roles,
        "missing_skills": display_missing,
        "best_role": display_roles[0]["role"] if display_roles else "N/A"
    })


if __name__ == "__main__":
    print("\n🚀 Resume Skill Extractor & Job Matcher")
    print("   Open http://127.0.0.1:5000 in your browser\n")
    app.run(debug=True)

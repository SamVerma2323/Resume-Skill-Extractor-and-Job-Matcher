\# 🤖 Project: Resume Skill Extractor \& Job Matcher



\## 🎯 Objective

Build a simple AI-based web application that extracts skills from a resume (PDF or text input) and suggests suitable job roles using keyword-based matching.



\---



\## 🧱 Tech Stack

\- Python (backend logic)

\- HTML + CSS (frontend UI)

\- JavaScript (for interaction)

\- PyPDF2 (for PDF text extraction)



\---



\## 🎨 Frontend Requirements

\- Clean and modern UI using HTML + CSS

\- Input options:

&#x20; - Text area to paste resume

&#x20; - File upload for PDF

\- Button: "Analyze Resume"

\- Output section displaying:

&#x20; - Extracted skills

&#x20; - Top 2 job roles

&#x20; - Match percentage

&#x20; - Missing skills



\---



\## 📊 Input Handling



\### Text Input

\- Accept resume text from textarea



\### PDF Input

\- Accept PDF file upload

\- Extract text using PyPDF2

\- Handle multi-page PDFs

\- Clean extracted text (remove extra spaces, special characters)



\---



\## 🧠 Skill Extraction Logic

\- Convert text to lowercase

\- Remove punctuation

\- Match predefined skills list

\- Remove duplicate skills



\---



\## 📋 Skills List

Include 15–25 skills such as:

Java, Python, SQL, MySQL, Spring Boot, React, JavaScript, HTML, CSS, Node.js, MongoDB, Git, Docker, C++, PHP, etc.



Store in a separate file.



\---



\## 💼 Job Roles Mapping



\### Backend Developer

\- Java, Spring Boot, SQL, MySQL



\### Frontend Developer

\- React, JavaScript, HTML, CSS



\### Data Analyst

\- Python, SQL, Pandas



\---



\## ⚙️ Matching Logic

\- Count matched skills for each role

\- Calculate percentage:

&#x20; 

&#x20; match % = (matched skills / total required skills) \* 100



\- Sort roles based on match %

\- Select top 2 roles



\---



\## 📊 Output

Display:

\- Skills Found

\- Top 2 Roles with match %

\- Missing skills for best role



\---



\## 📁 File Structure

\- main.py

\- skills\_list.py

\- templates/index.html

\- static/style.css



\---



\## 📌 Requirements

\- Code should be simple and readable

\- Use minimal dependencies

\- Add comments for clarity



\---



\## 🎯 Expected Output Example



Skills Found: Java, SQL, Spring Boot  

Top Roles:  

1\. Backend Developer (75%)  

2\. Data Analyst (50%)  



Missing Skills (Backend): MySQL


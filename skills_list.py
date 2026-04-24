# skills_list.py
# Contains the master list of skills and job roles mapping

# Master list of skills to search for in resumes
SKILLS_LIST = [
    "python", "java", "sql", "mysql", "spring boot",
    "react", "javascript", "html", "css", "node.js",
    "mongodb", "git", "docker", "c++", "php",
    "pandas", "numpy", "flask", "django", "typescript",
    "aws", "linux", "rest api", "graphql", "kubernetes"
]

# Job roles mapped to their required skills
JOB_ROLES = {
    "Backend Developer": ["java", "spring boot", "sql", "mysql", "rest api", "git"],
    "Frontend Developer": ["react", "javascript", "html", "css", "typescript", "git"],
    "Data Analyst": ["python", "sql", "pandas", "numpy"],
    "Full Stack Developer": ["javascript", "react", "node.js", "mongodb", "html", "css", "git"],
    "DevOps Engineer": ["docker", "kubernetes", "aws", "linux", "git"],
    "Python Developer": ["python", "flask", "django", "sql", "git", "rest api"]
}

"""
Resume Builder
---------------
A beginner-friendly command-line Python project using:
- pandas: organize resume information
- NumPy: calculate simple skill statistics
- Matplotlib: create a visual skill chart and resume PDF

Run: python main.py
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def get_list(prompt):
    """Read comma-separated items from the user."""
    value = input(prompt).strip()
    return [item.strip() for item in value.split(",") if item.strip()]


def collect_resume():
    print("\n=== RESUME BUILDER ===")
    print("Enter your details. Press Enter to skip optional information.\n")

    personal = {
        "name": input("Full name: ").strip(),
        "email": input("Email: ").strip(),
        "phone": input("Phone: ").strip(),
        "location": input("City, State: ").strip(),
        "linkedin": input("LinkedIn URL: ").strip(),
        "github": input("GitHub URL: ").strip(),
        "summary": input("Professional summary: ").strip(),
    }

    education = []
    print("\nEDUCATION (enter at least one; leave course blank to finish)")
    while True:
        course = input("Course / Degree: ").strip()
        if not course:
            break
        education.append({
            "course": course,
            "institution": input("Institution: ").strip(),
            "year": input("Year / Duration: ").strip(),
            "result": input("CGPA / Percentage (optional): ").strip()
        })

    skills = get_list("\nSkills (comma-separated): ")

    projects = []
    print("\nPROJECTS (leave project name blank to finish)")
    while True:
        name = input("Project name: ").strip()
        if not name:
            break
        projects.append({
            "name": name,
            "description": input("Description: ").strip(),
            "technologies": ", ".join(get_list("Technologies (comma-separated): "))
        })

    experience = []
    print("\nEXPERIENCE / INTERNSHIPS (leave role blank to finish)")
    while True:
        role = input("Role / Position: ").strip()
        if not role:
            break
        experience.append({
            "role": role,
            "organization": input("Organization: ").strip(),
            "duration": input("Duration: ").strip(),
            "description": input("What did you do?: ").strip()
        })

    return personal, education, skills, projects, experience


def save_csv(personal, education, skills, projects, experience):
    """Save structured sections as CSV files using pandas."""
    pd.DataFrame([personal]).to_csv(OUTPUT_DIR / "personal_details.csv", index=False)
    pd.DataFrame(education, columns=["course", "institution", "year", "result"]).to_csv(
        OUTPUT_DIR / "education.csv", index=False
    )
    pd.DataFrame({"skill": skills}).to_csv(OUTPUT_DIR / "skills.csv", index=False)
    pd.DataFrame(projects, columns=["name", "description", "technologies"]).to_csv(
        OUTPUT_DIR / "projects.csv", index=False
    )
    pd.DataFrame(experience, columns=["role", "organization", "duration", "description"]).to_csv(
        OUTPUT_DIR / "experience.csv", index=False
    )


def build_resume_text(personal, education, skills, projects, experience):
    """Create a clean text version of the resume."""
    lines = [
        personal["name"].upper(),
        " | ".join(x for x in [
            personal["email"], personal["phone"], personal["location"],
            personal["linkedin"], personal["github"]
        ] if x),
        "",
        "PROFILE",
        personal["summary"],
        "",
        "EDUCATION"
    ]

    for item in education:
        line = f'{item["course"]} — {item["institution"]}'
        extras = " | ".join(x for x in [item["year"], item["result"]] if x)
        lines.append(line + (f"\n{extras}" if extras else ""))

    lines += ["", "TECHNICAL SKILLS", ", ".join(skills), "", "PROJECTS"]
    for item in projects:
        lines.append(item["name"])
        lines.append(item["description"])
        if item["technologies"]:
            lines.append("Technologies: " + item["technologies"])

    lines += ["", "EXPERIENCE"]
    for item in experience:
        lines.append(f'{item["role"]} — {item["organization"]} ({item["duration"]})')
        lines.append(item["description"])

    return "\n".join(lines).strip() + "\n"


def create_skill_chart(skills):
    """Use NumPy and Matplotlib to create a simple skills overview."""
    if not skills:
        return

    # NumPy is used to create a numeric score for each entered skill.
    scores = np.ones(len(skills), dtype=int)
    plt.figure(figsize=(9, max(3, len(skills) * 0.45)))
    plt.barh(skills, scores)
    plt.xlabel("Listed in resume")
    plt.title("Technical Skills")
    plt.xlim(0, 1.2)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "skills_chart.png", dpi=200)
    plt.close()


def create_resume_pdf(personal, education, skills, projects, experience):
    """Render a simple one- or multi-page resume PDF using Matplotlib."""
    content = build_resume_text(personal, education, skills, projects, experience)
    lines = content.splitlines()

    # Split text across pages so long resumes remain readable.
    page_size = 38
    pages = [lines[i:i + page_size] for i in range(0, len(lines), page_size)] or [[]]

    with plt.rc_context({"font.family": "DejaVu Sans"}):
        from matplotlib.backends.backend_pdf import PdfPages
        with PdfPages(OUTPUT_DIR / "resume.pdf") as pdf:
            for page_number, page_lines in enumerate(pages):
                fig = plt.figure(figsize=(8.27, 11.69))  # A4
                fig.patch.set_facecolor("white")
                y = 0.95
                for index, line in enumerate(page_lines):
                    if index == 0 and page_number == 0:
                        fontsize, weight = 18, "bold"
                    elif line in {
                        "PROFILE", "EDUCATION", "TECHNICAL SKILLS",
                        "PROJECTS", "EXPERIENCE"
                    }:
                        fontsize, weight = 12, "bold"
                        y -= 0.012
                    else:
                        fontsize, weight = 9.5, "normal"

                    fig.text(0.09, y, line if line else " ", fontsize=fontsize,
                             fontweight=weight, va="top", wrap=True)
                    y -= 0.027 if line else 0.018

                plt.axis("off")
                pdf.savefig(fig, bbox_inches="tight")
                plt.close(fig)


def main():
    personal, education, skills, projects, experience = collect_resume()

    if not personal["name"]:
        print("\nName is required. Please run the program again.")
        return

    save_csv(personal, education, skills, projects, experience)

    resume_text = build_resume_text(personal, education, skills, projects, experience)
    (OUTPUT_DIR / "resume.txt").write_text(resume_text, encoding="utf-8")

    create_skill_chart(skills)
    create_resume_pdf(personal, education, skills, projects, experience)

    print("\nResume created successfully!")
    print(f"Your files are saved in: {OUTPUT_DIR.resolve()}")
    print("- resume.pdf")
    print("- resume.txt")
    print("- skills_chart.png (if you entered skills)")
    print("- CSV files containing your resume data")


if __name__ == "__main__":
    main()

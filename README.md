# Resume Builder

A beginner-friendly command-line Python project that collects resume details and creates:
- `resume.pdf` — a printable resume
- `resume.txt` — a plain-text resume
- `skills_chart.png` — a simple chart of listed skills
- CSV files — saved personal details, education, skills, projects, and experience

## Libraries used
- NumPy
- Pandas
- Matplotlib

## Installation
Make sure Python is installed. Open a terminal in this project folder and run:

```bash
pip install numpy pandas matplotlib
```

## Run the project

```bash
python main.py
```

Follow the prompts and enter your information. Press Enter on a blank project/role/course name to finish that section.

## Output
All generated files are stored in the `output` folder.

## Project workflow
1. Collect user information through the terminal.
2. Store resume sections in Pandas DataFrames.
3. Save the information as CSV files.
4. Use NumPy to prepare numeric values for the skills chart.
5. Use Matplotlib to generate the skills chart and PDF resume.

## Note
Review the generated resume before sending it to an employer. Keep descriptions accurate and concise.

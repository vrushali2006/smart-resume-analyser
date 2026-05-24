from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
SKILLS_FILE = BASE_DIR / "data" / "skills_list.txt"


def load_skills():
    with SKILLS_FILE.open("r", encoding="utf-8") as file:
        return [line.strip().lower() for line in file if line.strip()]


def extract_skills(resume_text):
    text = resume_text.lower()
    skills = load_skills()
    return sorted({skill for skill in skills if skill in text})

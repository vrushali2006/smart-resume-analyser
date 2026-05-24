from pathlib import Path

from utils.section_analyser import analyse_sections
from utils.skills_extractor import extract_skills


BASE_DIR = Path(__file__).resolve().parents[1]
JOB_ROLES_FILE = BASE_DIR / "data" / "job_roles.json"


def analyse_resume(resume_text, target_role):
    matched_skills = extract_skills(resume_text)
    role_skills = get_role_skills(target_role)
    missing_skills = sorted(set(role_skills) - set(matched_skills))
    matched_role_skills = sorted(set(role_skills) & set(matched_skills))
    sections = analyse_sections(resume_text)
    word_count = len(resume_text.split())

    score_breakdown = calculate_score(
        role_skills=role_skills,
        matched_role_skills=matched_role_skills,
        sections=sections,
        word_count=word_count,
        resume_text=resume_text,
    )

    suggestions = generate_suggestions(missing_skills, sections, word_count)

    return {
        "ats_score": score_breakdown["total"],
        "score_breakdown": score_breakdown,
        "target_role": target_role.replace("_", " ").title(),
        "matched_skills": matched_skills,
        "matched_role_skills": matched_role_skills,
        "missing_skills": missing_skills,
        "sections": sections,
        "word_count": word_count,
        "suggestions": suggestions,
    }


def get_role_skills(target_role):
    import json

    with JOB_ROLES_FILE.open("r", encoding="utf-8") as file:
        job_roles = json.load(file)

    return [skill.lower() for skill in job_roles.get(target_role, [])]


def calculate_score(role_skills, matched_role_skills, sections, word_count, resume_text):
    if role_skills:
        skills_score = round((len(matched_role_skills) / len(role_skills)) * 40)
    else:
        skills_score = 0

    section_score = round((len(sections["present"]) / sections["total"]) * 30)
    length_score = 10 if 250 <= word_count <= 900 else 5 if word_count > 100 else 0
    contact_score = 10 if has_contact_info(resume_text) else 0
    formatting_score = 10 if has_basic_formatting_signals(resume_text) else 5

    total = min(
        100,
        skills_score + section_score + length_score + contact_score + formatting_score,
    )

    return {
        "skills": skills_score,
        "sections": section_score,
        "length": length_score,
        "contact": contact_score,
        "formatting": formatting_score,
        "total": total,
    }


def has_contact_info(resume_text):
    text = resume_text.lower()
    return "@" in resume_text or "linkedin" in text or "github" in text


def has_basic_formatting_signals(resume_text):
    lines = [line.strip() for line in resume_text.splitlines() if line.strip()]
    return len(lines) >= 8


def generate_suggestions(missing_skills, sections, word_count):
    suggestions = []

    if missing_skills:
        top_missing = ", ".join(missing_skills[:5])
        suggestions.append(f"Add role-relevant skills such as {top_missing}.")

    if sections["missing"]:
        missing_sections = ", ".join(section.title() for section in sections["missing"])
        suggestions.append(f"Include missing sections: {missing_sections}.")

    if word_count < 250:
        suggestions.append("Add more detail to projects, achievements, and responsibilities.")
    elif word_count > 900:
        suggestions.append("Reduce length by keeping only relevant and high-impact details.")

    if not suggestions:
        suggestions.append("Resume structure looks good. Improve it further with measurable achievements.")

    return suggestions

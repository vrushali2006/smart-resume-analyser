SECTION_KEYWORDS = {
    "contact": ["email", "phone", "linkedin", "github"],
    "summary": ["summary", "objective", "profile"],
    "education": ["education", "degree", "university", "college"],
    "skills": ["skills", "technical skills", "technologies"],
    "experience": ["experience", "internship", "employment", "work history"],
    "projects": ["projects", "project"],
    "certifications": ["certifications", "certificate", "courses"],
}


def analyse_sections(resume_text):
    text = resume_text.lower()
    present = []
    missing = []

    for section, keywords in SECTION_KEYWORDS.items():
        if any(keyword in text for keyword in keywords):
            present.append(section)
        else:
            missing.append(section)

    return {
        "present": present,
        "missing": missing,
        "total": len(SECTION_KEYWORDS),
    }

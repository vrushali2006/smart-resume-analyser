from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT = Path("Vrushali_Kale_ATS_Resume_ML_Updated.docx")
BLUE = RGBColor(31, 77, 120)
BLACK = RGBColor(0, 0, 0)


def set_cell_text(paragraph, text, bold=False, size=10, color=BLACK):
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    run.font.color.rgb = color
    return run


def set_paragraph_spacing(paragraph, before=0, after=3, line=1.05):
    paragraph.paragraph_format.space_before = Pt(before)
    paragraph.paragraph_format.space_after = Pt(after)
    paragraph.paragraph_format.line_spacing = line


def add_section_heading(doc, text):
    paragraph = doc.add_paragraph()
    set_paragraph_spacing(paragraph, before=7, after=2, line=1.0)
    run = paragraph.add_run(text.upper())
    run.bold = True
    run.font.name = "Calibri"
    run.font.size = Pt(10.5)
    run.font.color.rgb = BLUE
    add_bottom_border(paragraph)
    return paragraph


def add_bottom_border(paragraph):
    p = paragraph._p
    p_pr = p.get_or_add_pPr()
    p_bdr = p_pr.find(qn("w:pBdr"))
    if p_bdr is None:
        p_bdr = OxmlElement("w:pBdr")
        p_pr.append(p_bdr)
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "D9E2F3")
    p_bdr.append(bottom)


def add_bullet(doc, text):
    paragraph = doc.add_paragraph(style="List Bullet")
    paragraph.paragraph_format.left_indent = Inches(0.22)
    paragraph.paragraph_format.first_line_indent = Inches(-0.12)
    set_paragraph_spacing(paragraph, before=0, after=2, line=1.04)
    run = paragraph.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(9.5)
    return paragraph


def add_role_line(doc, title, meta=None):
    paragraph = doc.add_paragraph()
    set_paragraph_spacing(paragraph, before=3, after=1, line=1.0)
    title_run = paragraph.add_run(title)
    title_run.bold = True
    title_run.font.name = "Calibri"
    title_run.font.size = Pt(10)
    if meta:
        meta_run = paragraph.add_run(f" | {meta}")
        meta_run.italic = True
        meta_run.font.name = "Calibri"
        meta_run.font.size = Pt(9.5)
        meta_run.font.color.rgb = RGBColor(80, 80, 80)
    return paragraph


def add_plain_paragraph(doc, text, size=9.7, after=3):
    paragraph = doc.add_paragraph()
    set_paragraph_spacing(paragraph, before=0, after=after, line=1.06)
    run = paragraph.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    return paragraph


def set_document_defaults(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.45)
    section.bottom_margin = Inches(0.45)
    section.left_margin = Inches(0.58)
    section.right_margin = Inches(0.58)
    section.header_distance = Inches(0.3)
    section.footer_distance = Inches(0.3)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(9.7)
    normal.font.color.rgb = BLACK
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.line_spacing = 1.05

    bullet = styles["List Bullet"]
    bullet.font.name = "Calibri"
    bullet.font.size = Pt(9.5)
    bullet.paragraph_format.space_after = Pt(2)


def build_resume():
    doc = Document()
    set_document_defaults(doc)

    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(name, before=0, after=1, line=1.0)
    run = name.add_run("VRUSHALI KALE")
    run.bold = True
    run.font.name = "Calibri"
    run.font.size = Pt(18)
    run.font.color.rgb = BLACK

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(contact, before=0, after=5, line=1.0)
    set_cell_text(
        contact,
        "9309455828 | vrushalikale2816@gmail.com | linkedin.com/in/vrushali-kale-19aa36291 | github.com/vrushali2006",
        size=9.4,
    )

    add_section_heading(doc, "Professional Summary")
    add_plain_paragraph(
        doc,
        "Information Technology Engineering student with hands-on experience in Java, Python, full-stack web development, AI-based projects, and data structures and algorithms. Skilled in building responsive web applications, RESTful backends, database-driven features, and resume analysis tools. Strong problem-solving, teamwork, and quick-learning abilities with interest in Software Engineering and Python/Web Development roles.",
        size=9.5,
        after=2,
    )

    add_section_heading(doc, "Technical Skills")
    add_plain_paragraph(
        doc,
        "Programming Languages: Java, Python, C, C++ | Web Technologies: HTML, CSS, JavaScript, React, Tailwind CSS | Backend: Node.js, Express.js, Flask | Databases: MySQL, MongoDB | Machine Learning & Data Analysis: Data Analysis, NumPy, Pandas, Scikit-learn, TensorFlow, NLP | Tools: Git, GitHub, Power BI, VS Code | Core Skills: DSA, REST APIs, OOP, Problem Solving, Teamwork",
        size=9.4,
        after=2,
    )

    add_section_heading(doc, "Education")
    add_role_line(
        doc,
        "B.E. in Information Technology",
        "Bharti Vidyapeeth College of Engineering for Women, Pune | 2023 - 2027",
    )
    add_plain_paragraph(doc, "CGPA: 8.54 / 10", size=9.4, after=1)

    add_section_heading(doc, "Projects")
    add_role_line(
        doc,
        "Smart Resume Analyser - ATS Inspired Application",
        "Python, Flask, PDF/DOCX Parsing, NLP, HTML, Tailwind CSS",
    )
    add_bullet(
        doc,
        "Developed an ATS-inspired web application that parses PDF/DOCX resumes, extracts text, detects skills, analyzes resume sections, and generates an ATS compatibility score.",
    )
    add_bullet(
        doc,
        "Implemented role-based skill matching, missing keyword detection, section analysis, score breakdown, and personalized resume improvement suggestions.",
    )
    add_bullet(
        doc,
        "Designed a clean dashboard to display matched skills, missing skills, resume score, section status, and actionable feedback for job seekers.",
    )

    add_role_line(
        doc,
        "Wanderlust - Full-Stack Travel Web Application",
        "Node.js, Express.js, MongoDB, Bootstrap",
    )
    add_bullet(
        doc,
        "Built an Airbnb-inspired travel listing platform with authentication, CRUD operations, image upload, and database-driven listing management.",
    )
    add_bullet(
        doc,
        "Created server-side routes and reusable views to support listing creation, editing, deletion, and user interaction workflows.",
    )

    add_role_line(
        doc,
        "Zerodha Clone - MERN Stack Application",
        "MongoDB, Express.js, React.js, Node.js",
    )
    add_bullet(
        doc,
        "Built a responsive stock trading platform clone using MERN stack technologies and a scalable React component-based architecture.",
    )
    add_bullet(
        doc,
        "Improved frontend maintainability by organizing reusable UI components and implementing responsive layouts for multiple screen sizes.",
    )

    add_role_line(
        doc,
        "TruthPulse - AI-Powered News Verifier",
        "AI, NLP, Machine Learning, Browser Extension",
    )
    add_bullet(
        doc,
        "Developed a browser extension concept for real-time fake news detection using AI, NLP, and machine learning-based credibility analysis.",
    )
    add_bullet(
        doc,
        "Worked on analyzing online news article content to support credibility checking and misinformation detection workflows.",
    )

    add_section_heading(doc, "Internship Experience")
    add_role_line(doc, "AI & Web Development Intern", "Passion Infotech")
    add_bullet(
        doc,
        "Contributed to TruthPulse by working on AI, NLP, machine learning, browser extension, and web development tasks.",
    )
    add_bullet(
        doc,
        "Collaborated on feature implementation and improved understanding of applied AI workflows in web-based tools.",
    )

    add_role_line(doc, "CRM & Web Development Intern", "Hash Kite Pvt. Ltd.")
    add_bullet(
        doc,
        "Managed Shopify website tasks, worked with CRM tools, and supported website customization activities.",
    )
    add_bullet(
        doc,
        "Customized web content using Drupal CMS and assisted in maintaining client-facing digital platforms.",
    )

    add_section_heading(doc, "Activities")
    add_bullet(
        doc,
        "NSS Volunteer with experience in community service, collaboration, and teamwork-based activities.",
    )

    doc.save(OUTPUT)


if __name__ == "__main__":
    build_resume()

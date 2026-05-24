from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

from utils.analyser import analyse_resume
from utils.parser import UnsupportedFileTypeError, extract_text


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
ALLOWED_EXTENSIONS = {".pdf", ".docx"}


app = Flask(__name__)
app.config["SECRET_KEY"] = "replace-this-secret-key"
app.config["UPLOAD_FOLDER"] = UPLOAD_DIR
UPLOAD_DIR.mkdir(exist_ok=True)


def is_allowed_file(filename):
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/analyse", methods=["POST"])
def analyse():
    uploaded_file = request.files.get("resume")
    target_role = request.form.get("target_role", "software_developer")

    if not uploaded_file or uploaded_file.filename == "":
        flash("Please upload a resume file.")
        return redirect(url_for("index"))

    if not is_allowed_file(uploaded_file.filename):
        flash("Only PDF and DOCX resumes are supported.")
        return redirect(url_for("index"))

    filename = secure_filename(uploaded_file.filename)
    file_path = app.config["UPLOAD_FOLDER"] / filename
    uploaded_file.save(file_path)

    try:
        resume_text = extract_text(file_path)
    except UnsupportedFileTypeError:
        flash("This file type is not supported.")
        return redirect(url_for("index"))
    except Exception:
        flash("Could not read this resume. Please try another file.")
        return redirect(url_for("index"))

    result = analyse_resume(resume_text, target_role)
    result["filename"] = filename

    return render_template("result.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)

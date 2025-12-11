import io
import re
import uuid
from pathlib import Path
from typing import List, Tuple

import pdfplumber
from docx import Document

from .models import ResumeResult, ScoreBreakdown


# ---------- TEXT EXTRACTION ----------

def extract_text_from_file_bytes(filename: str, data: bytes) -> str:
    """
    Extract plain text from PDF / DOCX / TXT bytes.
    """
    suffix = Path(filename).suffix.lower()

    try:
        if suffix == ".pdf":
            with pdfplumber.open(io.BytesIO(data)) as pdf:
                pages_text = []
                for page in pdf.pages:
                    pages_text.append(page.extract_text() or "")
                return "\n".join(pages_text)

        elif suffix in {".doc", ".docx"}:
            # python-docx works with file-like objects
            doc = Document(io.BytesIO(data))
            return "\n".join(p.text for p in doc.paragraphs)

        else:
            # Treat as plain text
            return data.decode("utf-8", errors="ignore")
    except Exception:
        # Fallback: best effort decode
        return data.decode("utf-8", errors="ignore")


# ---------- SCORING ENGINE ----------

SECTION_KEYWORDS = {
    "summary": ["summary", "objective", "profile"],
    "skills": ["skills", "technical skills", "key skills"],
    "experience": ["experience", "work history", "employment"],
    "education": ["education", "academic", "qualification"],
    "projects": ["projects", "personal projects", "academic projects"],
}

ACTION_VERBS = [
    "developed",
    "designed",
    "implemented",
    "created",
    "led",
    "managed",
    "built",
    "improved",
    "optimized",
    "automated",
    "analyzed",
    "collaborated",
]

COMMON_TECH_SKILLS = [
    "java",
    "spring",
    "spring boot",
    "python",
    "django",
    "fastapi",
    "javascript",
    "typescript",
    "react",
    "angular",
    "node",
    "node.js",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "docker",
    "kubernetes",
    "git",
]


def score_structure(text: str) -> Tuple[float, List[str], List[str]]:
    text_lower = text.lower()
    found_sections = []
    missing_sections = []

    for section_name, keywords in SECTION_KEYWORDS.items():
        if any(k in text_lower for k in keywords):
            found_sections.append(section_name)
        else:
            missing_sections.append(section_name)

    # Simple scoring: how many sections present / total
    total_sections = len(SECTION_KEYWORDS)
    present = len(found_sections)
    structure_score = (present / total_sections) * 20.0  # weight 20

    strengths = []
    suggestions = []

    if present >= 3:
        strengths.append(f"Has good structure: sections found - {', '.join(found_sections)}.")
    else:
        suggestions.append(
            "Resume structure is weak. Add clear sections like Summary, Skills, Experience, Education, Projects."
        )

    if missing_sections:
        suggestions.append(
            "Missing sections: " + ", ".join(missing_sections) + "."
        )

    return structure_score, strengths, suggestions


def score_skill_match(text: str) -> Tuple[float, List[str], List[str]]:
    text_lower = text.lower()
    matched = [skill for skill in COMMON_TECH_SKILLS if skill in text_lower]
    total_skills = len(COMMON_TECH_SKILLS)

    ratio = len(matched) / total_skills if total_skills > 0 else 0
    skill_score = ratio * 30.0  # weight 30

    strengths = []
    suggestions = []

    if matched:
        strengths.append("Good technical skills mentioned: " + ", ".join(matched) + ".")
    else:
        suggestions.append(
            "No common technical skills detected. Add a Skills section listing languages, frameworks, tools."
        )

    if "github" not in text_lower and "gitlab" not in text_lower:
        suggestions.append("Consider adding a GitHub/GitLab link to show your projects.")

    if "linkedin.com" not in text_lower:
        suggestions.append("Consider adding your LinkedIn profile link.")

    return skill_score, strengths, suggestions


def score_experience(text: str) -> Tuple[float, List[str], List[str]]:
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    lower_lines = [l.lower() for l in lines]

    bullet_like = [l for l in lower_lines if l.startswith(("-", "•", "*"))]
    action_verb_count = 0
    for line in lower_lines:
        if any(line.startswith(v + " ") or f" {v} " in line for v in ACTION_VERBS):
            action_verb_count += 1

    # crude year detection: anything like 2019, 2020…
    years = re.findall(r"\b(20[01][0-9]|202[0-9]|201[0-9])\b", text)

    # crude scoring:
    base = 10.0
    if bullet_like:
        base += 5.0
    if action_verb_count >= 3:
        base += 5.0
    if len(years) >= 2:
        base += 5.0

    # cap at 25 (weight)
    exp_score = min(base, 25.0)

    strengths = []
    suggestions = []

    if bullet_like:
        strengths.append("Uses bullet points in experience, which is good.")
    else:
        suggestions.append("Use bullet points for experience to make it easy to scan.")

    if action_verb_count >= 3:
        strengths.append("Uses strong action verbs in experience descriptions.")
    else:
        suggestions.append(
            "Start bullet points with action verbs (Developed, Implemented, Designed, etc.)."
        )

    if not years:
        suggestions.append("Mention time period (months/years) for each role or project.")

    return exp_score, strengths, suggestions


def score_language(text: str) -> Tuple[float, List[str], List[str]]:
    # Very basic heuristic:
    # - If text length is reasonable and not full of ALL CAPS, give a decent score.
    # - You can later plug in grammar checker here.
    length = len(text)
    caps_ratio = sum(1 for c in text if c.isupper()) / length if length > 0 else 0

    language_score = 12.0  # base out of 15
    if caps_ratio > 0.4:
        language_score -= 4.0

    language_score = max(0.0, min(language_score, 15.0))

    strengths = []
    suggestions = []

    if language_score >= 12.0:
        strengths.append("Language looks generally readable.")
    else:
        suggestions.append("Avoid too much ALL CAPS; keep formatting clean and consistent.")

    suggestions.append(
        "Run a spell-check to fix any grammar/spelling mistakes (e.g. using Word or Grammarly)."
    )

    return language_score, strengths, suggestions


def score_ats_friendliness(text: str) -> Tuple[float, List[str], List[str]]:
    # Since we lose original layout, we just check for some risky patterns.
    ats_score = 8.0  # base out of 10
    strengths = []
    suggestions = []

    if len(text) > 10000:
        ats_score -= 3.0
        suggestions.append("Resume seems very long. Keep it within 1–2 pages for most roles.")

    if "table" in text.lower():
        ats_score -= 2.0
        suggestions.append("Avoid heavy tables; ATS systems might not read them correctly.")

    ats_score = max(0.0, min(ats_score, 10.0))

    if ats_score >= 8.0:
        strengths.append("Likely ATS-friendly (simple text-based format).")

    return ats_score, strengths, suggestions


def analyze_resume_text(filename: str, text: str) -> ResumeResult:
    """
    Combine all scoring functions and build final ResumeResult.
    """
    s_score, s_str, s_sugg = score_structure(text)
    k_score, k_str, k_sugg = score_skill_match(text)
    e_score, e_str, e_sugg = score_experience(text)
    l_score, l_str, l_sugg = score_language(text)
    a_score, a_str, a_sugg = score_ats_friendliness(text)

    total_score = s_score + k_score + e_score + l_score + a_score
    total_score = round(total_score, 1)

    strengths = s_str + k_str + e_str + l_str + a_str
    suggestions = s_sugg + k_sugg + e_sugg + l_sugg + a_sugg

    # Optional: only keep top 8 suggestions
    suggestions = suggestions[:8]

    breakdown = ScoreBreakdown(
        structure=round(s_score, 1),
        skillMatch=round(k_score, 1),
        experience=round(e_score, 1),
        language=round(l_score, 1),
        ats=round(a_score, 1),
    )

    return ResumeResult(
        id=str(uuid.uuid4()),
        fileName=filename,
        score=total_score,
        breakdown=breakdown,
        strengths=strengths,
        suggestions=suggestions,
    )



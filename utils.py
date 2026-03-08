
import spacy
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import SKILLS_DB

nlp = spacy.load("en_core_web_sm")


def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text


def clean_text(text):
    doc = nlp(text.lower())
    tokens = [
        token.text for token in doc
        if not token.is_stop and not token.is_punct
    ]
    return " ".join(tokens)


def extract_skills(text):
    found_skills = []
    text = text.lower()

    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))


def calculate_similarity(resume_text, job_description):

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, job_description])

    similarity = cosine_similarity(vectors[0:1], vectors[1:2])

    score = round(similarity[0][0] * 100, 2)
    return score
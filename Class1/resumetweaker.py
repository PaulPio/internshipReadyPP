# Import statements
from io import BytesIO
import pdfplumber
import re
import ssl
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import gradio as gr

# Exception handling
try:
    _create_unverified_https_context = ssl._create_unverified_context
    ssl._create_default_https_context = _create_unverified_https_context
except AttributeError:
    pass

# Download NLTK data
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)


# Practice code here
# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()

def extract_text_from_pdf(pdf_file):
    try:
        with pdfplumber.open(pdf_file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text

    except Exception as e:
        return f"Error extracting text from PDF: {str(e)}"

def preprocess_text(text: str):
    if not text or not text.strip():
        return ""
    try:
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', '', text)
        tokens = word_tokenize(text)
        stop_words = set(stopwords.words('english')) - {'not', 'no'}
        tokens = [lemmatizer.lemmatize(word) for word in tokens if word and word not in stop_words]
        return ' '.join(tokens)
    except LookupError as e:
        return f"Error preprocessing text: Missing NLTK resource - {str(e)}"
    except Exception as e:
        return f"Error preprocessing text: {str(e)}"

def calculate_cosine_similarity(resume_text: str, job_description: str):
    if isinstance(resume_text, str) and "Error" in resume_text:
        return {"error": resume_text}
    if isinstance(job_description, str) and "Error" in job_description:
        return {"error": job_description}
    processed_job = preprocess_text(job_description)
    processed_resume = preprocess_text(resume_text)
    if not processed_job or not processed_resume:
        return {"error": "Empty text after preprocessing."}
    vectorizer = TfidfVectorizer(stop_words='english')
    try:
        tfidf_matrix = vectorizer.fit_transform([processed_resume, processed_job])
        return cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    except Exception as e:
        return f"Error calculating similarity: {str(e)}"


# Given code
def get_missing_keywords(resume_text: str, job_description: str):
    if isinstance(resume_text, str) and "Error" in resume_text:
        return [resume_text]
    if isinstance(job_description, str) and "Error" in job_description:
        return [job_description]
    job_words = set(preprocess_text(job_description).split())
    resume_words = set(preprocess_text(resume_text).split())
    return list(job_words - resume_words)[:10]

def analyze_resume_and_job(resume_file, job_description, job_title="", company_name=""):
    if not resume_file:
        return {"error": "No resume file uploaded."}
    if not job_description.strip():
        return {"error": "Job description is required."}
    if not resume_file.name.lower().endswith('.pdf'):
        return {"error": "Resume must be a PDF."}

    try:
        resume_text = extract_text_from_pdf(resume_file)
        if not resume_text.strip():
            return {"error": "Resume PDF has no text."}
        if isinstance(resume_text, str) and "Error" in resume_text:
            return {"error": resume_text}

        processed_resume = preprocess_text(resume_text)
        if isinstance(processed_resume, str) and "Error" in processed_resume:
            return {"error": processed_resume}

        similarity_score = calculate_cosine_similarity(resume_text, job_description)
        if isinstance(similarity_score, dict) and "error" in similarity_score:
            return similarity_score

        missing_keywords = get_missing_keywords(resume_text, job_description)
        if isinstance(missing_keywords, list) and any("Error" in kw for kw in missing_keywords):
            return {"error": missing_keywords[0]}

        match_level = (
            "Excellent Match" if similarity_score >= 0.8 else
            "Good Match" if similarity_score >= 0.6 else
            "Fair Match" if similarity_score >= 0.4 else
            "Poor Match"
        )
        suggestion = {
            "Excellent Match": "Your resume is a strong match! Review and submit.",
            "Good Match": "Good match! Consider adding some missing keywords to improve.",
            "Fair Match": "Decent match. Incorporate more keywords and tailor your experience.",
            "Poor Match": "Significant differences. Rework your resume based on the job description."
        }[match_level]

        return {
            "similarity_score": similarity_score,
            "similarity_percentage": f"{similarity_score:.1%}",
            "match_level": match_level,
            "suggestion": suggestion,
            "missing_keywords": missing_keywords,
            "job_title": job_title,
            "company_name": company_name
        }

    except Exception as e:
        return {"error": f"Analysis failed: {str(e)}"}

# Create Gradio interface

with gr.Blocks(title="Resume Analyzer") as iface:
    gr.Markdown("# Resume Analyzer")
    gr.Markdown("Upload your resume (PDF) and paste the job description to get an analysis.")

    with gr.Row():
        resume_input = gr.File(label="Upload Resume (PDF)", file_types=[".pdf"])
        job_description_input = gr.Textbox(label="Job Description", placeholder="Enter job description here...")

    with gr.Row():
        job_title_input = gr.Textbox(label="Job Title (Optional)", placeholder="Enter job title...")
        company_name_input = gr.Textbox(label="Company Name (Optional)", placeholder="Enter company name...")

    analyze_button = gr.Button("Analyze Resume")
    output = gr.JSON(label="Analysis Results")

    analyze_button.click(
        fn=analyze_resume_and_job,
        inputs=[resume_input, job_description_input, job_title_input, company_name_input],
        outputs=output
    )


# Launch the Gradio interface
iface.launch(debug=True)
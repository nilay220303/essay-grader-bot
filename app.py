import streamlit as st
from ollama import Client
import PyPDF2
import os

# --- Ollama Client ---
OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY")
if not OLLAMA_API_KEY:
    raise ValueError("Please set the OLLAMA_API_KEY environment variable")
    
client = Client(host="https://ollama.com",headers={"Authorization": OLLAMA_API_KEY})

# --- Streamlit UI ---
st.set_page_config(page_title="Essay Grader Bot", layout="wide")
st.title("📚 AI Essay Grader Bot")
st.write("Upload or paste your essay and get a professional, world-class AI grading preview.")

# --- Input ---
input_method = st.radio("Choose input method:", ["Paste Text", "Upload TXT/MD", "Upload PDF"])
essay_text = ""
uploaded_file_name = ""

if input_method == "Paste Text":
    essay_text = st.text_area("✍️ Paste your essay here:", height=300)
    uploaded_file_name = "Pasted Text"
    
elif input_method == "Upload TXT/MD":
    uploaded_file = st.file_uploader("📂 Upload essay file (.txt, .md)", type=["txt", "md"])
    if uploaded_file:
        essay_text = uploaded_file.read().decode("utf-8")
        uploaded_file_name = uploaded_file.name
        
elif input_method == "Upload PDF":
    pdf_file = st.file_uploader("📂 Upload essay file (.pdf)", type=["pdf"])
    if pdf_file:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        essay_text = "\n".join([page.extract_text() for page in pdf_reader.pages])
        
        uploaded_file_name = pdf_file.name

# --- Raw File Preview ---
if essay_text.strip():
    st.markdown("### 📄 File Preview")
    if input_method == "Upload PDF":
        st.pdf(pdf_file)
    else:
        st.text_area(f"Preview: {uploaded_file_name}", essay_text, height=300, disabled=True)

# --- Feedback depth ---
feedback_depth = st.radio("Select feedback depth:", ["Brief", "Detailed"])

# --- AI Grading ---
if st.button("🎯 Grade My Essay"):
    if not essay_text.strip():
        st.error("Please provide an essay to grade.")
    else:
        with st.spinner("Grading your essay... ⏳"):
            # --- Prompt ---
            system_prompt = (
                "You are a world-class essay grading assistant and academic editor.\n"
                "Evaluate the provided essay below. Generate a professional report with:\n"
                "- Final overall score (0–100)\n"
                "- Scores breakdown for Structure & Organization, Grammar & Syntax, Vocabulary & Expression, Creativity & Originality, Relevance to Topic\n"
                "- Strengths (3–5 key points with examples)\n"
                "- Weaknesses (3–5 key points with examples)\n"
                "- Suggestions for improvement (actionable advice and example rephrasing)\n"
                "- Include readability metrics and any relevant comments\n"
                "Output should be in clean Markdown with tables, headings, and bullet points.\n"
            )
            if feedback_depth == "Brief":
                system_prompt += "Keep feedback concise and to the point."
            else:
                system_prompt += "Provide detailed feedback with examples and explanations."

            user_message = f"Essay File: {uploaded_file_name}\n\nEssay Content:\n{essay_text}"

            response = client.chat(
                model="gpt-oss:120b-cloud",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ]
            )

            feedback = response["message"]["content"]

            # --- Streamlit preview only ---
            st.markdown("### 📝 AI Feedback Report")
            st.markdown(feedback, unsafe_allow_html=True)

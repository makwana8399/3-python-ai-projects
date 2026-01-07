import streamlit as st
import PyPDF2
import io
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

with st.sidebar:
    st.title("Brief Overview 💻")
    st.markdown(
        """
        **AI-powered resume review tool**  
        Get professional feedback to improve:
        - Resume clarity
        - Skills & experience
        - Job-role relevance
        """
    )
    st.markdown("---")
    st.markdown("👨‍💻 *Python AI Internship Project*")


st.markdown(
    """
    <h1 style='text-align:center;'>AI Resume Analyzer</h1>
    <p style='text-align:center; font-size:18px;'>
    Upload your resume and receive detailed, actionable feedback instantly 🚀
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader(
        "📤 Upload Resume",
        type=["pdf", "txt"],
        help="Supported formats: PDF, TXT"
    )

with col2:
    job_role = st.text_input(
        "🎯 Target Job Role (optional)",
        placeholder="e.g. Data Analyst, Software Engineer"
    )

analyze = st.button("🔍 Analyze Resume", use_container_width=True)

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_file(file):
    if file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(file.read()))
    return file.read().decode("utf-8")

if analyze:
    if not uploaded_file:
        st.warning("⚠️ Please upload a resume first.")
        st.stop()

    with st.spinner("Analyzing resume... Please wait ⏳"):
        try:
            resume_text = extract_text_from_file(uploaded_file)

            if not resume_text.strip():
                st.error("❌ The uploaded file is empty or unreadable.")
                st.stop()

            prompt = f"""
            Analyze the following resume and provide professional feedback.

            Focus on:
            1. Overall clarity & impact
            2. Skills presentation
            3. Experience descriptions
            4. Improvements for {job_role if job_role else 'general job applications'}

            Resume Content:
            {resume_text}

            Provide structured feedback with bullet points and suggestions.
            """

            client = OpenAI(api_key=OPENAI_API_KEY)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert HR professional and resume reviewer."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=1000
            )

            st.success("✅ Analysis Completed")

            st.markdown("## 📊 Resume Feedback")
            st.markdown(
                f"""
                <div style='background-color:#12131C; padding:20px; border-radius:10px;'>
                {response.choices[0].message.content}
                </div>
                """,
                unsafe_allow_html=True
            )

        except Exception as e:
            st.error(f"❌ Error occurred: {str(e)}")

st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Built using Streamlit & OpenAI • Internship Project</p>",
    unsafe_allow_html=True
)
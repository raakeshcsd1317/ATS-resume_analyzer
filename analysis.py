import os
from dotenv  import load_dotenv
load_dotenv()

import streamlit as st
import google.generativeai as genai

key=os.getenv('GOOGLE_API_KEY')

from pdf import extract_text# method in pdf.py file

genai.configure(api_key=key)
model = genai.GenerativeModel('gemini-2.5-flash-lite')
def analyze_resume(pdf_doc, job_des):
    if pdf_doc is None:
        st.error("⚠️ Please upload a PDF resume.")
        return

    pdf_text = extract_text(pdf_doc)
    st.success("✅ Text Extracted Successfully")

    prompt = f"""
    You are an ATS Resume Analyzer.

    Analyze the following resume and job description.

    ### Resume:
    {pdf_text}

    ### Job Description:
    {job_des}

    ### Provide:
    1. ATS Score (0–100)
    2. Match Probability (0–1)
    3. Key Improvements (bullet points, max 5)
    4. Missing Skills
    5. Overall Rating (Very Good / Good / Moderate / Needs Improvement)
    6. SWOT Analysis (bullet points)

    Keep answers clean, structured, and concise.
    DO NOT generate random numbers or irrelevant data.
    """

    response = model.generate_content(prompt)

    st.markdown("## 📊 Analysis Results")
    st.write(response.text)

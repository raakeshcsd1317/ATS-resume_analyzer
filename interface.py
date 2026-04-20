import streamlit as st
from analysis import analyze_resume

# Page config
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🧠",
    layout="centered"
)

# Custom styling (adds color + polish)
st.markdown("""
    <style>
        .main {
            background-color: #0e1117;
        }
        h1, h2, h3 {
            text-align: center;
        }
        .stButton>button {
            background-color: #6C63FF;
            color: white;
            border-radius: 10px;
            height: 3em;
            width: 100%;
            font-size: 16px;
        }
        .stTextArea textarea {
            border-radius: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# Title section
st.title("🧠✨ AI Resume Analyzer")
st.markdown("### 🚀 Boost Your Resume with Smart AI Insights")

st.markdown("""
💡 **What this tool does:**
- 📊 Gives you an **ATS Score**
- 🎯 Calculates **Match Probability**
- 🧩 Analyzes **Skill Match**
- ⚖️ Provides a **SWOT Analysis**

---
""")

# Sidebar
st.sidebar.title("📂 Upload Section")
st.sidebar.markdown("### 📄 Upload Your Resume")
pdf_doc = st.sidebar.file_uploader("Drag & drop or click to upload", type=['pdf'])

if pdf_doc:
    st.sidebar.success(f"✅ Uploaded: {pdf_doc.name}")

st.sidebar.markdown("---")
st.sidebar.markdown("👨‍💻 **Designed by Raakesh** 🌞")
st.sidebar.markdown("🔗 [GitHub Repo](https://github.com/raakeshcsd1317/ATS-resume_analyzer.git)")

# Job description input
st.markdown("### 📝 Paste Job Description")
job_des = st.text_area(
    "📌 Copy & paste the Job Description below:",
    max_chars=10000,
    height=200
)

# Button
submit = st.button("🔍 Analyze Resume")

# Validation + processing
if submit:
    if pdf_doc is None:
        st.error("⚠️ Please upload your resume (PDF).")
    elif not job_des.strip():
        st.error("⚠️ Please paste the job description.")
    else:
        with st.spinner("🤖 AI is analyzing your resume... please wait ⏳"):
            analyze_resume(pdf_doc, job_des)
        
        st.success(" Analysis Complete ✅  ")
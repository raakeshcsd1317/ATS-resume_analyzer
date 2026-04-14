import streamlit as st

from analysis import analyze_resume

st.set_page_config('Resume Analyzer',page_icon='🛠️')

st.title(':violet[RESUME ANALYZER USING AI]🕵')

st.header(':red[AI powered Resume Analyzer  with given JD using AI]🤖🧠🇦🇮👾')

st.subheader(''' this page helps you to compare the  resume and the given job  desc  and provide ATS score,probability,Skillmatch,Swot analysis''')

st.sidebar.subheader('Drop your resume here ╰┈➤')

pdf_doc=st.sidebar.file_uploader('click here',type=['pdf'])

st.sidebar.markdown('Designed by raakesh🌞')

st.sidebar.markdown('Git Hub:https://github.com/raakeshcsd1317/ATS-resume_analyzer.git')

job_des=st.text_area('Copy and paste the JD here📲',max_chars=10000)

submit=st.button('Get Results ╋')

if submit:
    with st.spinner('Loading...'):
        analyze_resume(pdf_doc, job_des)
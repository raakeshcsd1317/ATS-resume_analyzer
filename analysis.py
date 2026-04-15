import os
from dotenv  import load_dotenv
load_dotenv()

import streamlit as st
import google.generativeai as genai

key=os.getenv('GOOGLE_API_KEY')

from pdf import extract_text# method in pdf.py file

genai.configure(api_key=key)
model = genai.GenerativeModel('gemini-2.5-flash-lite')
def analyze_resume(pdf_doc,job_des):
    if pdf_doc is not None:
        pdf_text=extract_text(pdf_doc)
        st.write(f'Text Extracted Sucessfully✅')
        
    else:
        st.warning('Error !! Drop the file in PDF format ⬇')
        
    ats_score = model.generate_content(f''' Compare the given pdf{pdf_text} and given job description {job_des}
                                       and provide ATS score on the scale of 0 to 100
                                       Generate the results in bullet points(maximum 5 points)''')
                                       
    probablity = model.generate_content(f''' Compare the given pdf{pdf_text} and given job description {job_des}
                                       and provide the probablity on the scale of 0 to 1 to get shortlisted''')
                        
    improvement = model.generate_content(f''' Compare the given pdf{pdf_text} and given job description {job_des}
                                       and tell what can improved on the {pdf_text}  to get shortlisted
                                       Generate the results in bullet points(maximum 5 points)''')
    
    skills  = model.generate_content(f''' Compare the given pdf{pdf_text} and given job description {job_des}
                                     and explain the skills that can be added to {pdf_text} to make the resume more impressive''')
    
    about_resume = model.generate_content(f''' Compare the given pdf{pdf_text} and given job description {job_des}
                                       and Provide whether the {pdf_text} is 'Very-good', 'good', 'moderate' and 'Should be improved' when comparing the job description ''')   
    
    swot = model.generate_content(f''' Compare the given pdf{pdf_text} and given job description {job_des}
                                  and perform SWOT analysis on it
                                  Generate the results in bullet points(maximum 5 points)''')
    
    return{st.write(ats_score.text),
           st.write(probablity.text),
           st.write(improvement.text),
           st.write(skills.text),
           st.write(about_resume.text),
           st.write(swot.text)}

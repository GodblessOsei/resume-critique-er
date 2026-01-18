import streamlit as st
import PyPDF2
import io
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Resume Critiquer", page_icon= "📄", layout="centered")

st.title("AI Resume Critiquer")
st.markdown("Upload your resume and get AI-powered feedback tailored to your needs!")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

uploaded_file = st.file_uploader("Upload your resume (PDF OR TXT)", type = ["pdf", "txt"])
job_role = st.text_input("Enter the job role you're targetting")
# Test bud for whether a file has been uploaded

analyze = st.button("Analyze Resume") # if button is clicked analyze == True (resume was uploaded)

# This function takes byte stream of PDF and extracts text
def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text
# Extract text based on file type
# ByteIO convert uploaded file to a byte stream, which PyPDF2 can read
def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8") # Directly decode text files
 

if analyze and uploaded_file:
    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("File does not have any content...")
            st.stop()
        
        # Over here we are not  creating an agent, so we directly call the ``chat completion endpoint`` with our prompt

        prompt = f""" Please analyze this resume and provide constructive feedback.
        Focus on the following aspects:
        1. Content clarity and impact
        2. Skills presentation
        3. Experience descriptions
        4. Specific improvements for {job_role if job_role else 'general job applications'}

        Resume content:
        {file_content}

        Please provide your analysis in a clear, structured format with specific recommendations.
        """
        # Initialize OpenAI client
        client = OpenAI(api_key=OPENAI_API_KEY)

        response = client.chat.completions.create(
            model= "gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert career coach and resume reviewer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000,
        )
        st.markdown("### Analysis Results")
        st.markdown(response.choices[0].message.content) # use the first choice response content
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
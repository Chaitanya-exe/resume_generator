import streamlit as st
from query_parser.engine import StructuredOutput
import json
import requests

parser = StructuredOutput()

def extract_data(file):
    try:
        info = parser.json_output(file)
        json_info = json.loads(info)
        print(json_info)
        return json_info
    except Exception as e:
        import traceback
        print(traceback.print_exc())
        print(f"error occured while parsing: {e}")

def request_resume(info):
    response = requests.post("http://localhost:8000/generate", json=info)
    response.raise_for_status()
    return json.loads(response).message

st.set_page_config(page_title="Resume Enhancer", layout="centered")

st.title("📄 Resume Enhancer")
st.write("Upload your resume and let AI enhance it for you.")

uploaded_file = st.file_uploader("Upload resume", type=["pdf"])

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")
    
    file = uploaded_file.getvalue()

    info = extract_data(file)
    if info is None:
        st.error("unable to extract data")
    else:
        st.session_state["result"] = request_resume(info)

    st.switch_page("./pages/1_result_page.py")


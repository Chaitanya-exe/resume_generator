import streamlit as st

st.set_page_config(page_title="result_page", layout="centered")

st.title("Results Page")
st.write("This is a results page")

result = st.session_state.result

st.write(result)
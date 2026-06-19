import streamlit as st
from agents.agent import run_agent

st.set_page_config(
    page_title="Multi Tool AI Agent",
    layout="wide"
)

st.title("🤖 Multi Tool AI Agent")

user_input = st.text_input(
    "Enter Query"
)

if st.button("Run"):

    response = run_agent(user_input)

    st.write(response)
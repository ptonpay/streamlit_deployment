import os
from langchain_openai import ChatOpenAI
import streamlit as st
from langchain_core.globals import set_debug

set_debug(True)

st.title("As anything with OpenAI")

with st.sidebar:
    st.title("provide key")
    openai_api_key = st.text_input("Enter OpenAI API Key", type="password")

if not openai_api_key:
    st.info("No OpenAI API key provided")
    st.stop()

llm = ChatOpenAI(api_key=openai_api_key, model="gpt-4o", temperature=0)

question = st.text_input("What's your question?")

if question:
    response = llm.invoke(question)
    st.write( response.content )

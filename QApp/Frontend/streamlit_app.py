import streamlit as st
import sys
import os

sys.path.insert(0, 'workspace/MLOPs-Docker-app2')
from QApp.Backend.qa_service import answer_question
st.title("QApp - Simple Docker Demo")
question = st.text_input("Ask a question")
 
if st.button("Ask") and question.strip():
    st.success(answer_question(question))

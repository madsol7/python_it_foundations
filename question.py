# ================================================================
# IMPORTS
# ================================================================
import streamlit as st 
import os 
# ================================================================
# 
# ================================================================

with st.form("my_form"):
    name = st.text_input("First name")
    age = st.number_input("How old are you?", 0, 99)
    choice = st.radio("What is your favourite operating system", ["Linux", "Windows"])
    submitted = st.form_submit_button("Submit your answers")
    if submitted:
        st.write(f"Name: {name}, Age: {age}, OS: {choice}")
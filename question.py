# ================================================================
# IMPORTS
# ================================================================
import streamlit as st 
import os 
# ================================================================
# 
# ================================================================

st.title("Computer Information Questionaire")
st.write("Please complete the questionaire below")
with st.form("my_form"):
    name = st.text_input("First name")
    age = st.number_input("How old are you?", 0, 99)
    choice = st.radio("What is your favourite operating system", ["Linux", "Windows"])
    submitted = st.form_submit_button("Submit your answers")
    if submitted:
        st.subheader("Your Results")
        st.write(f"Name: {name}")
        st.write(f"Age: {age}")
        st.write(f"Operating System:{choice}")
#notes: name = mads is a variable - stores information
#string "windows" - stores text
#interger age=24 - stores a whole number
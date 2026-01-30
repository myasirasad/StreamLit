import streamlit as st
import pandas as pd
import numpy as np

st.title("Python Basics Quiz")

name = st.text_input("Enter your name:")

if name:
    st.write(f"Welcome, {name}! Let's start the quiz")
    q1 = st.radio(
        '1: Which of the following is an invalid variable name in Python?',
        ("_integer",'2_integer','integer_2','VarName'),
        index=None
    )

    q2 = st.radio(
        '2: Why use loops?',
        ("To make decisions","To avoid writing the same code repeatedly","To create functions","To store data"),
        index=None
    )

    q3 = st.radio(
        '3: What is string concatenation?',
        ("Removing characters","Joining two or more strings together"," Changing case","Finding a character"),
        index=None
    )
    q4 = st.radio(
        '4: What is the purpose of the __init__ method in a Python class?',
        ("It deletes the object when it's no longer needed","It initializes the object's attributes when an instance is created"," It imports modules into the class","It defines the class name"),
        index = None
    )
    
    show = st.checkbox("Show correct answers after submission?")
    submit = st.button("Submit Quiz")

    if submit:

        score = 0 
        if q1 == "2_integer":
            score += 1

        if q2 == "To avoid writing the same code repeatedly":
            score += 1

        if q3 == "Joining two or more strings together":
            score+=1

        if q4 == "It initializes the object's attributes when an instance is created":
            score+=1

        st.subheader(f"Hello {name}")
        st.markdown(f"Score: {score}/4")

        percentage = int((score/4)*100)
        st.markdown(f"Your Score Percentage: {percentage}%")
        st.progress(score/4)
        
        if percentage>=50:
            st.markdown("Remarks : PASS")
        else:
            st.markdown("Remarks : FAIL")

        if show:
            st.success("Correct Answers")
            st.write("Q1: 2_integer")
            st.write("Q2: To avoid writing the same code repeatedly")
            st.write("Q3: Joining two or more strings together")
            st.write("Q4: It initializes the object's attributes when an instance is create")
        
        st.markdown(f"Thank you for participating, {name}!")
    
else:        
    st.warning("Please enter your name to start the quiz!")

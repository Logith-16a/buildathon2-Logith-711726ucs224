import streamlit as st
st.title("🐷BMI CALCULATOR")
st.write("find your BMI 🚀")
name = st.text_input("your name😈")
col1,col2=st.columns(2)
height=col1.number_input("your height in cm")
weight=col2.number_input("your weight in kg")
if st.button("check my BMI👁️"):
    bmi=weight/(height/100)**2
    st.write(f"{name},your bmi is🌟{bmi:.1f} ")



























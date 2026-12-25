import streamlit as st
st.title("streamlit Text Input :")

name=st.text_input("Enter Your Name: ")

#creating a slider 
age=st.slider("select Your age: ",0,100,20)
language=["C++","Python","Javascript","Ruby","scala","Rust"]
choice=st.selectbox("Choose Your Preferred Language : ",language)

uploaded_file=st.file_uploader("choose a CSV File:",type="csv")

if name:
    st.write("Hello",name)
    
    st.write(f"{name} Your Age is {age}")
    st.write(f"{name} Your Preference of Langugage is Saved as {choice}")
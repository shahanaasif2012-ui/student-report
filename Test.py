import streamlit as st

st.title("STUDENT REPORT PROGRAM")
name = st.text_input("Enter your name")
marks = st.text_input("Enter your marks")
if st.button ("Submit"):
    with open("studentf.txt","a") as file:
        file.write(f"Name{name},marks{marks}\n")
        st.success("data saved successfully!")
if st.button("View student report"):
    with open("studentf.txt","r") as file:
        try:
            st.write(file.read())
        except:
            st.warning("Data not saved properly!")
       


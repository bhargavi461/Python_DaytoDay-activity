import streamlit as st
# 2.Add a title name
st.title("My first Streamlit app created by Bhargavi")

# add some text
st.write("welcome to Full stack agentic ai and generative ai")

# Create an interactive slider
st.header("select a number")
number=st.slider("pick a number",0,10,5) #min ,max,default

st.subheader("result")
squared_number=number*number
st.write(f"the square of **{number}** is **{squared_number}**.")
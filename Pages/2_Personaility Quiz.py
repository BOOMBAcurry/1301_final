import streamlit as st
import random

#  Page config
st.set_page_config(page_title="Personality Quiz🎉", page_icon="🎨", layout="centered")

#  Title with styling 
st.markdown("<h1 style='text-align: center; color: #FF5733;'>Personaility Quiz 🎉</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Test your personality with this fun quiz!</p>", unsafe_allow_html=True)
st.write("---")

#  Question 1 (NEw: RADIO)
with st.container():
    st.markdown("### 🎨 Question 1: Pick a color")
    col1, col2 = st.columns(2)
    with col1:
        q1 = st.radio("", ["Red 🔴", "Blue 🔵", "Green 🟢", "Yellow 🟡"])
    with col2:
        st.image("WebDevLab01/WebDevLab01/Images/colorchart.png", width=200)

st.write("---")

#  Question 2 (NEW: MULTISELECT)
with st.container():
    st.markdown("### 🍕 Question 2: Which foods do you like?")
    col1, col2 = st.columns(2)
    with col1:
        q2 = st.multiselect("", ["Pizza 🍕", "Sushi 🍣", "Burgers 🍔", "Pasta 🍝"])
    with col2:
        st.image("WebDevLab01/WebDevLab01/Images/Food.png", width=200)

st.write("---")

#  Question 3 (NEW: SLIDER)
st.markdown("### 💻 Question 3: How much do you like coding?")
q3 = st.slider("", 0, 10, 5)
st.image("WebDevLab01/WebDevLab01/Images/Coding.png", width=250)
st.write("---")

#  Question 4 
st.markdown("### 🛌 Question 4: Hours of sleep")
q4 = st.number_input("", min_value=0, max_value=12)

#  Question 5 
st.markdown("### 🌟 Question 5: Dream job")
q5 = st.text_input("")

st.write("---")

#  Button and results 
if st.button("Get My Result!"):
    score = q3 + len(q2) + random.randint(0, 5)
    
    st.markdown("<h2 style='text-align: center; color: #33C3FF;'>Your Result</h2>", unsafe_allow_html=True)
    
    if score < 10:
        st.success("😌 You are a Calm Thinker!")
    elif score < 15:
        st.success("🌍 You are an Adventurer!")
    else:
        st.success("💡 You are a Creative Genius!")
    
    if q5:
        st.info(f"✨ Dream Job: {q5}")

import streamlit as st

# Title
st.title("🌐 Web Development Lab 01")
st.subheader("🚀 Multi-Page Streamlit App")

# Header section
st.header("📘 CS 1301 - Section E")
st.subheader("👨‍🎓 Jacob Badlu")

st.write("---")

# Introduction
st.info("Welcome to my Streamlit Web Development Lab01 app! 🎉\n\n"
        "Use the sidebar on the left to navigate between pages.")

# Quick Description for Pages
st.header("📂 Pages in This App")

col1 = st.columns(1)[0]

with col1:
    st.markdown("### 📑 **Portfolio**")
    st.success("Showcases my Education, Professional Experience, Projects, and Skills.")

    st.markdown("### 🎭 **Personality Quiz**")
    st.success("A fun BuzzFeed-style quiz that gives a personality result based on your answers.")



st.write("---")



# Footer / closing note
st.write("✨ Thanks for visiting my multi-page app! Navigate using the sidebar to explore each page.")



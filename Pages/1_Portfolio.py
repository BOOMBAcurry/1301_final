

import streamlit as st
import pandas as pd
import info  
# assuming your data is coming from info.py

#  About Me 
def about_me():
    st.header("👨‍💻 About Me")
    col1, col2 = st.columns([1, 3])
    with col1:
        st.image(info.profile_picture, width=180)
    with col2:
        st.markdown(f"**{info.about_me}**")
        st.info("✨ Passionate about coding, problem-solving, and continuous learning!")
    st.write("---")
about_me()


def link_sec():
    st.sidebar.header("🔗 Connect with Me")
    st.sidebar.markdown("**LinkedIn:**")
    linkedin_link =  f'<a href="{info.my_linkedin_url}" target="_blank"><img src="{info.linkedin_image_url}" alt="LinkedIn" width="75" height="75"></a>'
    st.sidebar.markdown(linkedin_link, unsafe_allow_html=True)

    st.sidebar.markdown("**GitHub:**")
    github_link = f'<a href="{info.my_github_url}" target="_blank"><img src="{info.github_image_url}" alt="Github" width="65" height="65"></a>'
    st.sidebar.markdown(github_link,unsafe_allow_html=True)

    st.sidebar.markdown("**📧 Email Me:**")
    email_html = f'<a href="mailto:{info.my_email_address}">Email Me</a>'
    st.sidebar.markdown(email_html,unsafe_allow_html=True)
link_sec()


def education_sec(education_data, course_data):
    st.header("🎓 Education")
    st.subheader(f"🏫 **{education_data['Institution']}**")
    st.write(f"🎓 **Graduation Date:** {education_data['Graduation Date']}")
    st.write(f"📊 **GPA:** {education_data['GPA']}")
    st.write("📘 **Relevant Coursework:**")

    coursework = pd.DataFrame(course_data)
    st.dataframe(
        coursework,
        column_config={
            "code": "Course Code",
            "names": "Course Names",
            "semester_taken": "Semester Taken",
            "skills": "What I Learned"},
        hide_index=False,
    )
    st.success("💡 Gained strong foundations in programming, problem-solving, and teamwork.")
    st.write("---")
education_sec(info.education_data, info.course_data)


def exp_sec(experience_data):
    st.header("💼 Professional Experience")
    for job_title, (job_description, image) in experience_data.items():
        expander = st.expander(f"📝 {job_title}")
        expander.image(image, width=250)
        for bullet in job_description:
            expander.write(f"✅ {bullet}")
    st.write("---")
exp_sec(info.experience_data)


def project_sec(projects_data):
    st.header("🚀 Projects")
    for project_name, project_description in projects_data.items():
        expander = st.expander(f"🔧 {project_name}")
        expander.info(project_description)
    st.write("---")
project_sec(info.projects_data)


def skills_sec(programming_data, spoken_data):
    st.header("🛠 Skills")
    st.subheader("💻 Programming Languages")
    for skill, percentage in programming_data.items():
        st.write(f"{skill} {info.programming_icons.get(skill,'')}")
        st.progress(percentage)

    st.subheader("🌍 Spoken Languages")
    for spoken, proficiency in spoken_data.items():
        st.write(f"🗣 {spoken} {info.spoken_icons.get(spoken,'')}: {proficiency}")
    st.write("---")
skills_sec(info.programming_data, info.spoken_data)


def act_sec(leadership_data, activity_data):
    st.header("🤝 Activities")
    tab1, tab2 = st.tabs(["🏆 Leadership", "🌱 Community Service"])

    with tab1:
        st.subheader("Leadership")
        for title, (details, image) in leadership_data.items():
            expander = st.expander(f"👔 {title}")
            expander.image(image, width=250)
            for bullet in details:
                expander.write(f"⭐ {bullet}")

    with tab2:
        st.subheader("Community Service")
        for title, details in activity_data.items():
            expander = st.expander(f"💡 {title}")
            for bullet in details:
                expander.write(f"🌟 {bullet}")
    st.write("---")
    st.balloons()
act_sec(info.leadership_data, info.activity_data)

                           

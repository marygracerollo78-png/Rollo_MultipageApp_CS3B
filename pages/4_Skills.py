import streamlit as st
st.markdown(
    """
    <style>
    /* Gradient background */
    .stApp {
        background: linear-gradient(to right, #fbc2eb, #a6c1ee);
    }

    /* Style for buttons */
    div.stButton > button:first-child {
        background-color: #ff99cc;
        color: white;
        border-radius: 10px;
        padding: 0.6em 1.2em;
        font-weight: bold;
        transition: 0.3s;
    }
    div.stButton > button:first-child:hover {
        background-color: #ff66b2;
        transform: scale(1.05);
    }

    .card {
        background: rgba(255,255,255,0.18);
        padding: 20px;
        border-radius: 12px;
        backdrop-filter: blur(10px);
        box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)
def skills_page():
    st.set_page_config(
        page_title="Skills",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    st.title("🛠️ Skills")
    st.write("Here are some of the skills I’ve developed:")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💻 Technical Skills")
        st.markdown("""
        - Programming: Python  
        - Database: MySQL  
        - Web Development: HTML, CSS, Streamlit  
        - Data Visualization: Matplotlib  
        """)

        st.markdown("### Skill Levels")

        st.write("Programming")
        st.progress(40)

        st.write("Database")
        st.progress(50)

        st.write("Web Development")
        st.progress(70)

        st.write("Data Visualization")
        st.progress(50)

    with col2:
        st.subheader("🌟 Soft Skills")
        st.markdown("""
        - Designing & Drawing  
        - Research & Documentation  
        - Team Collaboration  
        - UI/UX Design  
        """)

        st.markdown("### Skill Levels")

        st.write("Designing & Drawing")
        st.progress(80)

        st.write("Research & Documentation")
        st.progress(60)

        st.write("Team Collaboration")
        st.progress(80)

        st.write("UI/UX Design")
        st.progress(50)

    st.markdown("---")
    st.info("✨ I continuously improve my technical and creative abilities through projects and learning.")


if __name__ == "__main__":
    skills_page()
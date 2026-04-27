import streamlit as st

def projects_page():
    st.set_page_config(
        page_title="Projects",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    st.markdown("""
    <style>
    /* Gradient background */
    .stApp {
        background: linear-gradient(135deg, #ff9a9e, #fad0c4, #fbc2eb, #a6c1ee);
        background-attachment: fixed;
        background-size: cover;
    }

    /* Custom button styling */
    div.stButton > button {
        background-color: #ff66b2;
        color: white;
        border-radius: 12px;
        padding: 0.6em 1.2em;
        font-weight: bold;
        transition: 0.3s;
        border: none;
    }

    div.stButton > button:hover {
        background-color: #ff3385;
        transform: scale(1.05);
    }

    /* Info box styling */
    .stAlert {
        border-radius: 12px;
        background-color: #ffe6f2;
        color: #333;
        font-weight: 500;
    }
    </style>
    """, unsafe_allow_html=True)

    st.title("📂 Projects")
    st.write("Here are some of the projects I’ve worked on:")

    st.subheader("📚 Mini Streamlit App")
    st.markdown("""
    - A mini app built in Streamlit that contains interactive forms  
    - Features: UI/UX design, responsive navigation, and user-friendly interface  
    - Focus: Clean UI design, modern alignment, and seamless user experience  
    """)

    st.subheader("📕 Student Portfolio Website")
    st.markdown("""
    - Built with Streamlit showcasing skills, projects, and research  
    - Includes About, Skills, Contact, and Projects pages  
    - Focus: Creative color schemes and responsive layout  
    """)

    st.subheader("🎀 Personal Website")
    st.markdown("""
    - Showcases my skills, interests, experience, and more  
    - Features: Visually appealing and easy to navigate  
    - Focus: Built entirely with HTML and CSS without JavaScript  
    """)

    st.markdown("---")

    st.info("✨ Each project reflects my growth in design and coding.")
    st.info("🌸 I love experimenting with layouts and creative color schemes.")

    if st.button("🚀 Explore More"):
        st.balloons()
        st.success("🎉 Thanks for checking out my projects! More coming soon 💖")


if __name__== "__main__":
    projects_page()
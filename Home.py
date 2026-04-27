import streamlit as st

st.set_page_config(page_title="Portfolio", layout="wide")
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
# --- Custom CSS ---
st.markdown("""
<style>
.title {
    font-size: 36px;
    font-weight: bold;
}
.subtitle {
    color: gray;
    margin-top: 10px;
}
.image-frame {
    padding: 8px;
    border-radius: 15px;
    background: linear-gradient(135deg, #4facfe, #00f2fe);
    box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
}
.image-frame img {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# --- Layout ---
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<div class="title">Hi, I\'m Grace 👋</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">BS Computer Science Student</div>', unsafe_allow_html=True)

    st.write(
        "I am passionate about coding, designing, and building interactive applications. "
        "I enjoy exploring and learning new things that help me better understand the world around me, while living a simple and peaceful life."
    )

    if st.button("📩 Contact Me"):
        st.success("Redirecting to contact section...")

with col2:
    st.image("myphoto.jpg", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")

st.success("Welcome to my portfolio 🚀")
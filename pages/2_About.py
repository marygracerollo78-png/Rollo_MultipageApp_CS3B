import streamlit as st

st.set_page_config(page_title="About Me", layout="centered")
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

st.title("💃 About Me")

st.write("""
Hello! I'm Rollo Mary Grace Sadio, a BS Computer Science student at DEBESMSCAT.
I'd like to learn coding but I'm lazy to do it but now I encourage myself, I like designing user-friendly website, and exploring research when I'm curious
for me to have answers in my questions and also for having new learnings.
""")

st.markdown("<div class='card'><h3>🎓 Education</h3><p>BS in Computer Science at CCIT Colleges</p><p>Currently 3rd year college, preparing to develop our thesis project</p></div>", unsafe_allow_html=True)

with st.expander("🎯 My Interests"):
    st.write("- Designing user-friendly websites")
    st.write("- UI/UX design with creative layouts")
    st.write("- Writing reflections")
    st.write("- Exploring Python, HTML, CSS, and Streamlit projects")

    with st.expander("🎯 Goals"):
     st.write("- Learn more in programming that uses different languages")
    st.write("- Gain more knowledge and experience so I can use for my dream job")
    st.write("- Be stable in everything and pursue my interests in life")

st.info("📍 From Bugtong, Mandaon, Masbate")
st.info("📚 Loves organizing goals")
st.info("👩 Approachable and friendly")
st.info("🎸 Loves playing guitar and singing")

hobbies = st.multiselect(
    "Select your hobbies/interest",
    ["📖 Reading", "✍️ Writing", "😴  Sleeping", "🎨 Drawing & Designing",
     "🎸 Playing guitar", "📺 Watching drama series"]
)

if hobbies:
    st.success(f"You selected: {', '.join(hobbies)}")

if st.button("✨ Click Me!"):
    st.balloons()
    st.success("Thanks for clicking! Keep shining 🌸")

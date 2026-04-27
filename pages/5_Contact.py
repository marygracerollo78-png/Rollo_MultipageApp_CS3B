import streamlit as st

st.set_page_config(page_title="Contact Me", layout="wide")
st.markdown(
    """
    <style>
    /* Gradient background */
    .stApp {
        background: linear-gradient(135deg, #ff9a9e, #fad0c4, #fbc2eb, #a6c1ee);
        background-attachment: fixed;
        background-size: cover;
    }

    /* Custom button styling */
    div.stButton > button:first-child {
        background-color: #ff66b2;
        color: white;
        border-radius: 12px;
        padding: 0.6em 1.2em;
        font-weight: bold;
        transition: 0.3s;
        border: none;
    }
    div.stButton > button:first-child:hover {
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

    /* Center content */
    .main {
        padding: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("📬 Contact Me")

st.write("""
I'd love to connect!  
Here are some ways you can reach me online:
""")

st.markdown("### 🌐 Social Media")
st.markdown("""
- 📞 [Phone](09123258310)
- 📘 [Facebook](https://www.facebook.com/share/1DJWEYHYTY/)  
- 📸 [Instagram](https://www.instagram.com/mrygrc_rll?igsh=bDV3bWFqMW5rNWw2)
- 📩 [Email](marygracerollo78@gmail.com)
""")
st.info("👩 Feel free to reach out anytime!")
st.info("🌸 I love connecting with new people and sharing ideas.")

st.markdown("### 📞 Send me a message")
with st.form("contact_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Message")
    submitted = st.form_submit_button("Send")
    if submitted:
        st.success("✅ Your message has been sent!")

        st.markdown("---")
if st.button("✨ Surprise Me!"):
    st.balloons()
    st.success("🎉 Thanks for visiting my page! Stay awesome 💖")

st.markdown("---")

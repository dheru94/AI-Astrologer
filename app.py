import streamlit as st
from datetime import datetime
import random
import requests
import datetime
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# Get your key
api_key = os.getenv("GROQ_API_KEY")

# =====================
# Load Lottie Animation
# =====================
def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_zodiac = load_lottieurl("https://assets9.lottiefiles.com/packages/lf20_cy3zkh.json")

# =====================
# Zodiac Signs Data
# =====================
zodiac_traits = {
    "Aries": {"traits": "Energetic, bold, ambitious", "career": "Leadership, sports, entrepreneurship"},
    "Taurus": {"traits": "Practical, reliable, grounded", "career": "Finance, real estate, food industry"},
    "Gemini": {"traits": "Curious, adaptable, social", "career": "Writing, communication, sales"},
    "Cancer": {"traits": "Emotional, nurturing, protective", "career": "Healthcare, teaching, counseling"},
    "Leo": {"traits": "Confident, creative, charismatic", "career": "Entertainment, leadership, politics"},
    "Virgo": {"traits": "Analytical, detail-oriented, caring", "career": "Medicine, research, data analysis"},
    "Libra": {"traits": "Balanced, diplomatic, charming", "career": "Law, design, partnerships"},
    "Scorpio": {"traits": "Intense, passionate, mysterious", "career": "Psychology, research, strategy"},
    "Sagittarius": {"traits": "Adventurous, optimistic, wise", "career": "Travel, teaching, philosophy"},
    "Capricorn": {"traits": "Disciplined, ambitious, practical", "career": "Business, engineering, management"},
    "Aquarius": {"traits": "Innovative, independent, humanitarian", "career": "Tech, social impact, research"},
    "Pisces": {"traits": "Compassionate, artistic, intuitive", "career": "Arts, spirituality, healing"}
}

# =====================
# Helper: Find Zodiac
# =====================
def get_zodiac_sign(day, month):
    signs = [
        (120, "Capricorn"), (218, "Aquarius"), (320, "Pisces"),
        (420, "Aries"), (521, "Taurus"), (621, "Gemini"),
        (722, "Cancer"), (822, "Leo"), (922, "Virgo"),
        (1022, "Libra"), (1121, "Scorpio"), (1221, "Sagittarius"),
        (1231, "Capricorn")
    ]
    date = month * 100 + day
    for cutoff, sign in signs:
        if date <= cutoff:
            return sign
    return "Capricorn"

# =====================
# Streamlit UI
# =====================
st.set_page_config(page_title="AI Astrologer 🔮", page_icon="✨", layout="centered")

st.title("🔮 AI Astrologer")
st.write("Enter your birth details to discover personality traits, career advice, and predictions!")

# Animation
if lottie_zodiac:
    from streamlit_lottie import st_lottie
    st_lottie(lottie_zodiac, height=200, key="zodiac")

# Collect user input
name = st.text_input("Your Name")
dob = st.date_input("Date of Birth",value=datetime.date(1995, 1, 1),   # default value
    min_value=datetime.date(1900, 1, 1),  # earliest allowed
    max_value=datetime.date.today()    # latest allowed
    )
tob = st.time_input("Time of Birth")
place = st.text_input("Place of Birth")

if st.button("✨ Get My Horoscope"):
    if name and dob and place:
        zodiac = get_zodiac_sign(dob.day, dob.month)
        traits = zodiac_traits[zodiac]["traits"]
        career = zodiac_traits[zodiac]["career"]

        st.subheader(f"🌟 Hello {name}, you are a {zodiac} ♐")
        st.write(f"**Personality Traits:** {traits}")
        st.write(f"**Career Advice:** {career}")
        st.write(f"**Horoscope Prediction:** Today is favorable for trying something new. Trust your instincts!")

        st.balloons()

# =====================
# Free-text Question with Groq
# =====================
st.subheader("💭 Ask the Astrologer...")

user_question = st.text_area("Type your question (e.g., 'Will I succeed in my career?')")

if st.button("🔮 Get AI Answer"):
    if user_question.strip():
        zodiac = get_zodiac_sign(dob.day, dob.month)
        prompt = (
            f"You are a mystical astrologer. The user's zodiac is {zodiac}, "
            f"with birth details: {dob}, {tob}, {place}. Respond in an astrology style.\n\n"
            f"Question: {user_question}"
        )

        # Groq client
        client = Groq(api_key=api_key)

        completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a poetic and wise astrologer."},
                {"role": "user", "content": prompt}
            ],
            model="llama3-70b-8192"  # You can switch to llama3-70b for deeper answers
        )
        answer = completion.choices[0].message.content

        st.write(f"✨ Your Answer: {answer}")

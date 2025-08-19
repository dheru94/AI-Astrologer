# 🔮 AI Astrologer ✨

An interactive Streamlit web app that combines traditional astrology with modern AI (Groq LLaMA-3) to provide:

Zodiac-based personality traits, career advice, and predictions

An AI-powered astrologer Q&A (ask anything freely in natural language)

A clean and animated UI with Lottie animations

## 🌟 Features

- Collects birth details (Name, Date, Time, Place) via a friendly UI

- Determines Zodiac sign from birthdate

- Displays:

 - Personality traits

 - Career advice

- Daily horoscope prediction

- Fun animations (balloons 🎈 + Lottie zodiac animation)

- AI Q&A powered by Groq API: Users can type any astrology-related question and get a wise, mystical response

## 🛠️ Tech Stack

Streamlit
 → Interactive UI

Groq API
 → AI-powered responses (LLaMA-3)

streamlit-lottie
 → Lottie animations

python-dotenv
 → Secure environment variable management

## 📦 Installation & Setup
### 1️⃣ Clone this repo
git clone https://github.com/your-username/ai-astrologer.git
cd ai-astrologer

### 2️⃣ Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

### 3️⃣ Install dependencies
pip install -r requirements.txt

### 4️⃣ Set up .env file

Create a .env file in the project root and add your Groq API key:

GROQ_API_KEY=your_groq_api_key_here

### 5️⃣ Run the app
streamlit run app.py

## 📖 Usage

Open the app in your browser (Streamlit will provide a local URL).

Enter your birth details → see your zodiac, traits, career advice, and prediction.

Type any free-text astrology question → get an AI-powered mystical response.


## ⚡ Example Q&A

Q: Will I succeed in my career this year?
AI Astrologer: ✨ "Your Sagittarius spirit thrives on adventure and wisdom. Opportunities will open as you embrace change…"

## 🔮 Models Used

Rule-based Zodiac System → quick horoscope & traits

Groq LLaMA-3 (70B) → deep, contextual, natural-language responses

## 📝 Requirements File (requirements.txt)
streamlit
python-dotenv
requests
groq
streamlit-lottie

## 🌍 Deployment

You can deploy this app easily on:

Streamlit Cloud

Hugging Face Spaces

Render

## 📜 License

MIT License – feel free to use and modify ✨
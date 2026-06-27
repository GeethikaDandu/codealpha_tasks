import streamlit as st
from googletrans import Translator
from gtts import gTTS

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #d8a7c8, #e8d48a, #9fcde3, #bda6df);
    font-family: 'Segoe UI', sans-serif;
}

.main-box {
    background-color: rgba(255, 255, 255, 0.88);
    padding: 30px;
    border-radius: 25px;
    box-shadow: 0px 4px 25px rgba(0,0,0,0.20);
}

.title {
    text-align: center;
    color: #4b3152;
    font-size: 40px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #333333;
    font-size: 18px;
}

label, p, .stMarkdown {
    color: #222222 !important;
}

textarea, input {
    background-color: #ffffff !important;
    color: #000000 !important;
    border: 2px solid #9b72c4 !important;
    border-radius: 12px !important;
}

/* Dropdown boxes */
div[data-baseweb="select"] > div {
    background-color: white !important;
    color: black !important;
    border: 2px solid #9b72c4 !important;
    border-radius: 12px !important;
}

/* Selected value */
div[data-baseweb="select"] span {
    color: black !important;
    font-weight: 500;
}

.stButton button {
    background-color: #8e65b7;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 24px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #73509b;
    color: white;
}

.result-box {
    background-color: #e6d7ff;
    padding: 18px;
    border-radius: 18px;
    color: #222222;
    font-size: 18px;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-box">', unsafe_allow_html=True)

st.markdown('<div class="title">🌐 Language Translation Tool</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Translate text from one language to another easily with speech output.</div>',
    unsafe_allow_html=True
)

st.write("")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar"
}

text = st.text_area(
    "Enter text here:",
    height=120
)

source_language = st.selectbox("Select Source Language", list(languages.keys()))
target_language = st.selectbox("Select Target Language", list(languages.keys()))

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        translator = Translator()
        result = translator.translate(
            text,
            src=languages[source_language],
            dest=languages[target_language]
        )

        translated_text = result.text

        st.markdown("### Translated Text:")
        st.markdown(
            f'<div class="result-box">{translated_text}</div>',
            unsafe_allow_html=True
        )

        st.code(translated_text, language=None)

        tts = gTTS(text=translated_text, lang=languages[target_language])
        tts.save("translated_audio.mp3")

        with open("translated_audio.mp3", "rb") as audio_file:
            audio_bytes = audio_file.read()

        st.audio(audio_bytes, format="audio/mp3")

st.markdown("</div>", unsafe_allow_html=True)
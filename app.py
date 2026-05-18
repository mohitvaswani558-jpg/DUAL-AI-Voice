import streamlit as st
from groq import Groq
from gtts import gTTS
from dotenv import load_dotenv
from streamlit_mic_recorder import speech_to_text
import os

# Load env
load_dotenv()

# Groq setup
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Page config
st.set_page_config(
    page_title="DualVoice AI",
    page_icon="🎤"
)

st.title("🎤 DualVoice AI Assistant")

# Language choice
language = st.selectbox(
    "Choose Language",
    ["English", "Hindi"]
)

# Initialize session state
if "spoken_text" not in st.session_state:
    st.session_state.spoken_text = ""

# Voice input
st.subheader("🎙 Speak Your Question")

spoken = speech_to_text(
    language="en",
    use_container_width=True,
    just_once=True
)

# Save speech permanently
if spoken:
    st.session_state.spoken_text = spoken

# Show spoken text
if st.session_state.spoken_text:
    st.success(f"You said: {st.session_state.spoken_text}")

# Generate response
if st.button("Generate AI Response"):

    user_input = st.session_state.spoken_text

    if not user_input:
        st.warning("Please speak something first.")

    else:

        with st.spinner("🤖 AI is thinking..."):

            # Language settings
            if language == "Hindi":
                system_prompt = "Reply professionally in Hindi."
                lang_code = "hi"

            else:
                system_prompt = "Reply professionally in English."
                lang_code = "en"

            # AI response
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                model="llama-3.1-8b-instant"
            )

            answer = chat_completion.choices[0].message.content

            # Show answer
            st.subheader("🤖 AI Response")
            st.write(answer)

            # Voice response
            tts = gTTS(
                text=answer,
                lang=lang_code
            )

            audio_file = "response.mp3"
            tts.save(audio_file)

            st.audio(audio_file)
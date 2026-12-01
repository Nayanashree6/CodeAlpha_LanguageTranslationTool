
import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text into different languages easily!")

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Tamil": "ta",
    "Telugu": "te",
    "Kannada": "kn",
    "Malayalam": "ml"
}

source = st.selectbox(
    "Select source language",
    list(languages.keys())
)

target = st.selectbox(
    "Select target language",
    list(languages.keys()),
    index=1
)

text = st.text_area("Enter your text here:")

if st.button("Translate"):
    if text.strip():
        try:
            translated = GoogleTranslator(
                source=languages[source],
                target=languages[target]
            ).translate(text)

            st.success("Translation completed!")
            st.subheader("Translated Text")
            st.write(translated)

            st.code(translated)

        except Exception as e:
            st.error("Translation failed. Please try again.")
    else:
        st.warning("Please enter some text.")

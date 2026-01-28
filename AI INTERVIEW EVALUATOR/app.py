import streamlit as st
from speech_to_text import transcribe_audio
from audio_processing import confidence_score
from relevance_analysis import relevance_score
from sentiment_analysis import get_sentiment
from scoring import final_score

st.title("AI Interview Evaluation System")

audio = st.file_uploader("Upload interview audio", type=["wav", "mp3"])
job_desc = st.text_area("Paste Job Description")

if audio and job_desc:
    with open("temp.wav", "wb") as f:
        f.write(audio.read())

    text = transcribe_audio("temp.wav")
    confidence = confidence_score("temp.wav")
    relevance = relevance_score(text, job_desc)
    sentiment, _ = get_sentiment(text)

    score = final_score(confidence, relevance, sentiment)

    st.subheader("Results")
    st.write("Transcript:", text)
    st.write("Confidence Score:", confidence)
    st.write("Relevance Score:", relevance)
    st.write("Sentiment:", sentiment)
    st.success(f"Final Interview Score: {score}/100")
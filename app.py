import streamlit as st
import tensorflow as tf
import numpy as np
import pickle
from tensorflow.keras.preprocessing.sequence import pad_sequences

# ----------------------------
# PAGE CONFIGURATION
# ----------------------------
st.set_page_config(
    page_title="🎬 IMDB Sentiment Analyzer | RNN",
    page_icon="🎥",
    layout="centered"
)

# ----------------------------
# LOAD MODEL & TOKENIZER
# ----------------------------
@st.cache_resource
def load_model_and_tokenizer():
    model = tf.keras.models.load_model("imdb_model_rnn.h5")
    with open("tokenizer.pkl", "rb") as handle:
        tokenizer = pickle.load(handle)
    return model, tokenizer

model, tokenizer = load_model_and_tokenizer()

# ----------------------------
# APP HEADER
# ----------------------------
st.title("🎬 IMDB Movie Review Sentiment Analysis")
st.markdown("""
This app uses a **Recurrent Neural Network (RNN)** trained on the **IMDB movie reviews dataset**
to predict whether a review expresses **Positive 😊** or **Negative 😞** sentiment.
""")

# ----------------------------
# USER INPUT
# ----------------------------
review = st.text_area("✍️ Enter your movie review below:", height=150)

if st.button("🔍 Analyze Sentiment"):
    if review.strip() == "":
        st.warning("⚠️ Please enter a review before analyzing.")
    else:
        # Text preprocessing
        max_len = 200
        seq = tokenizer.texts_to_sequences([review])
        padded = pad_sequences(seq, maxlen=max_len, padding='post', truncating='post')

        # Predict sentiment
        prediction = model.predict(padded)[0][0]
        sentiment = "😊 Positive" if prediction > 0.5 else "😞 Negative"
        confidence = prediction if prediction > 0.5 else 1 - prediction

        # Display results
        st.subheader("🔬 Sentiment Prediction")
        st.success(f"**{sentiment}**")
        st.write(f"🧮 Confidence: `{confidence*100:.2f}%`")

        # Flair animations
        if prediction > 0.5:
            st.balloons()
        else:
            st.warning("👎 Negative sentiment detected.")

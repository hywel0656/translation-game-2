import streamlit as st
import random

sentences = [
    "少年はボールを蹴った。",
    "彼女はピアノを弾いた。",
    "私たちは映画を見た。",
    "猫が椅子の上で寝ていた。",
    "彼は公園を走った。"
]

original = random.choice(sentences)

st.title("🈶 Japanese to English Translation Game 2")
st.write("Enter your translation of:")
st.subheader(f"『{original}』")

user_input = st.text_input("Your translation:")

if user_input:
    st.success("Thanks! Try reloading the page for another sentence.")

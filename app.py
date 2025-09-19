import streamlit as st
from PIL import Image
import numpy as np
from detect import detect_objects
from gpt_helper import generate_description
from tts import speak

st.set_page_config(page_title="Visually Impaired Assistant App", layout="centered")
st.title("Visually Impaired Assistant - Object Detection")

if "welcomed" not in st.session_state:
    st.session_state.welcomed = True
    st.info("welcome to visually impaired assistant")
    _audio = speak("welcome to visually impaired assistant")
    if _audio:
        st.audio(_audio, format="audio/mp3")

st.write("Use your camera to assist the visually impaired.")

img_file = st.camera_input("Capture an image")

if img_file is not None:
    img = Image.open(img_file)
    img_np = np.array(img)

    st.image(img_np, caption="Captured Image", use_container_width=True)

    if st.button("Detect and Describe"):
        detected = detect_objects(img_np)
        st.success(f"Detected: {', '.join(detected)}")

        description = generate_description(detected)
        st.write("Description:", description)
        _audio = speak(description)
        if _audio:
            st.audio(_audio, format="audio/mp3")


import streamlit as st
import openai
import os
from dotenv import load_dotenv
from PIL import Image
import base64
from io import BytesIO
import warnings

# Load API key




# App title
st.title("🎬 AI Show Poster Generator")

# User inputs
title = st.text_input("Enter Show Title:")
premise = st.text_area("Enter Show Premise:")

# Session state variables
if "poster_description" not in st.session_state:
    st.session_state.poster_description = ""

# Button to generate poster description
if st.button("Generate Poster Description"):
    with st.spinner("Generating poster description..."):
        prompt = f"""You are an AI assistant generating structured poster concepts for a generative image model.

Given a TV show title: {title} and its premise: {premise}, describe a poster idea in clear, objective visual terms.

Use only concrete elements such as setting, objects, key characters (by type), lighting, color palette, and poster layout. Avoid overly poetic or abstract phrasing.

Limit output to 1000 characters."""
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You're a creative AI that designs show posters."},
                {"role": "user", "content": prompt}
            ]
        )
        desc = response['choices'][0]['message']['content'].strip()
        st.session_state.poster_description = desc[:1000].rsplit('.', 1)[0] + '.'

# If description is available, show it + poster buttons
if st.session_state.poster_description:
    st.subheader("🎨 Poster Description")
    st.write(st.session_state.poster_description)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Generate Poster"):
            with st.spinner("Generating image using DALL·E..."):
                image_response = openai.Image.create(
                    prompt=st.session_state.poster_description,
                    n=1,
                    size="512x512",
                    response_format="b64_json"
                )
                image_data = image_response['data'][0]['b64_json']
                image_bytes = base64.b64decode(image_data)
                image = Image.open(BytesIO(image_bytes))
                st.image(image, caption="Generated Poster", use_container_width=True)

    with col2:
        if st.button("Try Again"):
            st.session_state.poster_description = ""
            st.rerun()

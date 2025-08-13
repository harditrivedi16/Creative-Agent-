import streamlit as st
import openai
import os
from dotenv import load_dotenv
from PIL import Image
import base64
from io import BytesIO

# 🎨 Custom Styling


load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.title("🎬 AI Show Poster Generator")

title = st.text_input("Enter Show Title:")
premise = st.text_area("Enter Show Premise:")

if st.button("Generate Poster"):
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
        poster_description = response['choices'][0]['message']['content'].strip()
        poster_description = poster_description[:1000].rsplit('.', 1)[0] + '.'  # cut clean at last sentence if possible

        st.subheader("🎨 Poster Description")
        st.write(poster_description)

    with st.spinner("Generating image using DALL·E..."):
        image_response = openai.Image.create(
            prompt=poster_description,
            n=1,
            size="512x512",
            response_format="b64_json"
        )
        image_data = image_response['data'][0]['b64_json']
        image_bytes = base64.b64decode(image_data)
        image = Image.open(BytesIO(image_bytes))
        st.image(image, caption="Generated Poster", use_container_width=True)

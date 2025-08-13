import os
from huggingface_hub import InferenceClient
from PIL import Image

# Set your HF token directly or via environment variable
HF_TOKEN = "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"  # Replace with your actual token

# Prompt to generate image for
prompt = "A cozy NYC cafe with 6 young adults, 90s sitcom vibe, warm lighting"

try:
    print(f"🎨 Generating image with Nebius for prompt:\n{prompt}\n")

    client = InferenceClient(
    provider="hf-inference",
    api_key=HF_TOKEN,
    )   

# output is a PIL.Image object
    image = client.text_to_image(
    "Astronaut riding a horse",
    model="black-forest-labs/FLUX.1-dev",
)

    # Save and confirm
    image.save("output_image.png")
    print("✅ Image successfully saved as 'output_image.png'")

except Exception as e:
    print("❌ Failed to generate image.")
    print("Reason:", e)

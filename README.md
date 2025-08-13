# Creative Agent – AI Movie Poster Generator

This project is a **Creative Agent** built using the OpenAI API to generate movie posters from text prompts.  
It takes a movie title and synopsis, uses GPT to describe a poster concept, and then passes that description to DALL·E to generate the final image. The UI is built with **Streamlit** for a smooth, interactive experience.

## How It Works
1. **User Input** – Enter a movie title and synopsis in the Streamlit app.
2. **Poster Concept Generation** – GPT generates a detailed poster description based on the synopsis.
3. **Poster Creation** – The description is fed to DALL·E, which produces the poster image.
4. **Display & Download** – The generated poster is shown in the UI and can be saved.

## Tech Stack
- **OpenAI GPT API** – For creative poster descriptions.
- **OpenAI DALL·E API** – For image generation.
- **Streamlit** – For building the web UI.
- **Python** – Core application logic.

## Running the App
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Add your OpenAI API key to an .env file:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
3. Run the Streamlit app:
   ```
   streamlit run app.py
   ```
## Example Flow
Input:
Title: Harry Potter and the Sorcerer’s Stone
Synopsis: An orphaned boy discovers he is a wizard and attends a magical school where he uncovers the mystery of a hidden stone with immense power.

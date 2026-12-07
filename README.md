# 🗺️ AI Roadmap Generator

A Streamlit app that creates a personalised learning roadmap using the Groq API.
Enter a skill, your daily study hours, the duration, and your target level
(Beginner / Intermediate / Advanced) and get a week-by-week plan with projects,
resources and milestones.

## Features
- Week-by-week plan that fits your daily hours
- Projects, resources and self-check milestones
- Choice of Groq models
- Download the roadmap as a Markdown file

## Run locally

```bash
git clone https://github.com/<your-username>/ai-roadmap-generator.git
cd ai-roadmap-generator
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Set your Groq key (get one free at https://console.groq.com/keys):

```bash
export GROQ_API_KEY="your_key_here"      # Windows PowerShell: $env:GROQ_API_KEY="your_key_here"
streamlit run app.py
```

You can also skip this step and paste the key into the app's sidebar.

## Deploy on Streamlit Community Cloud
1. Push this repo to GitHub.
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **Create app**, pick this repo, branch `main`, main file `app.py`.
4. Open **Advanced settings → Secrets** and add:
   ```toml
   GROQ_API_KEY = "your_key_here"
   ```
5. Click **Deploy**.

## Security
Never commit your API key. Keep it in Streamlit secrets or environment variables.

## Tech stack
Python, Streamlit, Groq API (Llama models)

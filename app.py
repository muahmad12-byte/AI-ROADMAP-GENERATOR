import os

import streamlit as st
from groq import Groq

# ---------------------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Roadmap Generator",
    page_icon="🗺️",
    layout="centered",
)

MODELS = {
    "Llama 3.3 70B (best quality)": "llama-3.3-70b-versatile",
    "Llama 3.1 8B (fastest)": "llama-3.1-8b-instant",
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def get_api_key() -> str:
    """Read the Groq key from Streamlit secrets, env var, or the sidebar."""
    try:
        if "GROQ_API_KEY" in st.secrets:
            return st.secrets["GROQ_API_KEY"]
    except Exception:
        pass
    env_key = os.getenv("GROQ_API_KEY", "")
    if env_key:
        return env_key
    return st.session_state.get("sidebar_key", "")


def build_prompt(skill: str, level: str, hours_per_day: float, weeks: int) -> str:
    total_hours = int(hours_per_day * 7 * weeks)
    return f"""You are an expert mentor and curriculum designer.

Create a detailed, realistic learning roadmap with these inputs:
- Skill to learn: {skill}
- Target level: {level}
- Study time: {hours_per_day} hours per day
- Duration: {weeks} weeks (about {total_hours} total hours)

Format the answer in Markdown with these sections:

## 🎯 Goal Overview
Two or three sentences on what the learner will be able to do at the end.

## 📋 Prerequisites
What to know beforehand (write "None" if nothing is needed).

## 🗓️ Week-by-Week Plan
For each week give: a theme, 3-5 specific topics, a daily time split that fits
{hours_per_day} hours/day, and one small hands-on task.

## 🛠️ Projects
3 projects of increasing difficulty, each with a short description.

## 📚 Recommended Resources
Free resources first (official docs, YouTube channels, free courses). Name the
resource types and well-known providers only; do not invent URLs.

## ✅ Milestones & Self-Check
How the learner can verify progress at the end of each phase.

## 💡 Tips for Staying Consistent
Four short, practical tips.

Keep the plan realistic for the available hours. Be specific, not generic."""


def generate_roadmap(api_key: str, model: str, prompt: str) -> str:
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You create clear, actionable learning roadmaps.",
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.6,
        max_tokens=4096,
    )
    return response.choices[0].message.content


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Settings")
    model_label = st.selectbox("Model", list(MODELS.keys()))
    if not get_api_key():
        st.text_input(
            "Groq API key",
            type="password",
            key="sidebar_key",
            help="Get a free key at console.groq.com/keys",
        )
    else:
        st.success("API key loaded")
    st.caption("Built with Streamlit + Groq")

# ---------------------------------------------------------------------------
# Main UI
# ---------------------------------------------------------------------------
st.title("🗺️ AI Roadmap Generator")
st.write("Tell me what you want to learn and I'll build a personalised plan.")

with st.form("roadmap_form"):
    skill = st.text_input(
        "Skill you want to learn",
        placeholder="e.g. Python, Machine Learning, Web Development",
    )
    col1, col2 = st.columns(2)
    with col1:
        hours = st.slider("Hours per day", 0.5, 12.0, 2.0, step=0.5)
    with col2:
        weeks = st.number_input("Duration (weeks)", 1, 52, 8)
    level = st.selectbox("Target level", ["Beginner", "Intermediate", "Advanced"])
    submitted = st.form_submit_button("Generate Roadmap 🚀", use_container_width=True)

if submitted:
    api_key = get_api_key()
    if not skill.strip():
        st.warning("Please enter a skill.")
    elif not api_key:
        st.error("Please add your Groq API key in the sidebar or in Streamlit secrets.")
    else:
        with st.spinner("Building your roadmap..."):
            try:
                prompt = build_prompt(skill.strip(), level, hours, int(weeks))
                st.session_state["roadmap"] = generate_roadmap(
                    api_key, MODELS[model_label], prompt
                )
                st.session_state["roadmap_name"] = skill.strip().replace(" ", "_")
            except Exception as e:
                st.error(f"Something went wrong: {e}")

if "roadmap" in st.session_state:
    st.divider()
    st.markdown(st.session_state["roadmap"])
    st.download_button(
        "⬇️ Download as Markdown",
        data=st.session_state["roadmap"],
        file_name=f"{st.session_state['roadmap_name']}_roadmap.md",
        mime="text/markdown",
    )

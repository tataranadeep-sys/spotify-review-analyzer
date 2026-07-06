import streamlit as st
from groq import Groq

st.set_page_config(page_title="Spotify Discovery Analyzer", page_icon="🎵")
st.title("🎵 Spotify Discovery Review Analyzer")
st.markdown("Paste Spotify reviews → Get AI-powered discovery insights")
st.markdown("---")

mode = st.selectbox("Choose analysis type:", [
    "Why do users struggle to discover music?",
    "What causes repetitive listening?",
    "What user segments exist?",
    "What unmet needs emerge?"
])

reviews_input = st.text_area(
    "Paste reviews here (from Play Store, App Store, or Reddit):",
    height=200,
    placeholder="Paste 20-50 reviews here..."
)

PROMPTS = {
    "Why do users struggle to discover music?": "Analyze these Spotify reviews. Identify the top 5 reasons users struggle to discover new music. For each reason: state the reason, provide a direct quote, rate frequency as high/medium/low. End with a one-sentence core insight.\n\nReviews:\n",
    "What causes repetitive listening?": "Analyze these Spotify reviews. Identify what causes users to fall into repetitive listening loops. List top 4 causes with evidence. What emotional needs does familiar music serve? What finally makes users want something new?\n\nReviews:\n",
    "What user segments exist?": "Analyze these Spotify reviews. Identify 3 distinct user segments that experience discovery differently. For each: name the segment, describe them in 2 sentences, state their core frustration, describe their ideal experience.\n\nReviews:\n",
    "What unmet needs emerge?": "Analyze these Spotify reviews. Identify the top 5 unmet needs. For each: state the need, provide evidence, rate urgency as high/medium/low. End with the single biggest opportunity.\n\nReviews:\n"
}

if st.button("🔍 Analyze Reviews", type="primary"):
    if not reviews_input.strip():
        st.warning("Please paste some reviews first.")
    else:
        with st.spinner("Analyzing..."):
            try:
                client = Groq(api_key=st.secrets["GROQ_API_KEY"])
                chat = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": PROMPTS[mode] + reviews_input}],
                    max_tokens=1500
                )
                st.success("✅ Analysis complete!")
                st.markdown(chat.choices[0].message.content)
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.markdown("---")
st.caption("Powered by Groq AI | Spotify Discovery Research")

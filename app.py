import streamlit as st
import json
from extractor import extract_meeting_actions

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="MeetAction – Turn Meetings into Actions",
    layout="wide"
)

# ---------------- FORCE SCROLL TO TOP ----------------
st.markdown("<script>window.scrollTo(0, 0);</script>", unsafe_allow_html=True)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
html, body, [class*="css"] {
    font-family: "Times New Roman", serif;
    font-size: 18px;
}

body {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 1.5rem;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
}

.hero {
    background: linear-gradient(90deg, #4f46e5, #6366f1);
    padding: 2rem;
    border-radius: 18px;
    color: white;
    margin-bottom: 1.5rem;
}

.hero-grid {
    display: grid;
    grid-template-columns: 2fr 1fr;
    gap: 1.5rem;
    align-items: center;
}

.hero img {
    width: 100%;
    max-height: 220px;
    object-fit: cover;
    border-radius: 12px;
}

.hero p {
    color: #ffffff;
    font-size: 1.1rem;
}

.card {
    background: white;
    padding: 1.6rem;
    border-radius: 16px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.06);
    margin-bottom: 1.5rem;
}

.section-title {
    font-size: 1.6rem;
    font-weight: 600;
    margin-bottom: 0.8rem;
}

.muted {
    color: #6b7280;
    font-size: 1.05rem;
}

.feature-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.2rem;
}

.feature {
    background: #f1f5f9;
    padding: 1.2rem;
    border-radius: 12px;
    text-align: center;
}

.feature span {
    font-size: 2.2rem;
}

.team-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1.2rem;
}

.team-card {
    background: #f8fafc;
    padding: 1.4rem;
    border-radius: 14px;
    text-align: center;
    box-shadow: 0px 4px 14px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOGIN ----------------
if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:
    st.markdown("""
    <div class="hero">
      <div class="hero-grid">
        <div>
          <h1>MeetAction</h1>
          <p>Turn meetings into clear, actionable outcomes using AI.</p>
        </div>
        <div>
          <img src="https://images.unsplash.com/photo-1521737604893-d14cc237f11d">
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    name = st.text_input("Enter your name to continue")
    if st.button("Enter Workspace"):
        if name:
            st.session_state.user = name
            st.rerun()
    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("📌 MeetAction")
st.sidebar.markdown(f"👤 **{st.session_state.user}**")
st.sidebar.divider()

page = st.sidebar.radio("Navigation", ["🏠 Workspace", "ℹ️ About"])

# ---------------- ABOUT PAGE ----------------
if page == "ℹ️ About":
    st.markdown("""
    <div class="hero">
      <div class="hero-grid">
        <div>
          <h1>About MeetAction</h1>
          <p>AI-powered meeting intelligence for modern teams.</p>
        </div>
        <div>
          <img src="https://images.unsplash.com/photo-1556761175-4b46a572b786">
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ---- INTRO ----
    st.markdown("""
    <div class="card">
      <p class="muted">
        MeetAction converts unstructured meeting transcripts into structured
        decisions, action items, risks, and open questions using a scalable
        hybrid AI architecture. The system is designed to reduce manual effort,
        improve accountability, and ensure that important outcomes from meetings
        are never lost.
      </p>
    </div>
    """, unsafe_allow_html=True)

    # ---- WHY MEETACTION ----
    st.markdown("""
    <div class="card">
      <div class="section-title">✨ Why MeetAction?</div>
      <div class="feature-grid">
        <div class="feature">
          <span>🤖</span>
          <h4>Hybrid AI Architecture</h4>
          <p class="muted">
            Combines large language models with rule-based logic for reliable
            and interpretable extraction.
          </p>
        </div>
        <div class="feature">
          <span>📈</span>
          <h4>Scalable Design</h4>
          <p class="muted">
            Efficiently processes long and complex meeting transcripts without
            performance issues.
          </p>
        </div>
        <div class="feature">
          <span>🏢</span>
          <h4>Enterprise-Ready Output</h4>
          <p class="muted">
            Produces structured, actionable insights that can be directly used
            by teams and organizations.
          </p>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ---- USE CASES ----
    st.markdown("""
    <div class="card">
      <div class="section-title">💼 Where Can MeetAction Be Used?</div>
      <ul class="muted">
        <li>Team meetings and sprint planning sessions</li>
        <li>Client discussions and requirement-gathering calls</li>
        <li>Project reviews and academic group meetings</li>
        <li>Remote collaboration and distributed team meetings</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)

    # ---- FUTURE SCOPE ----
    st.markdown("""
    <div class="card">
      <div class="section-title">🚀 Future Enhancements</div>
      <ul class="muted">
        <li>Integration with platforms like Zoom, Google Meet, and Microsoft Teams</li>
        <li>Automatic reminders and calendar integration for action items</li>
        <li>User accounts with meeting history and analytics dashboard</li>
        <li>Support for multilingual meeting transcripts</li>
        <li>Real-time action extraction during live meetings</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)

    # ---- TEAM ----
    st.markdown("""
    <div class="card">
      <div class="section-title">👩‍💻 Project Team</div>
      <div class="team-grid">
        <div class="team-card"><h4>Shreeya Sati</h4></div>
        <div class="team-card"><h4>Bhavana Suthar</h4></div>
        <div class="team-card"><h4>Disha Sakaria</h4></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.stop()

# ---------------- WORKSPACE PAGE ----------------
st.markdown("""
<div class="hero">
  <div class="hero-grid">
    <div>
      <h1>Meeting Workspace</h1>
      <p>
        Paste your meeting transcript below and let MeetAction extract
        decisions, action items, risks, and insights.
      </p>
    </div>
    <div>
      <img src="https://images.unsplash.com/photo-1517248135467-4c7edcad34c4">
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUT ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.markdown("<div class='section-title'>📄 Meeting Transcript</div>", unsafe_allow_html=True)
transcript = st.text_area("", height=220, placeholder="Paste meeting transcript here...")
generate = st.button("✨ Generate Insights")
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- OUTPUT ----------------
if generate:
    if not transcript.strip():
        st.warning("Please enter a transcript.")
    else:
        with st.spinner("Analyzing meeting..."):
            result = extract_meeting_actions(transcript)

        # SUMMARY
        st.markdown("<div class='card'><div class='section-title'>🧾 Summary</div>", unsafe_allow_html=True)
        st.write(result["summary"])
        st.markdown("</div>", unsafe_allow_html=True)

        # TONE
        st.markdown("<div class='card'><div class='section-title'>🎭 Meeting Tone</div>", unsafe_allow_html=True)
        st.write(result["meeting_tone"])
        st.markdown("</div>", unsafe_allow_html=True)

        # ACTION ITEMS
        st.markdown("<div class='card'><div class='section-title'>✅ Action Items</div>", unsafe_allow_html=True)
        for owner, items in result["action_items"].items():
            st.markdown(f"### 👤 {owner}")
            for i in items:
                st.markdown(
                    f"- **{i['task']}** ({i['priority']})  \n"
                    f"<span class='muted'>📅 {i['deadline']} • 🗣 {i['speaker']}</span>",
                    unsafe_allow_html=True
                )
        st.markdown("</div>", unsafe_allow_html=True)

        # DECISIONS
        st.markdown("<div class='card'><div class='section-title'>📌 Decisions</div>", unsafe_allow_html=True)
        for d in result["decisions"]:
            st.markdown(f"- {d}")
        st.markdown("</div>", unsafe_allow_html=True)

        # RISKS
        st.markdown("<div class='card'><div class='section-title'>⚠️ Risks</div>", unsafe_allow_html=True)
        for r in result["risks"]:
            st.markdown(f"- {r['description']} (**{r['severity']}**)")
        st.markdown("</div>", unsafe_allow_html=True)

        # QUESTIONS
        st.markdown("<div class='card'><div class='section-title'>❓ Open Questions</div>", unsafe_allow_html=True)
        for q in result["open_questions"]:
            st.markdown(f"- {q}")
        st.markdown("</div>", unsafe_allow_html=True)

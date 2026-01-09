# MeetAction 🚀

**Turn unstructured meeting transcripts into clear, actionable outcomes using hybrid AI.**

## 📖 Project Description
MeetAction converts meeting transcripts into **structured decisions, action items (owner/priority/deadline), risks, open questions, summaries, and tone analysis**. Designed to reduce manual note-taking, improve accountability, and capture insights from team meetings, client calls, or project reviews. Uses scalable hybrid architecture: rule-based extraction + FLAN-T5 LLM for reliable results

## ✨ Key Features
- **Hybrid AI Architecture**: LLMs + rules for interpretable, accurate extraction.
- **Action Items**: Grouped by owner with High/Medium priority, deadlines, speakers.
- **Meeting Tone**: Collaborative, Tense, Neutral detection.
- **Scalable**: Chunks long transcripts; enterprise-ready outputs.
- **Simple UI**: Login → Paste transcript → Instant insights.

## 🎯 Use Cases
- Team/sprint planning
- Client requirement calls
- Project/academic reviews
- Remote collaborations.

## 🛠️ Tech Stack
- **Frontend**: Streamlit
- **AI**: Transformers (google/flan-t5-base), Torch
- **Parsing**: Regex, dateparser
- **Deployment**: Streamlit Cloud ready

## 🚀 Quick Start
```bash
git clone https://github.com/dishasakaria/meeting-bot.git
cd meeting-bot
python -m venv venv && source venv/bin/activate  # venv\Scripts\activate (Win)
pip install -r requirements.txt
streamlit run app.py
Open localhost:8501.

📁 Structure
app.py: UI, login, workspace, about
auth.py: Session auth
extractor.py: Core extraction + summarization
prompts.py: AI prompts

👥 Team
Shreeya Sati
Bhavana Suthar
Disha Sakaria 

🔮 Future Scope
Zoom/Meet integrations
Action reminders/calendar
Multilingual + real-time
User dashboards 
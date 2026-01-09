import re
import dateparser
import torch
from transformers import pipeline

# ---------------- MODEL (LAZY LOAD) ----------------
_model = None

def get_model():
    global _model
    if _model is None:
        _model = pipeline(
            "text2text-generation",
            model="google/flan-t5-base"
        )
    return _model


# ---------------- CHUNKING ----------------
def chunk_text(text, max_lines=50):
    lines = text.split("\n")
    return ["\n".join(lines[i:i + max_lines]) for i in range(0, len(lines), max_lines)]


# ---------------- CLEAN TEXT FOR SUMMARY ----------------
def clean_text_for_summary(text):
    lines = text.split("\n")
    cleaned = []

    for line in lines:
        line = line.strip()
        if len(line.split()) > 3:
            cleaned.append(line)

    return "\n".join(cleaned[:40])  # hard cap to avoid repetition


# ---------------- MAIN EXTRACTION ----------------
def extract_meeting_actions(transcript: str):
    if not transcript.strip():
        return {"error": "Empty transcript"}

    chunks = chunk_text(transcript)

    final_result = {
        "summary": "",
        "meeting_tone": "Neutral",
        "decisions": [],
        "action_items": {},   # grouped by owner
        "risks": [],
        "open_questions": []
    }

    tones = []

    for chunk in chunks:
        partial, tone = rule_based_extraction(chunk)
        tones.append(tone)

        final_result["decisions"].extend(partial["decisions"])
        final_result["risks"].extend(partial["risks"])
        final_result["open_questions"].extend(partial["open_questions"])

        for owner, items in partial["action_items"].items():
            final_result["action_items"].setdefault(owner, []).extend(items)

    if tones:
        final_result["meeting_tone"] = max(set(tones), key=tones.count)

    cleaned_text = clean_text_for_summary(transcript)
    final_result["summary"] = generate_summary(cleaned_text)

    return final_result


# ---------------- RULE-BASED EXTRACTION ----------------
def rule_based_extraction(text: str):
    result = {
        "decisions": [],
        "action_items": {},
        "risks": [],
        "open_questions": []
    }

    tone = "Neutral"
    sentences = re.split(r"[.\n]", text)

    for s in sentences:
        s = s.strip()
        if not s:
            continue

        speaker = "Unknown"
        if ":" in s:
            speaker, s = s.split(":", 1)
            speaker = speaker.strip()

        s_lower = s.lower()

        # Decisions
        if any(w in s_lower for w in ["decided", "agreed", "finalized"]):
            result["decisions"].append(s)

        # Action Items
        match = re.search(r"(\w+)\s+will\s+(.*)\s+by\s+(.*)", s, re.I)
        if match:
            owner = match.group(1)
            task = match.group(2)
            raw_date = match.group(3)

            parsed = dateparser.parse(raw_date)
            deadline = parsed.strftime("%Y-%m-%d") if parsed else raw_date

            priority = "Medium"
            if any(w in s_lower for w in ["urgent", "asap", "immediately"]):
                priority = "High"

            result["action_items"].setdefault(owner, []).append({
                "task": task,
                "deadline": deadline,
                "priority": priority,
                "speaker": speaker
            })

        # Risks
        if "risk" in s_lower:
            severity = "Low"
            if any(w in s_lower for w in ["delay", "blocker", "critical"]):
                severity = "High"
            elif "might" in s_lower:
                severity = "Medium"

            result["risks"].append({
                "description": s,
                "severity": severity
            })

        # Questions
        if s.endswith("?"):
            result["open_questions"].append(s)

        # Tone
        if any(w in s_lower for w in ["conflict", "concern", "issue"]):
            tone = "Tense"
        elif any(w in s_lower for w in ["agreed", "aligned", "happy"]):
            tone = "Collaborative"

    return result, tone


# ---------------- FIXED SUMMARY GENERATION ----------------
def generate_summary(text):
    model = get_model()

    prompt = (
        "Write a clear, short meeting summary in 4–5 complete sentences.\n"
        "Do NOT list names repeatedly.\n"
        "Do NOT repeat the same task.\n"
        "Focus on decisions, key tasks, and risks.\n\n"
        "Meeting transcript:\n"
        + text
    )

    response = model(
        prompt,
        max_length=180,
        repetition_penalty=2.0,
        no_repeat_ngram_size=3,
        do_sample=False
    )

    return response[0]["generated_text"].strip()

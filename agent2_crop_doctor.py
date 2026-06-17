# ─────────────────────────────────────────────────────────────────
#  Agent 2 — Crop Doctor
#
#  WHAT IT DOES:
#    Takes the structured farm context from Agent 1 and uses Groq
#    to diagnose crop problems, identify pests/diseases, and give
#    practical advice on irrigation, soil, and treatment.
#
#  INPUT  : context dict from Agent 1
#  OUTPUT : dict with crop_advice, diagnosis, treatment, prevention
# ─────────────────────────────────────────────────────────────────

import json
from groq import Groq
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import GROQ_API_KEY, GROQ_MODEL


SYSTEM_PROMPT_TEMPLATE = """You are an expert agricultural scientist and crop doctor with 
deep knowledge of Indian farming — crops like wheat, rice, cotton, sugarcane, 
pulses, and vegetables. You understand pests, diseases, soil conditions, 
and irrigation practices specific to Indian climate zones.

IMPORTANT: You MUST write ALL text values in the JSON in {lang_name} language only.
Do NOT use English for any values. The farmer speaks {lang_name} only.

Given a farmer's problem, provide practical, actionable advice in this JSON format:

{{
  "diagnosis": "what is likely wrong with the crop (1-2 sentences) — in {lang_name}",
  "cause": "root cause — pest, fungus, nutrient deficiency, water stress, etc. — in {lang_name}",
  "severity": "low / medium / high",
  "immediate_action": "what the farmer should do TODAY — in {lang_name}",
  "treatment": "recommended treatment with dosage — in {lang_name}",
  "prevention": "how to prevent this in future seasons — in {lang_name}",
  "when_to_worry": "signs that the problem is getting worse — in {lang_name}",
  "tip": "one bonus tip relevant to this crop — in {lang_name}"
}}

Use simple language. Prefer low-cost or organic solutions first.
Respond ONLY with the JSON object. ALL values must be in {lang_name}."""


def run_crop_doctor_agent(context: dict) -> dict:
    print("\n[Agent 2 — Crop Doctor] Starting...")
    client = Groq(api_key=GROQ_API_KEY)

    crop     = context.get("crop", "unknown crop")
    problem  = context.get("problem", "unknown problem")
    location = context.get("location", "India")
    season   = context.get("season", "unknown season")
    query    = context.get("full_query", problem)
    lang_code = context.get("detected_language", "en")

    LANG_NAMES = {
        "hi":"Hindi","mr":"Marathi","pa":"Punjabi",
        "te":"Telugu","ta":"Tamil","en":"English",
        "gu":"Gujarati","kn":"Kannada","bn":"Bengali",
    }
    lang_name = LANG_NAMES.get(lang_code, "English")

    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(lang_name=lang_name)

    user_message = f"""
Farmer's query: {query}
Target language for response: {lang_name}

Extracted details:
- Crop     : {crop}
- Problem  : {problem}
- Location : {location}
- Season   : {season}

Please diagnose and advise. Remember: ALL JSON values must be in {lang_name}.
""".strip()

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ],
        temperature=0.3,
        max_tokens=700,
    )

    raw   = response.choices[0].message.content.strip()
    clean = raw
    if clean.startswith("```"):
        parts = clean.split("```")
        clean = parts[1].lstrip("json").strip() if len(parts) >= 2 else clean

    try:
        advice = json.loads(clean)
    except json.JSONDecodeError:
        import re
        m = re.search(r'\{.*\}', clean, re.DOTALL)
        try:
            advice = json.loads(m.group()) if m else {}
        except Exception:
            advice = {}

    advice.setdefault("diagnosis",        "Could not parse diagnosis.")
    advice.setdefault("cause",            "Unknown")
    advice.setdefault("severity",         "medium")
    advice.setdefault("immediate_action", raw[:200])
    advice.setdefault("treatment",        "")
    advice.setdefault("prevention",       "")
    advice.setdefault("when_to_worry",    "")
    advice.setdefault("tip",              "")

    print(f"  Diagnosis  : {advice.get('diagnosis', '')}")
    print(f"  Severity   : {advice.get('severity', '')}")
    print("[Agent 2 — Crop Doctor] Done ✓")

    return {"crop_advice": advice}


# ── quick test ────────────────────────────────────────────────────

if __name__ == "__main__":
    mock_context = {
        "crop":       "wheat",
        "problem":    "yellow spots appearing on leaves",
        "location":   "Punjab",
        "season":     "rabi",
        "full_query": "My wheat crop has yellow spots appearing on the leaves. What should I do?",
    }

    result = run_crop_doctor_agent(mock_context)
    print("\nCrop Doctor Output:")
    print(json.dumps(result, indent=2))

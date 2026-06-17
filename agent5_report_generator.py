# ─────────────────────────────────────────────────────────────────
#  Agent 5 — Report Generator
#
#  WHAT IT DOES:
#    Takes outputs from all 4 previous agents and uses Groq to
#    merge them into one clean, simple, farmer-friendly advisory
#    report. Then optionally converts to audio using gTTS.
#
#  INPUT  : all agent outputs combined
#  OUTPUT : final_report (text) + audio file path (optional)
# ─────────────────────────────────────────────────────────────────

import json
import os
from groq import Groq
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import GROQ_API_KEY, GROQ_MODEL, OUTPUT_DIR

# Language code → gTTS language code mapping
LANG_TO_GTTS = {
    "hi": "hi",   # Hindi
    "mr": "mr",   # Marathi
    "pa": "pa",   # Punjabi
    "te": "te",   # Telugu
    "ta": "ta",   # Tamil
    "en": "en",   # English
}


REPORT_PROMPT_TEMPLATE = """You are a helpful farming advisor writing a clear, simple 
advisory report for a rural Indian farmer.

CRITICAL: Write the ENTIRE report in {lang_name} language only.
Do NOT mix English with {lang_name}. Every single word must be in {lang_name}.
The farmer only understands {lang_name}.

Write a unified report in this format (translate the headings too):

---
🌾 [Farming Advisory Report heading in {lang_name}]
---

📋 [Your Situation heading]:
[1-2 sentences summarizing the farmer's query — in {lang_name}]

🌿 [Crop Advice heading]:
• [diagnosis point — in {lang_name}]
• [treatment point — in {lang_name}]
• [what to do today — in {lang_name}]

📈 [Market Advice heading]:
• [current price info — in {lang_name}]
• [best time to sell — in {lang_name}]
• [one market tip — in {lang_name}]

🌤️ [Weather Advice heading]:
• [weather impact on crop — in {lang_name}]
• [irrigation advice — in {lang_name}]
• [spray window — in {lang_name}]

⚠️ [Urgent Actions heading]:
1. [action 1 — in {lang_name}]
2. [action 2 — in {lang_name}]
3. [action 3 — in {lang_name}]

💡 [Bonus Tip heading]:
[One helpful bonus tip — in {lang_name}]
---

Write in simple language a farmer can understand.
EVERY word must be in {lang_name}. Do NOT use English anywhere."""


def generate_report(all_outputs: dict) -> str:
    client = Groq(api_key=GROQ_API_KEY)

    context        = all_outputs.get("translator", {})
    crop_advice    = all_outputs.get("crop_doctor", {}).get("crop_advice", {})
    market_advice  = all_outputs.get("market_advisor", {}).get("market_advice", {})
    weather_advice = all_outputs.get("weather_advisor", {}).get("weather_advice", {})

    lang_code = context.get("detected_language", "en")
    LANG_NAMES = {
        "hi":"Hindi","mr":"Marathi","pa":"Punjabi",
        "te":"Telugu","ta":"Tamil","en":"English",
        "gu":"Gujarati","kn":"Kannada","bn":"Bengali",
    }
    lang_name = LANG_NAMES.get(lang_code, "English")
    system_prompt = REPORT_PROMPT_TEMPLATE.format(lang_name=lang_name)

    user_message = f"""
FARMER QUERY:
- Target language: {lang_name}
- Crop: {context.get("crop", "unknown")}
- Problem: {context.get("problem", "unknown")}
- Location: {context.get("location", "unknown")}
- Full query: {context.get("full_query", "")}

CROP DOCTOR ADVICE:
{json.dumps(crop_advice, indent=2, ensure_ascii=False)}

MARKET ADVISOR ADVICE:
{json.dumps(market_advice, indent=2, ensure_ascii=False)}

WEATHER ADVISOR ADVICE:
{json.dumps(weather_advice, indent=2, ensure_ascii=False)}

Write the complete farming advisory report in {lang_name} only.
""".strip()

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ],
        temperature=0.4,
        max_tokens=1200,
    )

    return response.choices[0].message.content.strip()


def text_to_audio(text: str, lang_code: str, filename: str) -> str | None:
    """
    Converts report text to audio using gTTS.
    Returns the audio file path or None if gTTS is unavailable.
    """
    try:
        from gtts import gTTS

        gtts_lang = LANG_TO_GTTS.get(lang_code, "en")

        # gTTS works best with shorter text — use first 1000 chars for audio
        short_text = text[:1000]

        tts = gTTS(text=short_text, lang=gtts_lang, slow=False)
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        audio_path = os.path.join(OUTPUT_DIR, filename)
        tts.save(audio_path)
        print(f"  Audio saved: {audio_path}")
        return audio_path

    except ImportError:
        print("  [Report] gTTS not installed — skipping audio. Run: pip install gTTS")
        return None
    except Exception as e:
        print(f"  [Report] Audio generation failed: {e}")
        return None


def save_report(report_text: str, filename: str) -> str:
    """Saves the text report to the outputs folder."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(report_text)
    print(f"  Report saved: {path}")
    return path


def run_report_generator_agent(all_outputs: dict, generate_audio: bool = True) -> dict:
    """
    Agent 5: Merges all advice into a final report + optional audio.

    Args:
        all_outputs:     Combined dict of all previous agent outputs
        generate_audio:  Whether to generate a gTTS audio file

    Returns:
        {
            "final_report": full text report,
            "report_path":  path to saved .txt file,
            "audio_path":   path to .mp3 file (or None),
        }
    """
    print("\n[Agent 5 — Report Generator] Starting...")

    # Generate the report text
    report_text = generate_report(all_outputs)
    print("  Report generated ✓")

    # Save text report
    crop = all_outputs.get("translator", {}).get("crop", "crop").replace(" ", "_")
    report_path = save_report(report_text, f"report_{crop}.txt")

    # Generate audio
    audio_path = None
    if generate_audio:
        lang = all_outputs.get("translator", {}).get("detected_language", "en")
        audio_path = text_to_audio(report_text, lang, f"report_{crop}.mp3")

    print("[Agent 5 — Report Generator] Done ✓")

    return {
        "final_report": report_text,
        "report_path":  report_path,
        "audio_path":   audio_path,
    }


# ── quick test ────────────────────────────────────────────────────

if __name__ == "__main__":
    mock_all_outputs = {
        "translator": {
            "detected_language": "hi",
            "crop":     "wheat",
            "problem":  "yellow spots on leaves",
            "location": "Punjab",
            "season":   "rabi",
            "full_query": "My wheat crop has yellow spots. What should I do?",
        },
        "crop_doctor": {
            "crop_advice": {
                "diagnosis":        "Yellow rust (Puccinia striiformis) — a common fungal disease",
                "cause":            "Fungal infection favored by cool, moist weather",
                "severity":         "medium",
                "immediate_action": "Spray Propiconazole 25% EC at 0.1% concentration immediately",
                "treatment":        "Propiconazole or Tebuconazole fungicide, 2 sprays 15 days apart",
                "prevention":       "Use resistant varieties like HD-2967 next season",
                "when_to_worry":    "If more than 30% leaves are affected",
                "tip":              "Early morning spraying is most effective",
            }
        },
        "market_advisor": {
            "market_advice": {
                "current_price_summary": "Wheat prices are currently around ₹2,100-2,200 per quintal",
                "price_trend":           "stable",
                "best_time_to_sell":     "After April when procurement begins at MSP",
                "which_market":          "Government procurement centers (mandis) for MSP guarantee",
                "negotiation_tip":       "Get your crop graded before selling",
                "watch_out":             "Private traders may offer below MSP — check government rates",
                "estimated_price_range": "₹2,015–2,200 per quintal",
            }
        },
        "weather_advisor": {
            "weather_advice": {
                "weather_summary":  "Mild temperatures this week with light rain on Day 3-4",
                "farming_impact":   "Humid conditions may worsen yellow rust — monitor closely",
                "irrigation_advice": "Skip irrigation this week due to expected rainfall",
                "spray_window":     "Day 1-2 are ideal for fungicide spray (dry and calm)",
                "harvest_window":   "Not applicable — crop not ready",
                "risk_alert":       "Rain on Day 3-4 may wash off any sprays applied after Day 2",
                "action_today":     "Spray fungicide today before rain arrives",
            }
        }
    }

    result = run_report_generator_agent(mock_all_outputs, generate_audio=False)
    print("\n" + "="*60)
    print("FINAL REPORT:")
    print("="*60)
    print(result["final_report"])
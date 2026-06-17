# ─────────────────────────────────────────────────────────────────
#  Agent 1 — Translator
#
#  WHAT IT DOES:
#    1. Detects the language of the farmer's raw input
#    2. Translates it to English
#    3. Uses Groq to extract a clean, structured "farm context"
#       (crop name, problem, location, season) from messy natural speech
#
#  INPUT  : raw farmer message (any language)
#  OUTPUT : dict with keys → translated_text, crop, problem, location, season
# ─────────────────────────────────────────────────────────────────

import json
from groq import Groq
from deep_translator import GoogleTranslator
from langdetect import detect
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import GROQ_API_KEY, GROQ_MODEL


# ── helpers ──────────────────────────────────────────────────────

def detect_and_translate(text: str) -> tuple[str, str]:
    """
    Detect language of text and translate to English.
    Returns (detected_language_code, english_text)
    """
    try:
        lang_code = detect(text)
    except Exception:
        lang_code = "en"

    if lang_code == "en":
        return "en", text

    try:
        translated = GoogleTranslator(source="auto", target="en").translate(text)
        return lang_code, translated
    except Exception as e:
        print(f"[Translator] Translation failed: {e}. Using original text.")
        return lang_code, text


def extract_farm_context(english_text: str, groq_client: Groq) -> dict:
    """
    Uses Groq LLM to extract structured farm context from raw translated text.
    Returns a dict: { crop, problem, location, season, full_query }
    """

    system_prompt = """You are an agricultural assistant that extracts structured information 
from farmers' queries. Given a farmer's message (already translated to English), 
extract the following fields as a JSON object:

{
  "crop": "name of the crop mentioned (e.g. wheat, rice, cotton) or 'unknown'",
  "problem": "short description of the problem or question (e.g. yellow leaves, pest attack, when to irrigate)",
  "location": "location or region if mentioned, else 'unknown'",
  "season": "season or month if mentioned (e.g. kharif, rabi, June) or 'unknown'",
  "full_query": "a clean, grammatically correct English version of their full question"
}

Respond ONLY with the JSON object. No explanation, no markdown, no extra text."""

    user_message = f"Farmer's message: {english_text}"

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ],
        temperature=0.2,
        max_tokens=300,
    )

    raw = response.choices[0].message.content.strip()

    try:
        context = json.loads(raw)
    except json.JSONDecodeError:
        # Fallback: return a basic structure if JSON parsing fails
        context = {
            "crop":       "unknown",
            "problem":    english_text,
            "location":   "unknown",
            "season":     "unknown",
            "full_query": english_text,
        }

    return context


# ── main agent function ───────────────────────────────────────────

def run_translator_agent(raw_input: str) -> dict:
    """
    Main entry point for Agent 1.

    Args:
        raw_input: Farmer's message in any language

    Returns:
        {
            "original_text":     original input,
            "detected_language": ISO language code,
            "translated_text":   English translation,
            "crop":              extracted crop name,
            "problem":           extracted problem summary,
            "location":          extracted location,
            "season":            extracted season,
            "full_query":        clean English query for downstream agents,
        }
    """
    print("\n[Agent 1 — Translator] Starting...")

    client = Groq(api_key=GROQ_API_KEY)

    # Step 1: Detect + translate
    lang_code, english_text = detect_and_translate(raw_input)
    print(f"  Detected language : {lang_code}")
    print(f"  Translated text   : {english_text}")

    # Step 2: Extract farm context using LLM
    context = extract_farm_context(english_text, client)
    print(f"  Extracted context : {context}")

    # Step 3: Build final output
    result = {
        "original_text":     raw_input,
        "detected_language": lang_code,
        "translated_text":   english_text,
        **context,           # merge crop, problem, location, season, full_query
    }

    print("[Agent 1 — Translator] Done ✓")
    return result


# ── quick test ────────────────────────────────────────────────────

if __name__ == "__main__":
    # Test with a Hindi input
    test_inputs = [
        "मेरी गेहूं की फसल में पीले धब्बे आ रहे हैं, क्या करूं?",   # Hindi
        "My cotton crop has white flies, what pesticide should I use?",  # English
        "ਮੇਰੀ ਕਣਕ ਦੀ ਫ਼ਸਲ ਨੂੰ ਪਾਣੀ ਕਦੋਂ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ?",             # Punjabi
    ]

    for inp in test_inputs:
        print("\n" + "="*60)
        print(f"INPUT: {inp}")
        output = run_translator_agent(inp)
        print(f"OUTPUT:\n{json.dumps(output, ensure_ascii=False, indent=2)}")

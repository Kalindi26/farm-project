# ─────────────────────────────────────────────────────────────────
#  Agent 3 — Market Advisor
#
#  Uses data.gov.in official API (free, no scraping) for real
#  mandi prices, then Groq for market advice in farmer's language.
#
#  FREE API KEY: https://data.gov.in/user/register
#  Add to config.py:  DATA_GOV_API_KEY = "your_key_here"
# ─────────────────────────────────────────────────────────────────

import json, re
import requests
from groq import Groq
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import GROQ_API_KEY, GROQ_MODEL

# Try to import the data.gov API key — gracefully fallback if missing
try:
    from config import DATA_GOV_API_KEY
except ImportError:
    DATA_GOV_API_KEY = None

# data.gov.in resource ID for current daily mandi prices
DATA_GOV_RESOURCE_ID = "9ef84268-d588-465a-a308-a864a43d0070"
DATA_GOV_API_URL     = "https://api.data.gov.in/resource/" + DATA_GOV_RESOURCE_ID

LANG_NAMES = {
    "hi":"Hindi","mr":"Marathi","pa":"Punjabi",
    "te":"Telugu","ta":"Tamil","en":"English",
    "gu":"Gujarati","kn":"Kannada","bn":"Bengali",
}

# Commodity name normalisation for the API
CROP_MAP = {
    "wheat":"Wheat","rice":"Rice","paddy":"Paddy","cotton":"Cotton",
    "maize":"Maize","soybean":"Soyabean","onion":"Onion","tomato":"Tomato",
    "potato":"Potato","sugarcane":"Sugarcane","groundnut":"Groundnut",
    "mustard":"Mustard","garlic":"Garlic","ginger":"Ginger",
    "chilli":"Chilli","turmeric":"Turmeric","moong":"Moong",
    "urad":"Urad","arhar":"Arhar","gram":"Gram",
}


def fetch_mandi_prices(crop: str, state: str = "") -> list[dict]:
    """
    Fetches live mandi prices from data.gov.in official API.
    Returns list of {market, state, min_price, max_price, modal_price, date}
    """
    if not DATA_GOV_API_KEY:
        print("  [Market] No DATA_GOV_API_KEY in config.py — using LLM-only advice")
        return []

    commodity = CROP_MAP.get(crop.lower().strip(), crop.title())

    params = {
        "api-key":  DATA_GOV_API_KEY,
        "format":   "json",
        "limit":    "10",
        "filters[commodity]": commodity,
    }
    if state and state.lower() not in ("unknown", "india", ""):
        params["filters[state]"] = state.title()

    try:
        resp = requests.get(DATA_GOV_API_URL, params=params, timeout=10)
        data = resp.json()

        records = data.get("records", [])
        prices  = []
        for r in records[:8]:
            prices.append({
                "state":       r.get("state", ""),
                "market":      r.get("market", ""),
                "commodity":   r.get("commodity", commodity),
                "variety":     r.get("variety", ""),
                "min_price":   r.get("min_price", "—"),
                "max_price":   r.get("max_price", "—"),
                "modal_price": r.get("modal_price", "—"),
                "date":        r.get("arrival_date", ""),
            })
        print(f"  [Market] Got {len(prices)} live price records from data.gov.in")
        return prices

    except Exception as e:
        print(f"  [Market] data.gov.in fetch failed: {e}")
        return []


MARKET_PROMPT_TEMPLATE = """You are an agricultural market expert with deep knowledge 
of Indian commodity markets, mandi prices, and seasonal crop economics.

IMPORTANT: Respond with ALL text values in {lang_name} language only.

Given a crop, live mandi price data (if available), and farmer context, 
provide market advice in this JSON format:

{{
  "current_price_summary": "1-2 sentence summary of price situation — in {lang_name}",
  "price_trend": "rising / falling / stable — with brief reason in {lang_name}",
  "best_time_to_sell": "advice on when to sell — in {lang_name}",
  "which_market": "which mandi or market to target — in {lang_name}",
  "negotiation_tip": "one practical tip for better price — in {lang_name}",
  "watch_out": "one market risk to be aware of — in {lang_name}",
  "estimated_price_range": "expected price range per quintal in INR (numbers only, like 2000-2500 INR/quintal)"
}}

If no live price data, give general seasonal advice for Indian markets.
Respond ONLY with the JSON object. ALL values must be in {lang_name}."""


def run_market_advisor_agent(context: dict) -> dict:
    print("\n[Agent 3 — Market Advisor] Starting...")

    crop      = context.get("crop", "wheat")
    location  = context.get("location", "")
    lang_code = context.get("detected_language", "en")
    lang_name = LANG_NAMES.get(lang_code, "English")

    # Fetch live prices from data.gov.in
    prices     = fetch_mandi_prices(crop, location)
    price_text = json.dumps(prices, indent=2) if prices else "No live mandi data available."

    client  = Groq(api_key=GROQ_API_KEY)
    prompt  = MARKET_PROMPT_TEMPLATE.format(lang_name=lang_name)

    user_message = f"""
Crop     : {crop}
Region   : {location}
Season   : {context.get("season", "unknown")}
Problem  : {context.get("problem", "market query")}
Target language: {lang_name}

Live mandi price data (data.gov.in):
{price_text}

Provide market advice. ALL JSON values must be in {lang_name}.
""".strip()

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user",   "content": user_message},
        ],
        temperature=0.3,
        max_tokens=500,
    )

    raw   = response.choices[0].message.content.strip()
    clean = raw
    if clean.startswith("```"):
        parts = clean.split("```")
        clean = parts[1].lstrip("json").strip() if len(parts) >= 2 else clean

    try:
        advice = json.loads(clean)
    except json.JSONDecodeError:
        m = re.search(r'\{.*\}', clean, re.DOTALL)
        try:
            advice = json.loads(m.group()) if m else {}
        except Exception:
            advice = {}

    advice.setdefault("current_price_summary", raw[:200])
    advice.setdefault("price_trend",           "stable")
    advice.setdefault("best_time_to_sell",     "")
    advice.setdefault("which_market",          "")
    advice.setdefault("negotiation_tip",       "")
    advice.setdefault("watch_out",             "")
    advice.setdefault("estimated_price_range", "")

    print(f"  Price trend: {advice.get('price_trend','N/A')}")
    print("[Agent 3 — Market Advisor] Done ✓")

    return {
        "market_data":   prices,
        "market_advice": advice,
    }

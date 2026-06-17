# ─────────────────────────────────────────────────────────────────
#  Agent 4 — Weather Advisor
#
#  WHAT IT DOES:
#    Fetches real 7-day weather forecast from Open-Meteo (free, no
#    API key needed) and uses Groq to translate raw weather data
#    into actionable farming advice for the specific crop.
#
#  INPUT  : context dict from Agent 1 + lat/lon
#  OUTPUT : dict with raw weather data + farming weather advice
# ─────────────────────────────────────────────────────────────────

import json
import requests
from groq import Groq
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import GROQ_API_KEY, GROQ_MODEL, DEFAULT_LAT, DEFAULT_LON, WEATHER_API_URL

# State → approximate lat/lon mapping for Indian states
STATE_COORDS = {
    "punjab":         (31.1471, 75.3412),
    "haryana":        (29.0588, 76.0856),
    "uttar pradesh":  (26.8467, 80.9462),
    "madhya pradesh": (22.9734, 78.6569),
    "chhattisgarh":   (21.2787, 81.8661),
    "maharashtra":    (19.7515, 75.7139),
    "rajasthan":      (27.0238, 74.2179),
    "gujarat":        (22.2587, 71.1924),
    "karnataka":      (15.3173, 75.7139),
    "andhra pradesh": (15.9129, 79.7400),
    "telangana":      (18.1124, 79.0193),
    "west bengal":    (22.9868, 87.8550),
    "bihar":          (25.0961, 85.3131),
    "odisha":         (20.9517, 85.0985),
}


def get_coordinates(location: str) -> tuple[float, float]:
    """Maps a location string to lat/lon. Falls back to Raipur if unknown."""
    loc = location.lower().strip()
    for state, coords in STATE_COORDS.items():
        if state in loc:
            return coords
    return (DEFAULT_LAT, DEFAULT_LON)


def fetch_weather(lat: float, lon: float) -> dict:
    """
    Fetches 7-day weather forecast from Open-Meteo.
    Returns simplified daily summary.
    """
    params = {
        "latitude":        lat,
        "longitude":       lon,
        "daily":           [
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_sum",
            "windspeed_10m_max",
            "weathercode",
        ],
        "forecast_days":   7,
        "timezone":        "Asia/Kolkata",
    }

    try:
        resp = requests.get(WEATHER_API_URL, params=params, timeout=10)
        data = resp.json()

        daily = data.get("daily", {})
        days = []
        dates      = daily.get("time", [])
        temp_max   = daily.get("temperature_2m_max", [])
        temp_min   = daily.get("temperature_2m_min", [])
        rain       = daily.get("precipitation_sum", [])
        wind       = daily.get("windspeed_10m_max", [])

        for i in range(len(dates)):
            days.append({
                "date":     dates[i],
                "temp_max": temp_max[i] if i < len(temp_max) else None,
                "temp_min": temp_min[i] if i < len(temp_min) else None,
                "rain_mm":  rain[i]     if i < len(rain)     else None,
                "wind_kmh": wind[i]     if i < len(wind)     else None,
            })

        return {
            "location": f"{lat},{lon}",
            "forecast": days,
            "summary": {
                "total_rain_7d":  round(sum(r for r in rain if r), 1),
                "avg_temp_max":   round(sum(t for t in temp_max if t) / max(len(temp_max), 1), 1),
                "rainy_days":     sum(1 for r in rain if r and r > 1),
            }
        }

    except Exception as e:
        print(f"  [Weather] Open-Meteo fetch failed: {e}")
        return {"forecast": [], "summary": {}}


LANG_NAMES = {
    "hi":"Hindi","mr":"Marathi","pa":"Punjabi",
    "te":"Telugu","ta":"Tamil","en":"English",
    "gu":"Gujarati","kn":"Kannada","bn":"Bengali",
}

WEATHER_PROMPT_TEMPLATE = """You are an agricultural weather expert who translates 
weather forecasts into practical farming advice for Indian farmers.

IMPORTANT: Write ALL text values in {lang_name} language only.

Given a 7-day weather forecast and the farmer's crop/problem context, provide 
advice in this JSON format:

{{
  "weather_summary": "plain summary of the upcoming week — in {lang_name}",
  "farming_impact": "how this weather will affect the specific crop — in {lang_name}",
  "irrigation_advice": "should they irrigate more, less, or hold off? Why? — in {lang_name}",
  "spray_window": "best days to spray pesticide/fertilizer — in {lang_name}",
  "harvest_window": "best days to harvest if applicable — in {lang_name}",
  "risk_alert": "any weather risk to watch (heat, rain, frost, humidity) — in {lang_name}",
  "action_today": "one specific thing to do today — in {lang_name}"
}}

Use Celsius and mm for units. Respond ONLY with the JSON object.
ALL values must be in {lang_name}."""


def run_weather_advisor_agent(context: dict) -> dict:
    """
    Agent 4: Fetches weather + gives crop-specific weather advice.

    Args:
        context: Output dict from Agent 1

    Returns:
        Dict with weather_data and weather_advice
    """
    print("\n[Agent 4 — Weather Advisor] Starting...")

    location  = context.get("location", "Chhattisgarh")
    crop      = context.get("crop", "unknown")
    lang_code = context.get("detected_language", "en")
    lang_name = LANG_NAMES.get(lang_code, "English")

    # Step 1: Resolve coordinates
    lat, lon = get_coordinates(location)
    print(f"  Coordinates for '{location}': ({lat}, {lon})")

    # Step 2: Fetch real weather data
    weather = fetch_weather(lat, lon)
    forecast_days = len(weather.get("forecast", []))
    print(f"  Got {forecast_days}-day forecast")

    # Step 3: Build weather summary for LLM
    forecast_text = json.dumps(weather.get("forecast", [])[:7], indent=2)
    summary       = weather.get("summary", {})

    client = Groq(api_key=GROQ_API_KEY)

    weather_prompt = WEATHER_PROMPT_TEMPLATE.format(lang_name=lang_name)

    user_message = f"""
Crop     : {crop}
Location : {location} (lat={lat}, lon={lon})
Problem  : {context.get("problem", "general farming query")}
Season   : {context.get("season", "unknown")}
Target language: {lang_name}

7-day weather forecast:
{forecast_text}

Weather summary:
- Total expected rainfall : {summary.get("total_rain_7d", "?")} mm
- Average max temperature : {summary.get("avg_temp_max", "?")} °C
- Number of rainy days    : {summary.get("rainy_days", "?")}

Give farming advice. ALL JSON values must be in {lang_name}.
""".strip()

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": weather_prompt},
            {"role": "user",   "content": user_message},
        ],
        temperature=0.3,
        max_tokens=500,
    )

    raw = response.choices[0].message.content.strip()

    # Strip markdown code fences if Groq wraps response in ```json ... ```
    clean = raw
    if clean.startswith("```"):
        clean = clean.split("```")[-2] if clean.count("```") >= 2 else clean
        clean = clean.lstrip("json").strip()

    try:
        advice = json.loads(clean)
    except json.JSONDecodeError:
        # Last resort: try to extract JSON object from anywhere in the string
        import re
        match = re.search(r'\{.*\}', clean, re.DOTALL)
        if match:
            try:
                advice = json.loads(match.group())
            except Exception:
                advice = {"weather_summary": raw, "farming_impact": raw,
                          "irrigation_advice": "", "spray_window": "",
                          "risk_alert": "", "action_today": ""}
        else:
            advice = {"weather_summary": raw, "farming_impact": raw,
                      "irrigation_advice": "", "spray_window": "",
                      "risk_alert": "", "action_today": ""}

    print(f"  Weather advice keys: {list(advice.keys())}")
    print(f"  farming_impact: {str(advice.get('farming_impact','MISSING'))[:60]}")
    print("[Agent 4 — Weather Advisor] Done ✓")

    return {
        "weather_data":   weather,
        "weather_advice": advice,
    }


# ── quick test ────────────────────────────────────────────────────

if __name__ == "__main__":
    mock_context = {
        "crop":     "wheat",
        "location": "Punjab",
        "season":   "rabi",
        "problem":  "yellow spots on leaves",
    }

    result = run_weather_advisor_agent(mock_context)
    print("\nWeather Advisor Output:")
    # Don't print full forecast array — just advice
    result_display = {
        "weather_summary": result["weather_data"].get("summary"),
        "weather_advice":  result["weather_advice"],
    }
    print(json.dumps(result_display, indent=2))
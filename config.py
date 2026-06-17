GROQ_API_KEY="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"


GROQ_MODEL   = GROQ_MODEL = "llama-3.3-70b-versatile"           # free & fast

# ─────────────────────────────────────────────
#  config.py  —  Central config for all agents
# ─────────────────────────────────────────────

# ── Groq (free LLM) ──────────────────────────
# Get free key at: https://console.groq.com

# ── data.gov.in (FREE official India mandi prices API) ──────────
# Step 1: Register free at  https://data.gov.in/user/register
# Step 2: Visit             https://data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070
# Step 3: Click "Get API"   and copy your key below
# This gives REAL daily mandi prices from 3000+ markets across India
DATA_GOV_API_KEY = "579b464db66ec23bdd00000152c150189d4d40fe43e6927bd4b66165"

# ── Open-Meteo (no API key needed — completely free) ─────────────
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

# ── Supported languages ──────────────────────────────────────────
SUPPORTED_LANGUAGES = {
    "hindi":   "hi",
    "marathi": "mr",
    "punjabi": "pa",
    "telugu":  "te",
    "tamil":   "ta",
    "english": "en",
}

# ── Default farm location (Raipur, Chhattisgarh) ─────────────────
DEFAULT_LAT = 21.25
DEFAULT_LON = 81.63

# ── Output folder ────────────────────────────────────────────────
OUTPUT_DIR = "outputs"
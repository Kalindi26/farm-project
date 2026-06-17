# ─────────────────────────────────────────────────────────────────
#  app.py  —  Kisan Mitra | Multilingual Farmer Advisory UI
#  Run: streamlit run app.py --theme.base=light
#  OR add .streamlit/config.toml (auto-created below)
# ─────────────────────────────────────────────────────────────────

import streamlit as st
import sys, os

# ── Force light theme by writing config before anything else ──────
config_dir  = os.path.join(os.path.dirname(__file__), ".streamlit")
config_file = os.path.join(config_dir, "config.toml")
os.makedirs(config_dir, exist_ok=True)
if not os.path.exists(config_file):
    with open(config_file, "w") as f:
        f.write('[theme]\nbase="light"\nbackgroundColor="#ffffff"\nprimaryColor="#2d6a4f"\ntextColor="#1a2e1f"\nfont="sans serif"\n')

sys.path.append(os.path.dirname(__file__))
from agents.agent1_translator        import run_translator_agent
from agents.agent2_crop_doctor       import run_crop_doctor_agent
from agents.agent3_market_advisor    import run_market_advisor_agent
from agents.agent4_weather_advisor   import run_weather_advisor_agent
from agents.agent5_report_generator  import run_report_generator_agent

st.set_page_config(page_title="Kisan Mitra 🌾", page_icon="🌾", layout="wide")

# ══════════════════════════════════════════════════════════════════
#  UI STRINGS
# ══════════════════════════════════════════════════════════════════
UI_TEXT = {
    "English": {
        "code":"en","flag":"🇬🇧",
        "app_title":"🌾 Kisan Mitra","app_subtitle":"Your AI-powered farming advisor — ask in any language",
        "select_lang_label":"🌐 Choose your language",
        "query_label":"🌱 What is your farming question?",
        "query_placeholder":"e.g. My wheat crop has yellow spots on the leaves. What should I do?",
        "examples":["🐛 My cotton has white flies","💧 When to irrigate wheat?","💰 Best time to sell onion?","🌾 Rice leaves turning yellow"],
        "btn_advice":"⚡ Get Farming Advice","btn_audio":"🔊 Generate audio",
        "loading":"🌱 Running advisory agents… please wait",
        "meta_crop":"🌿 Crop","meta_location":"📍 Location","meta_season":"📅 Season","meta_lang":"🌐 Language",
        "card_crop":"🌿 Crop Doctor","card_market":"📊 Market Advisor","card_weather":"🌤️ Weather Advisor",
        "label_diagnosis":"🔍 DIAGNOSIS","label_cause":"⚠️ CAUSE","label_today":"⚡ DO TODAY",
        "label_treatment":"💊 TREATMENT","label_prevention":"🛡️ PREVENTION","label_watchfor":"👁️ WATCH FOR",
        "label_tip":"💡 Bonus Tip","label_price_range":"💰 PRICE RANGE",
        "label_price_now":"📈 PRICE NOW","label_best_time":"🕐 BEST TIME TO SELL",
        "label_which_market":"🏪 WHICH MARKET","label_negotiate":"🤝 NEGOTIATE",
        "label_watchout":"⚠️ Watch Out",
        "label_rain":"🌧️ RAIN (7 DAYS)","label_avgtemp":"🌡️ AVG MAX TEMP","label_rainydays":"☔ RAINY DAYS",
        "label_impact":"🌾 IMPACT","label_irrigation":"💧 IRRIGATION","label_spray":"🌿 SPRAY DAY","label_alert":"⚠️ ALERT",
        "label_action":"⚡ Action Today",
        "report_title":"📋 Full Advisory Report","audio_title":"🔊 Listen to Report",
        "empty_title":"Ask your farming question above",
        "empty_sub":"Supports Hindi · Punjabi · Marathi · Telugu · Tamil · English",
        "sev_low":"LOW","sev_medium":"MEDIUM","sev_high":"HIGH",
    },
    "हिंदी": {
        "code":"hi","flag":"🇮🇳",
        "app_title":"🌾 किसान मित्र","app_subtitle":"आपका AI कृषि सलाहकार — किसी भी भाषा में पूछें",
        "select_lang_label":"🌐 अपनी भाषा चुनें",
        "query_label":"🌱 आपका खेती सम्बंधित सवाल क्या है?",
        "query_placeholder":"उदाहरण: मेरी गेहूं की फसल में पीले धब्बे आ रहे हैं, क्या करूं?",
        "examples":["🐛 गेहूं में पीले धब्बे","💧 कपास में सफेद मक्खी","💰 टमाटर में कीड़े","🌾 प्याज कब बेचें?"],
        "btn_advice":"⚡ कृषि सलाह लें","btn_audio":"🔊 ऑडियो बनाएं",
        "loading":"🌱 सलाहकार एजेंट चल रहे हैं… कृपया प्रतीक्षा करें",
        "meta_crop":"🌿 फसल","meta_location":"📍 स्थान","meta_season":"📅 मौसम","meta_lang":"🌐 भाषा",
        "card_crop":"🌿 फसल डॉक्टर","card_market":"📊 बाजार सलाहकार","card_weather":"🌤️ मौसम सलाहकार",
        "label_diagnosis":"🔍 निदान","label_cause":"⚠️ कारण","label_today":"⚡ आज करें",
        "label_treatment":"💊 उपचार","label_prevention":"🛡️ बचाव","label_watchfor":"👁️ सावधान रहें",
        "label_tip":"💡 अतिरिक्त सुझाव","label_price_range":"💰 मूल्य सीमा",
        "label_price_now":"📈 अभी मूल्य","label_best_time":"🕐 बेचने का सही समय",
        "label_which_market":"🏪 कौन सी मंडी","label_negotiate":"🤝 मोलभाव करें",
        "label_watchout":"⚠️ सावधान",
        "label_rain":"🌧️ वर्षा (7 दिन)","label_avgtemp":"🌡️ औसत तापमान","label_rainydays":"☔ बारिश के दिन",
        "label_impact":"🌾 प्रभाव","label_irrigation":"💧 सिंचाई","label_spray":"🌿 छिड़काव दिन","label_alert":"⚠️ चेतावनी",
        "label_action":"⚡ आज ही करें",
        "report_title":"📋 पूरी सलाह रिपोर्ट","audio_title":"🔊 रिपोर्ट सुनें",
        "empty_title":"ऊपर अपना खेती सम्बंधित सवाल पूछें","empty_sub":"हिंदी · पंजाबी · मराठी · तेलुगु · तमिल · अंग्रेजी में पूछें",
        "sev_low":"कम","sev_medium":"मध्यम","sev_high":"अधिक",
    },
    "ਪੰਜਾਬੀ": {
        "code":"pa","flag":"🇮🇳",
        "app_title":"🌾 ਕਿਸਾਨ ਮਿੱਤਰ","app_subtitle":"ਤੁਹਾਡਾ AI ਖੇਤੀ ਸਲਾਹਕਾਰ",
        "select_lang_label":"🌐 ਆਪਣੀ ਭਾਸ਼ਾ ਚੁਣੋ",
        "query_label":"🌱 ਤੁਹਾਡਾ ਖੇਤੀ ਸਵਾਲ ਕੀ ਹੈ?",
        "query_placeholder":"ਉਦਾਹਰਨ: ਮੇਰੀ ਕਣਕ ਵਿੱਚ ਪੀਲੇ ਧੱਬੇ ਆ ਰਹੇ ਹਨ, ਕੀ ਕਰਾਂ?",
        "examples":["🐛 ਕਣਕ ਵਿੱਚ ਪੀਲੇ ਧੱਬੇ","💧 ਕਪਾਹ ਵਿੱਚ ਚਿੱਟੀ ਮੱਖੀ","💰 ਕਣਕ ਨੂੰ ਪਾਣੀ ਕਦੋਂ?","🌾 ਪਿਆਜ਼ ਕਦੋਂ ਵੇਚਣਾ?"],
        "btn_advice":"⚡ ਖੇਤੀ ਸਲਾਹ ਲਓ","btn_audio":"🔊 ਆਡੀਓ ਬਣਾਓ",
        "loading":"🌱 ਸਲਾਹਕਾਰ ਚੱਲ ਰਹੇ ਹਨ… ਕਿਰਪਾ ਉਡੀਕ ਕਰੋ",
        "meta_crop":"🌿 ਫ਼ਸਲ","meta_location":"📍 ਸਥਾਨ","meta_season":"📅 ਮੌਸਮ","meta_lang":"🌐 ਭਾਸ਼ਾ",
        "card_crop":"🌿 ਫ਼ਸਲ ਡਾਕਟਰ","card_market":"📊 ਮੰਡੀ ਸਲਾਹਕਾਰ","card_weather":"🌤️ ਮੌਸਮ ਸਲਾਹਕਾਰ",
        "label_diagnosis":"🔍 ਨਿਦਾਨ","label_cause":"⚠️ ਕਾਰਨ","label_today":"⚡ ਅੱਜ ਕਰੋ",
        "label_treatment":"💊 ਇਲਾਜ","label_prevention":"🛡️ ਬਚਾਅ","label_watchfor":"👁️ ਸਾਵਧਾਨ",
        "label_tip":"💡 ਵਾਧੂ ਸੁਝਾਅ","label_price_range":"💰 ਅਨੁਮਾਨਿਤ ਕੀਮਤ",
        "label_price_now":"📈 ਹੁਣ ਕੀਮਤ","label_best_time":"🕐 ਵੇਚਣ ਦਾ ਸਮਾਂ",
        "label_which_market":"🏪 ਕਿਹੜੀ ਮੰਡੀ","label_negotiate":"🤝 ਮੁੱਲ-ਭਾਅ",
        "label_watchout":"⚠️ ਸਾਵਧਾਨ",
        "label_rain":"🌧️ ਮੀਂਹ (7 ਦਿਨ)","label_avgtemp":"🌡️ ਔਸਤ ਤਾਪਮਾਨ","label_rainydays":"☔ ਮੀਂਹ ਦੇ ਦਿਨ",
        "label_impact":"🌾 ਅਸਰ","label_irrigation":"💧 ਸਿੰਚਾਈ","label_spray":"🌿 ਛਿੜਕਾਅ ਦਿਨ","label_alert":"⚠️ ਚੇਤਾਵਨੀ",
        "label_action":"⚡ ਅੱਜ ਕਰੋ",
        "report_title":"📋 ਪੂਰੀ ਸਲਾਹ ਰਿਪੋਰਟ","audio_title":"🔊 ਰਿਪੋਰਟ ਸੁਣੋ",
        "empty_title":"ਉੱਪਰ ਆਪਣਾ ਖੇਤੀ ਸਵਾਲ ਪੁੱਛੋ","empty_sub":"ਹਿੰਦੀ · ਪੰਜਾਬੀ · ਮਰਾਠੀ · ਤੇਲਗੂ · ਤਮਿਲ · ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਪੁੱਛੋ",
        "sev_low":"ਘੱਟ","sev_medium":"ਦਰਮਿਆਨਾ","sev_high":"ਵੱਧ",
    },
    "मराठी": {
        "code":"mr","flag":"🇮🇳",
        "app_title":"🌾 किसान मित्र","app_subtitle":"तुमचा AI शेती सल्लागार",
        "select_lang_label":"🌐 तुमची भाषा निवडा",
        "query_label":"🌱 तुमचा शेतीविषयक प्रश्न काय आहे?",
        "query_placeholder":"उदा: माझ्या गव्हाच्या पानांवर पिवळे डाग येत आहेत, काय करावे?",
        "examples":["🐛 गव्हावर पिवळे डाग","💧 कापसावर पांढरी माशी","💰 कांदा कधी विकावा?","🌾 टोमॅटोवर किडे"],
        "btn_advice":"⚡ शेती सल्ला घ्या","btn_audio":"🔊 ऑडिओ तयार करा",
        "loading":"🌱 सल्लागार चालू आहेत… कृपया थांबा",
        "meta_crop":"🌿 पीक","meta_location":"📍 ठिकाण","meta_season":"📅 हंगाम","meta_lang":"🌐 भाषा",
        "card_crop":"🌿 पीक डॉक्टर","card_market":"📊 बाजार सल्लागार","card_weather":"🌤️ हवामान सल्लागार",
        "label_diagnosis":"🔍 निदान","label_cause":"⚠️ कारण","label_today":"⚡ आज करा",
        "label_treatment":"💊 उपचार","label_prevention":"🛡️ प्रतिबंध","label_watchfor":"👁️ सावधान राहा",
        "label_tip":"💡 अतिरिक्त टिप्स","label_price_range":"💰 अंदाजे किंमत",
        "label_price_now":"📈 आत्ता किंमत","label_best_time":"🕐 विकण्याची वेळ",
        "label_which_market":"🏪 कोणती बाजारपेठ","label_negotiate":"🤝 सौदेबाजी",
        "label_watchout":"⚠️ सावधान",
        "label_rain":"🌧️ पाऊस (७ दिवस)","label_avgtemp":"🌡️ सरासरी तापमान","label_rainydays":"☔ पावसाचे दिवस",
        "label_impact":"🌾 परिणाम","label_irrigation":"💧 सिंचन","label_spray":"🌿 फवारणी दिवस","label_alert":"⚠️ इशारा",
        "label_action":"⚡ आज करा",
        "report_title":"📋 संपूर्ण सल्ला अहवाल","audio_title":"🔊 अहवाल ऐका",
        "empty_title":"वरती तुमचा शेतीविषयक प्रश्न विचारा","empty_sub":"हिंदी · पंजाबी · मराठी · तेलुगू · तमिळ · इंग्रजी मध्ये विचारा",
        "sev_low":"कमी","sev_medium":"मध्यम","sev_high":"जास्त",
    },
    "తెలుగు": {
        "code":"te","flag":"🇮🇳",
        "app_title":"🌾 కిసాన్ మిత్ర","app_subtitle":"మీ AI వ్యవసాయ సలహాదారు",
        "select_lang_label":"🌐 మీ భాషను ఎంచుకోండి",
        "query_label":"🌱 మీ వ్యవసాయ ప్రశ్న ఏమిటి?",
        "query_placeholder":"ఉదా: నా గోధుమ పంటలో పసుపు మచ్చలు వస్తున్నాయి, ఏమి చేయాలి?",
        "examples":["🐛 గోధుమలో పసుపు మచ్చలు","💧 పత్తిలో తెల్ల పురుగు","💰 టొమాటోలో పురుగులు","🌾 ఉల్లిపాయలు ఎప్పుడు అమ్మాలి?"],
        "btn_advice":"⚡ వ్యవసాయ సలహా పొందండి","btn_audio":"🔊 ఆడియో తయారు చేయండి",
        "loading":"🌱 సలహాదారులు పని చేస్తున్నారు… దయచేసి వేచి ఉండండి",
        "meta_crop":"🌿 పంట","meta_location":"📍 స్థానం","meta_season":"📅 సీజన్","meta_lang":"🌐 భాష",
        "card_crop":"🌿 పంట డాక్టర్","card_market":"📊 మార్కెట్ సలహాదారు","card_weather":"🌤️ వాతావరణ సలహాదారు",
        "label_diagnosis":"🔍 నిర్ధారణ","label_cause":"⚠️ కారణం","label_today":"⚡ ఈరోజు చేయండి",
        "label_treatment":"💊 చికిత్స","label_prevention":"🛡️ నివారణ","label_watchfor":"👁️ జాగ్రత్తగా ఉండండి",
        "label_tip":"💡 అదనపు చిట్కా","label_price_range":"💰 అంచనా ధర పరిధి",
        "label_price_now":"📈 ప్రస్తుత ధర","label_best_time":"🕐 అమ్మే సమయం",
        "label_which_market":"🏪 ఏ మార్కెట్","label_negotiate":"🤝 బేరసారాలు",
        "label_watchout":"⚠️ జాగ్రత్త",
        "label_rain":"🌧️ వర్షం (7 రోజులు)","label_avgtemp":"🌡️ సగటు ఉష్ణోగ్రత","label_rainydays":"☔ వర్షం రోజులు",
        "label_impact":"🌾 ప్రభావం","label_irrigation":"💧 నీటిపారుదల","label_spray":"🌿 పిచికారీ రోజు","label_alert":"⚠️ హెచ్చరిక",
        "label_action":"⚡ ఈరోజు చేయండి",
        "report_title":"📋 పూర్తి సలహా నివేదిక","audio_title":"🔊 నివేదిక వినండి",
        "empty_title":"పైన మీ వ్యవసాయ ప్రశ్న అడగండి","empty_sub":"హిందీ · పంజాబీ · మరాఠీ · తెలుగు · తమిళం · ఇంగ్లీషులో అడగండి",
        "sev_low":"తక్కువ","sev_medium":"మధ్యస్థం","sev_high":"అధికం",
    },
    "தமிழ்": {
        "code":"ta","flag":"🇮🇳",
        "app_title":"🌾 கிசான் மித்ரா","app_subtitle":"உங்கள் AI விவசாய ஆலோசகர்",
        "select_lang_label":"🌐 உங்கள் மொழியை தேர்ந்தெடுக்கவும்",
        "query_label":"🌱 உங்கள் விவசாய கேள்வி என்ன?",
        "query_placeholder":"உதா: என் கோதுமை பயிரில் மஞ்சள் புள்ளிகள் வருகின்றன, என்ன செய்வது?",
        "examples":["🐛 கோதுமையில் மஞ்சள் புள்ளிகள்","💧 பருத்தியில் வெள்ளை ஈ","💰 தக்காளியில் பூச்சிகள்","🌾 வெங்காயம் எப்போது விற்கணும்?"],
        "btn_advice":"⚡ விவசாய ஆலோசனை பெறுங்கள்","btn_audio":"🔊 ஆடியோ உருவாக்கு",
        "loading":"🌱 ஆலோசகர்கள் இயங்குகிறார்கள்… தயவுசெய்து காத்திருங்கள்",
        "meta_crop":"🌿 பயிர்","meta_location":"📍 இடம்","meta_season":"📅 பருவம்","meta_lang":"🌐 மொழி",
        "card_crop":"🌿 பயிர் மருத்துவர்","card_market":"📊 சந்தை ஆலோசகர்","card_weather":"🌤️ வானிலை ஆலோசகர்",
        "label_diagnosis":"🔍 நோயறிதல்","label_cause":"⚠️ காரணம்","label_today":"⚡ இன்று செய்யுங்கள்",
        "label_treatment":"💊 சிகிச்சை","label_prevention":"🛡️ தடுப்பு","label_watchfor":"👁️ கவனமாக இருங்கள்",
        "label_tip":"💡 கூடுதல் குறிப்பு","label_price_range":"💰 மதிப்பிடப்பட்ட விலை",
        "label_price_now":"📈 தற்போதைய விலை","label_best_time":"🕐 விற்கும் நேரம்",
        "label_which_market":"🏪 எந்த சந்தை","label_negotiate":"🤝 பேரம்",
        "label_watchout":"⚠️ எச்சரிக்கை",
        "label_rain":"🌧️ மழை (7 நாட்கள்)","label_avgtemp":"🌡️ சராசரி வெப்பம்","label_rainydays":"☔ மழை நாட்கள்",
        "label_impact":"🌾 தாக்கம்","label_irrigation":"💧 நீர்ப்பாசனம்","label_spray":"🌿 தெளிப்பு நாள்","label_alert":"⚠️ எச்சரிக்கை",
        "label_action":"⚡ இன்று செய்யுங்கள்",
        "report_title":"📋 முழு ஆலோசனை அறிக்கை","audio_title":"🔊 அறிக்கையை கேளுங்கள்",
        "empty_title":"மேலே உங்கள் விவசாய கேள்வியை கேளுங்கள்","empty_sub":"இந்தி · பஞ்சாபி · மராத்தி · தெலுங்கு · தமிழ் · ஆங்கிலத்தில் கேளுங்கள்",
        "sev_low":"குறைவு","sev_medium":"நடுத்தரம்","sev_high":"அதிகம்",
    },
}

# ══════════════════════════════════════════════════════════════════
#  AGGRESSIVE LIGHT-MODE CSS
#  Forces white/light background on every Streamlit element
# ══════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@400;500;600&display=swap');

/* ── FORCE LIGHT BACKGROUND ON EVERYTHING ───────────────────── */
html, body,
.stApp,
.stApp > div,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > div,
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
[data-testid="block-container"],
.main, .main > div,
section.main, section[data-testid="stMain"],
div[data-testid="stVerticalBlock"],
.element-container,
.stMarkdown {
  background-color: #ffffff !important;
  background: #ffffff !important;
  color: #1a2e1f !important;
}

/* Sidebar (hide it cleanly) */
[data-testid="stSidebar"] { display: none !important; }

/* ── VARIABLES ──────────────────────────────────────────────── */
:root {
  --gd:    #1a4a2e;
  --gm:    #2d6a4f;
  --gl:    #40916c;
  --gpal:  #d8f3dc;
  --gpalf: #f0faf2;
  --text:  #1a2e1f;
  --tm:    #2d4a35;
  --ts:    #4a7a58;
  --bord:  #b7dfc4;
  --shad:  0 2px 16px rgba(26,74,46,0.10);
  --amberp:#fff8ed;
  --amberb:#fde68a;
  --r:     14px;
}

/* ── TYPOGRAPHY ─────────────────────────────────────────────── */
html, body, [class*="css"], .stMarkdown, p, span, div, label {
  font-family: 'DM Sans', sans-serif !important;
  color: #1a2e1f !important;
}

/* ── STREAMLIT CHROME ───────────────────────────────────────── */
#MainMenu, footer, header { visibility: hidden !important; }
.block-container { padding: 1.2rem 2.2rem 4rem !important; max-width: 1440px !important; }

/* ── SELECTBOX — force white bg, dark text ──────────────────── */
div[data-baseweb="select"],
div[data-baseweb="select"] > div,
div[data-baseweb="select"] input,
div[data-baseweb="popover"],
div[data-baseweb="popover"] ul,
div[data-baseweb="popover"] li {
  background-color: #ffffff !important;
  background: #ffffff !important;
  color: #1a2e1f !important;
  border-color: #b7dfc4 !important;
}
div[data-baseweb="select"] * { color: #1a2e1f !important; }
div[data-baseweb="select"] svg { fill: #2d6a4f !important; }

/* ── TEXTAREA ───────────────────────────────────────────────── */
.stTextArea, .stTextArea > div, .stTextArea > div > div {
  background: #ffffff !important;
}
.stTextArea textarea {
  background-color: #f5faf6 !important;
  color: #1a2e1f !important;
  border: 1.5px solid #b7dfc4 !important;
  border-radius: 12px !important;
  font-family: 'DM Sans', sans-serif !important;
  font-size: 1rem !important;
  padding: .9rem 1rem !important;
  line-height: 1.65 !important;
}
.stTextArea textarea::placeholder { color: #4a7a58 !important; opacity: 1 !important; }
.stTextArea textarea:focus {
  border-color: #40916c !important;
  box-shadow: 0 0 0 3px rgba(64,145,108,.15) !important;
  outline: none !important;
}
/* Hide the textarea label Streamlit inserts */
.stTextArea label { display: none !important; }

/* ── BUTTON ─────────────────────────────────────────────────── */
.stButton > button {
  background: linear-gradient(135deg, #1a4a2e, #2d6a4f) !important;
  color: #ffffff !important;
  border: none !important;
  border-radius: 12px !important;
  padding: .72rem 1.5rem !important;
  font-size: 1rem !important;
  font-weight: 600 !important;
  width: 100% !important;
  font-family: 'DM Sans', sans-serif !important;
  box-shadow: 0 3px 12px rgba(26,74,46,.25) !important;
  transition: all .2s !important;
}
.stButton > button:hover {
  background: linear-gradient(135deg, #2d6a4f, #40916c) !important;
  transform: translateY(-1px) !important;
}

/* ── CHECKBOX ───────────────────────────────────────────────── */
.stCheckbox, .stCheckbox label, .stCheckbox span {
  color: #1a2e1f !important;
  background: transparent !important;
}
.stCheckbox label { font-size: .9rem !important; }

/* ── SELECTBOX LABEL ────────────────────────────────────────── */
.stSelectbox label { color: #1a2e1f !important; background: transparent !important; }

/* ═══════════════════════════════════════════════════════════════
   CUSTOM COMPONENT STYLES
═══════════════════════════════════════════════════════════════ */

/* HERO */
.hero {
  background: linear-gradient(135deg, #1a4a2e 0%, #2d6a4f 60%, #40916c 100%);
  border-radius: 20px; padding: 2.2rem 3rem; margin-bottom: 1.6rem;
  display: flex; align-items: center; justify-content: space-between;
  box-shadow: 0 4px 30px rgba(26,74,46,.2);
}
.hero h1 {
  font-family: 'DM Serif Display', serif !important;
  font-size: 2.5rem !important; color: #ffffff !important;
  margin: 0 !important; line-height: 1.15 !important;
}
.hero p   { color: #b7dfc9 !important; margin: .4rem 0 0 !important; font-size: 1rem !important; }
.hero-badge {
  display: inline-block; margin-top: .7rem;
  background: rgba(255,255,255,.14); border: 1.5px solid rgba(255,255,255,.25);
  border-radius: 50px; padding: .3rem .9rem; font-size: .78rem; color: #d8f3dc !important;
}

/* LANG ROW */
.lang-row {
  background: #ffffff; border: 1.5px solid #b7dfc4; border-radius: 14px;
  padding: .9rem 1.4rem; margin-bottom: 1.4rem;
  display: flex; align-items: center; gap: 1rem;
  box-shadow: var(--shad);
}
.lang-lbl {
  font-size: .76rem; font-weight: 700; text-transform: uppercase;
  letter-spacing: .08em; color: #4a7a58 !important; white-space: nowrap;
}

/* INPUT CARD */
.icard {
  background: #ffffff; border: 1.5px solid #b7dfc4; border-radius: var(--r);
  padding: 1.5rem 1.8rem; box-shadow: var(--shad); margin-bottom: 1.5rem;
}
.icard-lbl { font-size: 1rem; font-weight: 600; color: #1a2e1f !important; margin-bottom: .3rem; display: block; }
.icard-sub { font-size: .82rem; color: #4a7a58 !important; margin-bottom: .6rem; display: block; }

/* Example chips */
.exw  { display: flex; flex-wrap: wrap; gap: .4rem; margin: .3rem 0 .85rem; }
.exc  {
  background: #f0faf2; border: 1.5px solid #d8f3dc; border-radius: 50px;
  padding: .3rem .85rem; font-size: .8rem; color: #2d6a4f !important; font-weight: 500;
}

/* META PILLS */
.metarow { display: flex; gap: .7rem; flex-wrap: wrap; margin: 1rem 0 1.6rem; }
.mpill {
  background: #ffffff; border: 1.5px solid #b7dfc4; border-radius: 50px;
  padding: .4rem 1rem .4rem .8rem; display: flex; align-items: center; gap: .5rem;
  box-shadow: 0 1px 5px rgba(26,74,46,.07);
}
.mpill .mk { font-size: .67rem; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; color: #4a7a58 !important; }
.mpill .mv { font-size: .91rem; font-weight: 600; color: #1a4a2e !important; }

/* ADVISOR CARDS */
.acard {
  background: #ffffff; border: 1.5px solid #b7dfc4;
  border-radius: var(--r); padding: 1.3rem 1.5rem 1.6rem;
  box-shadow: var(--shad); height: 100%;
}
.acard-crop   { border-top: 3px solid #40916c; }
.acard-market { border-top: 3px solid #e07c24; }
.acard-weather{ border-top: 3px solid #2475b0; }
.acard-title {
  font-family: 'DM Serif Display', serif !important;
  font-size: 1.1rem !important; color: #1a2e1f !important;
  margin: 0 0 .9rem !important; display: flex; align-items: center;
  gap: .45rem; flex-wrap: wrap; padding-bottom: .75rem;
  border-bottom: 1px solid #d8f3dc;
}

/* BADGES */
.badge { display: inline-block; border-radius: 50px; padding: .16rem .65rem; font-size: .67rem; font-weight: 700; text-transform: uppercase; letter-spacing: .07em; }
.bl { background: #d4edda; color: #1a5c2a !important; }
.bm { background: #fff3cd; color: #7c4e00 !important; }
.bh { background: #f8d7da; color: #7c1a1a !important; }

/* ADVICE ROWS */
.ar   { display: flex; gap: .85rem; margin-bottom: .65rem; align-items: flex-start; }
.ak   { font-size: .67rem; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; color: #40916c !important; min-width: 90px; padding-top: .13rem; flex-shrink: 0; line-height: 1.4; }
.av   { font-size: .9rem; color: #2d4a35 !important; line-height: 1.65; }
.adiv { border: none; border-top: 1px solid #eaf4ec; margin: 0 0 .65rem; }

/* TIP BOX (green) */
.tipbox { background: #f0faf2; border: 1.5px solid #d8f3dc; border-radius: 10px; padding: .85rem 1rem; margin-top: .9rem; }
.tipbox h4 { font-size: .7rem; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; color: #2d6a4f !important; margin: 0 0 .4rem !important; }
.tipbox p  { font-size: .87rem; color: #1a4a2e !important; margin: 0 !important; line-height: 1.55; }

/* ALERT BOX (amber) */
.abox { background: #fff8ed; border: 1.5px solid #fde68a; border-radius: 10px; padding: .85rem 1rem; margin-top: .9rem; }
.abox h4 { font-size: .7rem; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; color: #92400e !important; margin: 0 0 .4rem !important; }
.abox p  { font-size: .87rem; color: #78350f !important; margin: 0 !important; line-height: 1.55; }

/* MARKET HIGHLIGHT */
.mkhi { background: #f0faf2; border: 1.5px solid #d8f3dc; border-radius: 10px; padding: .8rem 1rem; margin-bottom: .9rem; }
.mkhi .plbl  { font-size: .67rem; text-transform: uppercase; letter-spacing: .06em; color: #4a7a58 !important; }
.mkhi .price { font-size: 1.35rem; font-weight: 700; color: #1a4a2e !important; }

/* WEATHER STATS */
.wstats { display: flex; gap: .55rem; margin-bottom: 1rem; }
.wstat  { flex: 1; background: #f5faf6; border: 1px solid #b7dfc4; border-radius: 10px; padding: .62rem .4rem; text-align: center; }
.wstat .sv { font-size: 1.15rem; font-weight: 700; color: #1a4a2e !important; display: block; }
.wstat .sl { font-size: .61rem; text-transform: uppercase; letter-spacing: .05em; color: #4a7a58 !important; }

/* DAY FORECAST */
.dayrow { display: flex; gap: .4rem; overflow-x: auto; margin-bottom: 1rem; padding-bottom: 3px; }
.dayc   { min-width: 62px; background: #f5faf6; border: 1px solid #b7dfc4; border-radius: 10px; padding: .5rem .3rem; text-align: center; flex-shrink: 0; }
.dayc .ddate { font-size: .6rem;  color: #4a7a58 !important; }
.dayc .dicon { font-size: .95rem; }
.dayc .dtemp { font-size: .82rem; font-weight: 600; color: #1a2e1f !important; }
.dayc .drain { font-size: .68rem; color: #2475b0 !important; }

/* REPORT */
.reptitle { font-family: 'DM Serif Display', serif !important; font-size: 1.18rem !important; color: #1a2e1f !important; margin: 1.6rem 0 .5rem !important; }
.repbox {
  background: #ffffff; border: 1.5px solid #d8f3dc; border-left: 4px solid #40916c;
  border-radius: 14px; padding: 1.8rem 2rem;
  white-space: pre-wrap; font-size: .93rem; color: #1a2e1f !important; line-height: 1.9;
  box-shadow: var(--shad);
}

/* EMPTY STATE */
.empty { text-align: center; padding: 4rem 2rem; }
.empty .ei { font-size: 4.5rem; margin-bottom: 1rem; }
.empty .et { font-size: 1.12rem; font-weight: 600; color: #1a2e1f !important; }
.empty .es { font-size: .87rem; color: #4a7a58 !important; margin-top: .5rem; line-height: 1.7; }
.ldots { display: flex; justify-content: center; gap: .45rem; flex-wrap: wrap; margin-top: 1.4rem; }
.ldot  { background: #d8f3dc; border-radius: 50px; padding: .28rem .82rem; font-size: .78rem; color: #2d6a4f !important; font-weight: 500; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────
if "lang"    not in st.session_state: st.session_state.lang    = "English"
if "results" not in st.session_state: st.session_state.results = None

L = UI_TEXT[st.session_state.lang]

# ── HERO ──────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero">
  <div>
    <h1>{L['app_title']}</h1>
    <p>{L['app_subtitle']}</p>
    <span class="hero-badge">🤖 AI-Powered &nbsp;·&nbsp; 🌐 6 Languages &nbsp;·&nbsp; 🆓 Free</span>
  </div>
  <div style="font-size:4.5rem;opacity:.18;user-select:none;line-height:1">🌾</div>
</div>
""", unsafe_allow_html=True)

# ── LANGUAGE SELECTOR (no ghost bar) ─────────────────────────────
lang_options = list(UI_TEXT.keys())
lang_labels  = [f"{UI_TEXT[k]['flag']}  {k}" for k in lang_options]

lc1, lc2 = st.columns([1, 4])
with lc1:
    st.markdown(
        f'<div style="padding-top:1.9rem;font-size:.76rem;font-weight:700;'
        f'text-transform:uppercase;letter-spacing:.08em;color:#4a7a58">'
        f'{L["select_lang_label"]}</div>',
        unsafe_allow_html=True
    )
with lc2:
    # label_visibility="collapsed" removes the label AND the space it occupies
    sel = st.selectbox(
        label="lang_selector",
        options=lang_labels,
        index=lang_options.index(st.session_state.lang),
        label_visibility="collapsed",
        key="lang_select_box"
    )
    chosen = lang_options[lang_labels.index(sel)]
    if chosen != st.session_state.lang:
        st.session_state.lang    = chosen
        st.session_state.results = None
        st.rerun()

st.markdown("<div style='height:.1rem'></div>", unsafe_allow_html=True)
L = UI_TEXT[st.session_state.lang]   # refresh after language change

# ── INPUT CARD ────────────────────────────────────────────────────
st.markdown('<div class="icard">', unsafe_allow_html=True)
st.markdown(f'<span class="icard-lbl">{L["query_label"]}</span>', unsafe_allow_html=True)
st.markdown('<span class="icard-sub">👇 Try one of these or type your own:</span>', unsafe_allow_html=True)

chips = "".join(f'<span class="exc">{e}</span>' for e in L["examples"])
st.markdown(f'<div class="exw">{chips}</div>', unsafe_allow_html=True)

farmer_query = st.text_area(
    label="farming_question",
    label_visibility="collapsed",
    placeholder=L["query_placeholder"],
    height=110,
    key="qbox"
)

bc1, bc2 = st.columns([3, 1])
with bc1: run_btn  = st.button(L["btn_advice"], use_container_width=True)
with bc2: audio_on = st.checkbox(L["btn_audio"], value=False)

st.markdown('</div>', unsafe_allow_html=True)

# ── PIPELINE ──────────────────────────────────────────────────────
if run_btn and farmer_query.strip():
    with st.spinner(L["loading"]):
        try:
            ao = {}
            tr = run_translator_agent(farmer_query)
            tr["detected_language"] = L["code"]
            ao["translator"]      = tr
            ao["crop_doctor"]     = run_crop_doctor_agent(tr)
            ao["market_advisor"]  = run_market_advisor_agent(tr)
            ao["weather_advisor"] = run_weather_advisor_agent(tr)
            ao["report"]          = run_report_generator_agent(ao, generate_audio=audio_on)
            st.session_state.results = ao
        except Exception as e:
            st.error(f"❌ Error: {e}")
elif run_btn:
    st.warning("⚠️ Please type your farming question first.")

# ── HELPERS ───────────────────────────────────────────────────────
def badge(sev):
    sev = (sev or "medium").lower()
    cls = {"low":"bl","medium":"bm","high":"bh"}.get(sev,"bm")
    lbl = L.get(f"sev_{sev}", sev.upper())
    return f'<span class="badge {cls}">{lbl}</span>'

def wxi(r):
    return "🌧️" if r and r > 10 else ("🌦️" if r and r > 1 else "☀️")

# ── RESULTS ───────────────────────────────────────────────────────
if st.session_state.results:
    res = st.session_state.results
    t   = res.get("translator", {})
    ca  = res.get("crop_doctor", {}).get("crop_advice", {})
    ma  = res.get("market_advisor", {}).get("market_advice", {})
    wa  = res.get("weather_advisor", {}).get("weather_advice", {})
    wd  = res.get("weather_advisor", {}).get("weather_data", {})
    rpt = res.get("report", {})

    crop = (t.get("crop") or "—").title()
    loc  = (t.get("location") or "—").title()
    seas = (t.get("season") or "—").title()

    st.markdown(f"""
    <div class="metarow">
      <div class="mpill">🌿 <div><div class="mk">{L['meta_crop']}</div><div class="mv">{crop}</div></div></div>
      <div class="mpill">📍 <div><div class="mk">{L['meta_location']}</div><div class="mv">{loc}</div></div></div>
      <div class="mpill">📅 <div><div class="mk">{L['meta_season']}</div><div class="mv">{seas}</div></div></div>
      <div class="mpill">🌐 <div><div class="mk">{L['meta_lang']}</div><div class="mv">{st.session_state.lang}</div></div></div>
    </div>""", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3, gap="medium")

    # ── Crop Doctor ───────────────────────────────────────────────
    with c1:
        st.markdown(f'<div class="acard acard-crop"><div class="acard-title">{L["card_crop"]} {badge(ca.get("severity","medium"))}</div>', unsafe_allow_html=True)
        for k, v in [
            (L["label_diagnosis"], ca.get("diagnosis","—")),
            (L["label_cause"],     ca.get("cause","—")),
            (L["label_today"],     ca.get("immediate_action","—")),
            (L["label_treatment"], ca.get("treatment","—")),
            (L["label_prevention"],ca.get("prevention","—")),
            (L["label_watchfor"],  ca.get("when_to_worry","—")),
        ]:
            st.markdown(f'<div class="ar"><div class="ak">{k}</div><div class="av">{v or "—"}</div></div><hr class="adiv"/>', unsafe_allow_html=True)
        if ca.get("tip"):
            st.markdown(f'<div class="tipbox"><h4>{L["label_tip"]}</h4><p>{ca["tip"]}</p></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Market Advisor ────────────────────────────────────────────
    with c2:
        trend = (ma.get("price_trend") or "stable").lower()
        ticon = {"rising":"📈","falling":"📉","stable":"➡️"}.get(trend,"➡️")
        st.markdown(f'<div class="acard acard-market"><div class="acard-title">{L["card_market"]} {ticon} {trend.title()}</div>', unsafe_allow_html=True)
        if ma.get("estimated_price_range"):
            st.markdown(f'<div class="mkhi"><div class="plbl">{L["label_price_range"]}</div><div class="price">{ma["estimated_price_range"]}</div></div>', unsafe_allow_html=True)
        for k, v in [
            (L["label_price_now"],    ma.get("current_price_summary","—")),
            (L["label_best_time"],    ma.get("best_time_to_sell","—")),
            (L["label_which_market"], ma.get("which_market","—")),
            (L["label_negotiate"],    ma.get("negotiation_tip","—")),
        ]:
            st.markdown(f'<div class="ar"><div class="ak">{k}</div><div class="av">{v or "—"}</div></div><hr class="adiv"/>', unsafe_allow_html=True)
        if ma.get("watch_out"):
            st.markdown(f'<div class="abox"><h4>{L["label_watchout"]}</h4><p>{ma["watch_out"]}</p></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Weather Advisor ───────────────────────────────────────────
    with c3:
        sm = wd.get("summary", {})
        fc = wd.get("forecast", [])
        st.markdown(f"""
        <div class="acard acard-weather">
          <div class="acard-title">{L['card_weather']}</div>
          <div class="wstats">
            <div class="wstat"><span class="sv">{sm.get('total_rain_7d',0)}mm</span><span class="sl">{L['label_rain']}</span></div>
            <div class="wstat"><span class="sv">{sm.get('avg_temp_max',0)}°</span><span class="sl">{L['label_avgtemp']}</span></div>
            <div class="wstat"><span class="sv">{sm.get('rainy_days',0)}</span><span class="sl">{L['label_rainydays']}</span></div>
          </div>
        """, unsafe_allow_html=True)
        if fc:
            dh = '<div class="dayrow">'
            for d in fc[:7]:
                dh += (f'<div class="dayc">'
                       f'<div class="ddate">{str(d.get("date",""))[-5:]}</div>'
                       f'<div class="dicon">{wxi(d.get("rain_mm"))}</div>'
                       f'<div class="dtemp">{d.get("temp_max","—")}°<br>'
                       f'<span style="color:#6b8074;font-size:.62rem">{d.get("temp_min","—")}°</span></div>'
                       f'<div class="drain">{d.get("rain_mm") or 0}mm</div></div>')
            st.markdown(dh + '</div>', unsafe_allow_html=True)
        for k, v in [
            (L["label_impact"],    wa.get("farming_impact","—")),
            (L["label_irrigation"],wa.get("irrigation_advice","—")),
            (L["label_spray"],     wa.get("spray_window","—")),
            (L["label_alert"],     wa.get("risk_alert","—")),
        ]:
            st.markdown(f'<div class="ar"><div class="ak">{k}</div><div class="av">{v or "—"}</div></div><hr class="adiv"/>', unsafe_allow_html=True)
        if wa.get("action_today"):
            st.markdown(f'<div class="abox"><h4>{L["label_action"]}</h4><p>{wa["action_today"]}</p></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Full Report ───────────────────────────────────────────────
    final = rpt.get("final_report","")
    if final:
        st.markdown(f'<div class="reptitle">{L["report_title"]}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="repbox">{final}</div>', unsafe_allow_html=True)

    # ── Audio ─────────────────────────────────────────────────────
    ap = rpt.get("audio_path")
    if ap and os.path.exists(ap):
        st.markdown(f'<div class="reptitle">{L["audio_title"]}</div>', unsafe_allow_html=True)
        with open(ap,"rb") as f:
            st.audio(f.read(), format="audio/mp3")

else:
    st.markdown(f"""
    <div class="empty">
      <div class="ei">🌾</div>
      <div class="et">{L['empty_title']}</div>
      <div class="es">{L['empty_sub']}</div>
      <div class="ldots">
        <span class="ldot">🇮🇳 हिंदी</span><span class="ldot">🇮🇳 ਪੰਜਾਬੀ</span>
        <span class="ldot">🇮🇳 मराठी</span><span class="ldot">🇮🇳 తెలుగు</span>
        <span class="ldot">🇮🇳 தமிழ்</span><span class="ldot">🇬🇧 English</span>
      </div>
    </div>""", unsafe_allow_html=True)
    
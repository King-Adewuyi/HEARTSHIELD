import streamlit as st
import pandas as pd
import pickle
import datetime
import io
import urllib.parse

st.set_page_config(page_title="HeartShield", page_icon="❤️", layout="centered")

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []
if "last_result" not in st.session_state:
    st.session_state.last_result = None

def toggle_theme():
    st.session_state.dark_mode = not st.session_state.dark_mode

dark = st.session_state.dark_mode

if dark:
    BG          = "#0a0f1e"
    BG_GRAD     = "linear-gradient(160deg, #0a0f1e 0%, #0f172a 50%, #0a0f1e 100%)"
    CARD_BG     = "#111827"
    CARD_BORDER = "rgba(255,255,255,0.07)"
    CARD_SHADOW = "rgba(0,0,0,0.3)"
    INPUT_BG    = "#1e293b"
    INPUT_BOR   = "rgba(255,255,255,0.1)"
    RADIO_BG    = "#1e293b"
    RADIO_BOR   = "rgba(255,255,255,0.1)"
    TAB_BG      = "#111827"
    TAB_BOR     = "rgba(255,255,255,0.07)"
    TAB_COLOR   = "#64748b"
    HERO_BG     = "linear-gradient(135deg, #1a1f3a 0%, #0f172a 60%, #1a0a1e 100%)"
    HERO_GLOW   = "rgba(239,68,68,0.15)"
    HERO_BORDER = "rgba(239,68,68,0.25)"
    HERO_H1     = "linear-gradient(90deg, #f87171, #fb923c, #f43f5e)"
    HERO_P      = "rgba(255,255,255,0.65)"
    TITLE_COLOR = "#f87171"
    BTN_BG      = "linear-gradient(135deg,#dc2626 0%,#9f1239 100%)"
    BTN_SHADOW  = "rgba(220,38,38,0.35)"
    BTN_HOVER   = "rgba(220,38,38,0.5)"
    TAB_ACTIVE  = "linear-gradient(135deg,#dc2626,#9f1239)"
    TAB_ASHADOW = "rgba(220,38,38,0.35)"
    TEXT_MAIN   = "#e2e8f0"
    TEXT_SUB    = "#94a3b8"
    TEXT_HINT   = "#4b5563"
    LABEL_COLOR = "#94a3b8"
    VOTE_BG     = "#1e293b"
    VOTE_BOR    = "rgba(255,255,255,0.07)"
    VOTE_LABEL  = "#64748b"
    VOTE_TEXT   = "#e2e8f0"
    HR_COLOR    = "rgba(255,255,255,0.06)"
    H23_COLOR   = "#f1f5f9"
    UPLOAD_BG   = "#111827"
    UPLOAD_BOR  = "rgba(239,68,68,0.3)"
    BADGE_BG    = "rgba(239,68,68,0.12)"
    BADGE_COLOR = "#f87171"
    BADGE_BOR   = "rgba(239,68,68,0.25)"
    SCROLL_TRK  = "#0a0f1e"
    SCROLL_THB  = "#374151"
    PH_COLOR    = "#6b7280"
    SUCCESS_BG  = "rgba(16,185,129,0.12)"
    SUCCESS_BOR = "rgba(16,185,129,0.3)"
    SUCCESS_TXT = "#6ee7b7"
    ERROR_BG    = "rgba(239,68,68,0.12)"
    ERROR_BOR   = "rgba(239,68,68,0.3)"
    ERROR_TXT   = "#fca5a5"
    INFO_BG     = "rgba(59,130,246,0.1)"
    INFO_BOR    = "rgba(59,130,246,0.25)"
    INFO_TXT    = "#93c5fd"
    REC_TEXT    = "#cbd5e1"
    MINI_CARD   = "#1e293b"
    MINI_TEXT   = "#94a3b8"
    FEAT_BG     = "#0f172a"
    FEAT_BOR    = "rgba(239,68,68,0.2)"
    FEAT_TITLE  = "#f87171"
    DISC_TEXT   = "#64748b"
    DISC_STRONG = "#94a3b8"
    DISC_BOR    = "rgba(239,68,68,0.2)"
    TOGGLE_ICON = "☀️"
    TOGGLE_TXT  = "Light Mode"
    TOGGLE_BTN  = "background:#1e293b;color:#f1f5f9;border:1px solid rgba(255,255,255,0.15)"
    INPUT_FOCUS = "#ef4444"
    INPUT_FGLOW = "rgba(239,68,68,0.15)"
    SELECT_COL  = "#e2e8f0"
    RADIO_HBG   = "#1e293b"
    RADIO_HBOR  = "#ef4444"
    RADIO_HCOL  = "#f87171"
    HIST_BG     = "#0f172a"
    HIST_BOR    = "rgba(255,255,255,0.06)"
    MINI_CARD2  = "#1a2235"
else:
    BG          = "#eaf3fb"
    BG_GRAD     = "linear-gradient(160deg, #eaf3fb 0%, #daeaf7 50%, #f0f7ff 100%)"
    CARD_BG     = "#ffffff"
    CARD_BORDER = "rgba(20,82,163,0.12)"
    CARD_SHADOW = "rgba(20,82,163,0.07)"
    INPUT_BG    = "#f0f7ff"
    INPUT_BOR   = "rgba(20,82,163,0.2)"
    RADIO_BG    = "#f0f7ff"
    RADIO_BOR   = "rgba(20,82,163,0.15)"
    TAB_BG      = "#daeaf7"
    TAB_BOR     = "rgba(20,82,163,0.12)"
    TAB_COLOR   = "#4a7ab5"
    HERO_BG     = "linear-gradient(135deg, #1a6db5 0%, #1452a3 60%, #0e3d8a 100%)"
    HERO_GLOW   = "rgba(255,255,255,0.12)"
    HERO_BORDER = "rgba(255,255,255,0.3)"
    HERO_H1     = None
    HERO_P      = "rgba(255,255,255,0.8)"
    TITLE_COLOR = "#1452a3"
    BTN_BG      = "linear-gradient(135deg,#1452a3 0%,#0e3d8a 100%)"
    BTN_SHADOW  = "rgba(20,82,163,0.3)"
    BTN_HOVER   = "rgba(20,82,163,0.45)"
    TAB_ACTIVE  = "linear-gradient(135deg,#1452a3,#0e3d8a)"
    TAB_ASHADOW = "rgba(20,82,163,0.3)"
    TEXT_MAIN   = "#1e3a5f"
    TEXT_SUB    = "#4a7ab5"
    TEXT_HINT   = "#6b8fb5"
    LABEL_COLOR = "#2c5f8a"
    VOTE_BG     = "#f0f7ff"
    VOTE_BOR    = "rgba(20,82,163,0.12)"
    VOTE_LABEL  = "#4a7ab5"
    VOTE_TEXT   = "#1e3a5f"
    HR_COLOR    = "rgba(20,82,163,0.1)"
    H23_COLOR   = "#1e3a5f"
    UPLOAD_BG   = "#ffffff"
    UPLOAD_BOR  = "rgba(20,82,163,0.25)"
    BADGE_BG    = "rgba(20,82,163,0.1)"
    BADGE_COLOR = "#1452a3"
    BADGE_BOR   = "rgba(20,82,163,0.2)"
    SCROLL_TRK  = "#eaf3fb"
    SCROLL_THB  = "#a8c8e8"
    PH_COLOR    = "#7da8cc"
    SUCCESS_BG  = "rgba(16,185,129,0.1)"
    SUCCESS_BOR = "rgba(16,185,129,0.35)"
    SUCCESS_TXT = "#065f46"
    ERROR_BG    = "rgba(220,38,38,0.08)"
    ERROR_BOR   = "rgba(220,38,38,0.3)"
    ERROR_TXT   = "#991b1b"
    INFO_BG     = "rgba(20,82,163,0.08)"
    INFO_BOR    = "rgba(20,82,163,0.25)"
    INFO_TXT    = "#1452a3"
    REC_TEXT    = "#1e3a5f"
    MINI_CARD   = "#eaf3fb"
    MINI_TEXT   = "#4a7ab5"
    FEAT_BG     = "#eaf3fb"
    FEAT_BOR    = "rgba(20,82,163,0.2)"
    FEAT_TITLE  = "#1452a3"
    DISC_TEXT   = "#4a7ab5"
    DISC_STRONG = "#1e3a5f"
    DISC_BOR    = "rgba(20,82,163,0.2)"
    TOGGLE_ICON = "🌙"
    TOGGLE_TXT  = "Dark Mode"
    TOGGLE_BTN  = "background:#ffffff;color:#1e3a5f;border:1px solid rgba(20,82,163,0.2)"
    INPUT_FOCUS = "#1452a3"
    INPUT_FGLOW = "rgba(20,82,163,0.12)"
    SELECT_COL  = "#1e3a5f"
    RADIO_HBG   = "#daeaf7"
    RADIO_HBOR  = "#1452a3"
    RADIO_HCOL  = "#1452a3"
    HIST_BG     = "#f0f7ff"
    HIST_BOR    = "rgba(20,82,163,0.1)"
    MINI_CARD2  = "#daeaf7"

hero_h1_style = (
    f"background:{HERO_H1};-webkit-background-clip:text;-webkit-text-fill-color:transparent;"
    if dark else "color:#ffffff;text-shadow:0 2px 12px rgba(0,0,0,0.2);"
)

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Sora:wght@600;700;800&display=swap');
html,body,[class*="css"]{{font-family:'Inter',sans-serif;background-color:{BG};color:{TEXT_MAIN};}}
.stApp{{background:{BG_GRAD};}}
#MainMenu,footer,header{{visibility:hidden;}}
.block-container{{padding-top:2rem;padding-bottom:4rem;max-width:820px;}}
.hero{{background:{HERO_BG};border:1px solid {HERO_BORDER};border-radius:20px;padding:2.5rem 2rem 2rem;margin-bottom:2rem;position:relative;overflow:hidden;text-align:center;box-shadow:0 8px 32px {CARD_SHADOW};}}
.hero::before{{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,{HERO_GLOW} 0%,transparent 70%);pointer-events:none;}}
.hero h1{{font-family:'Sora',sans-serif;font-size:2.6rem;font-weight:800;{hero_h1_style}margin:0 0 0.5rem;letter-spacing:-0.5px;}}
.hero p{{color:{HERO_P};font-size:1rem;margin:0;}}
.hero-pulse{{font-size:3.5rem;display:block;margin-bottom:0.5rem;animation:pulse 1.8s ease-in-out infinite;}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.12)}}}}
.card{{background:{CARD_BG};border:1px solid {CARD_BORDER};border-radius:16px;padding:1.6rem 1.8rem;margin-bottom:1.4rem;box-shadow:0 2px 12px {CARD_SHADOW};}}
.card-title{{font-family:'Sora',sans-serif;font-size:1rem;font-weight:700;color:{TITLE_COLOR};letter-spacing:0.04em;text-transform:uppercase;margin-bottom:1rem;display:flex;align-items:center;gap:0.5rem;}}
.field-hint{{color:{TEXT_HINT};font-size:0.78rem;margin-top:-0.5rem;margin-bottom:0.9rem;line-height:1.55;font-style:italic;}}
.stTabs [data-baseweb="tab-list"]{{gap:6px;background:{TAB_BG};border-radius:12px;padding:6px;border:1px solid {TAB_BOR};margin-bottom:1.5rem;}}
.stTabs [data-baseweb="tab"]{{border-radius:8px;color:{TAB_COLOR};font-weight:500;font-size:0.85rem;padding:0.5rem 1rem;transition:all 0.2s;}}
.stTabs [aria-selected="true"]{{background:{TAB_ACTIVE}!important;color:#fff!important;box-shadow:0 4px 15px {TAB_ASHADOW};}}
.stTabs [data-baseweb="tab-border"]{{display:none;}}
.stTabs [data-baseweb="tab-panel"]{{padding-top:0;}}
.stTextInput input,.stNumberInput input{{background:{INPUT_BG}!important;border:1px solid {INPUT_BOR}!important;border-radius:10px!important;color:{TEXT_MAIN}!important;}}
.stTextInput input:focus,.stNumberInput input:focus{{border-color:{INPUT_FOCUS}!important;box-shadow:0 0 0 3px {INPUT_FGLOW}!important;}}
.stTextInput input::placeholder,.stNumberInput input::placeholder{{color:{PH_COLOR}!important;opacity:1!important;font-style:italic;}}
input::placeholder{{color:{PH_COLOR}!important;opacity:1!important;font-style:italic;}}
div[data-baseweb="select"]>div{{background:{INPUT_BG}!important;border:1px solid {INPUT_BOR}!important;border-radius:10px!important;color:{SELECT_COL}!important;}}
label{{color:{LABEL_COLOR}!important;font-size:0.875rem!important;font-weight:500!important;}}
.stRadio>div{{gap:0.5rem;}}
.stRadio label{{background:{RADIO_BG};border:1px solid {RADIO_BOR};border-radius:10px;padding:0.6rem 1.2rem;cursor:pointer;transition:all 0.2s;color:{TEXT_MAIN}!important;font-size:0.9rem!important;}}
.stRadio label p{{color:{TEXT_MAIN}!important;}}
.stRadio label:hover{{border-color:{RADIO_HBOR};background:{RADIO_HBG};color:{RADIO_HCOL}!important;}}
.stRadio label:hover p{{color:{RADIO_HCOL}!important;}}
[data-baseweb="radio"] span{{color:{TEXT_MAIN}!important;}}
.stButton>button{{background:{BTN_BG}!important;color:#fff!important;border:none!important;border-radius:12px!important;padding:0.7rem 2rem!important;font-family:'Sora',sans-serif!important;font-weight:700!important;font-size:0.95rem!important;box-shadow:0 4px 20px {BTN_SHADOW}!important;transition:all 0.2s!important;width:100%;}}
.stButton>button:hover{{transform:translateY(-2px)!important;box-shadow:0 8px 28px {BTN_HOVER}!important;}}
.stDownloadButton>button{{background:linear-gradient(135deg,#0f766e 0%,#134e4a 100%)!important;color:#fff!important;border:none!important;border-radius:12px!important;padding:0.7rem 2rem!important;font-family:'Sora',sans-serif!important;font-weight:700!important;box-shadow:0 4px 20px rgba(15,118,110,0.3)!important;width:100%;}}
div[data-testid="stSuccessMessage"]{{background:{SUCCESS_BG}!important;border:1px solid {SUCCESS_BOR}!important;border-radius:14px!important;color:{SUCCESS_TXT}!important;}}
div[data-testid="stErrorMessage"]{{background:{ERROR_BG}!important;border:1px solid {ERROR_BOR}!important;border-radius:14px!important;color:{ERROR_TXT}!important;}}
div[data-testid="stInfoMessage"]{{background:{INFO_BG}!important;border:1px solid {INFO_BOR}!important;border-radius:12px!important;color:{INFO_TXT}!important;}}
.vote-grid{{display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;margin:1rem 0;}}
.vote-card{{background:{VOTE_BG};border-radius:12px;padding:0.9rem 1rem;border:1px solid {VOTE_BOR};font-size:0.9rem;font-weight:500;color:{VOTE_TEXT};}}
.vote-card.positive{{border-left:3px solid #dc2626;}}
.vote-card.negative{{border-left:3px solid #10b981;}}
.vote-label{{color:{VOTE_LABEL};font-size:0.78rem;font-weight:600;text-transform:uppercase;letter-spacing:0.05em;}}
.rec-item{{display:flex;gap:0.8rem;align-items:flex-start;padding:0.8rem 0;border-bottom:1px solid {HR_COLOR};}}
.rec-item:last-child{{border-bottom:none;padding-bottom:0;}}
.rec-icon{{font-size:1.4rem;flex-shrink:0;margin-top:0.1rem;}}
.rec-content{{flex:1;}}
.rec-title{{font-weight:600;color:{TEXT_MAIN};font-size:0.9rem;margin-bottom:0.2rem;}}
.rec-desc{{color:{TEXT_SUB};font-size:0.82rem;line-height:1.6;}}
.summary-row{{display:flex;justify-content:space-between;align-items:center;padding:0.45rem 0;border-bottom:1px solid {HR_COLOR};}}
.summary-row:last-child{{border-bottom:none;}}
.summary-key{{color:{TEXT_SUB};font-size:0.83rem;}}
.summary-val{{color:{TEXT_MAIN};font-size:0.83rem;font-weight:600;}}
.compare-grid{{display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;margin:0.5rem 0;}}
.compare-card{{background:{MINI_CARD};border-radius:12px;padding:1rem;border:1px solid {CARD_BORDER};}}
.compare-label{{color:{TEXT_SUB};font-size:0.75rem;text-transform:uppercase;letter-spacing:0.06em;font-weight:600;margin-bottom:0.3rem;}}
.compare-val{{font-size:0.95rem;font-weight:700;}}
.compare-ref{{color:{TEXT_HINT};font-size:0.74rem;margin-top:0.25rem;}}
.f-ok{{color:#10b981;}}.f-warn{{color:#f59e0b;}}.f-high{{color:#ef4444;}}
.hist-item{{background:{HIST_BG};border:1px solid {HIST_BOR};border-radius:12px;padding:0.9rem 1.1rem;margin-bottom:0.6rem;display:flex;justify-content:space-between;align-items:center;}}
.hist-name{{font-weight:600;color:{TEXT_MAIN};font-size:0.9rem;}}
.hist-date{{color:{TEXT_HINT};font-size:0.78rem;margin-top:0.2rem;}}
.hist-badge{{border-radius:8px;padding:0.2rem 0.7rem;font-size:0.8rem;font-weight:600;}}
.hist-pos{{background:rgba(239,68,68,0.15);color:#f87171;}}
.hist-neg{{background:rgba(16,185,129,0.15);color:#34d399;}}
.stat-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:0.8rem;margin:0.8rem 0;}}
.stat-cell{{background:{MINI_CARD};border-radius:12px;padding:1rem;text-align:center;border:1px solid {CARD_BORDER};}}
.stat-num{{font-family:'Sora',sans-serif;font-size:1.5rem;font-weight:800;}}
.stat-lbl{{color:{TEXT_SUB};font-size:0.75rem;text-transform:uppercase;letter-spacing:0.06em;margin-top:0.2rem;}}
hr{{border-color:{HR_COLOR}!important;}}
h2,h3{{font-family:'Sora',sans-serif!important;color:{H23_COLOR}!important;}}
[data-testid="stFileUploader"]{{background:{UPLOAD_BG};border:2px dashed {UPLOAD_BOR};border-radius:14px;padding:1rem;}}
.stDataFrame{{border-radius:12px;overflow:hidden;}}
.stat-badge{{display:inline-block;background:{BADGE_BG};color:{BADGE_COLOR};border:1px solid {BADGE_BOR};border-radius:8px;padding:0.25rem 0.75rem;font-size:0.8rem;font-weight:600;margin:0.25rem 0.2rem;}}
::-webkit-scrollbar{{width:6px;}}.scrollbar-track{{background:{SCROLL_TRK};}}.scrollbar-thumb{{background:{SCROLL_THB};border-radius:3px;}}
</style>
""", unsafe_allow_html=True)

# Theme toggle
col_sp, col_btn = st.columns([5, 1])
with col_btn:
    st.button(f"{TOGGLE_ICON} {TOGGLE_TXT}", on_click=toggle_theme, key="theme_btn")

# Hero
st.markdown(f"""
<div class="hero">
  <span class="hero-pulse">❤️</span>
  <h1>HeartShield</h1>
  <p>Intelligent heart disease prediction powered by an ensemble of machine learning models</p>
</div>
""", unsafe_allow_html=True)

# Load models
algorithms = ['Decision Tree', 'Logistic Regression', 'Random Forest', 'SVM']
modelnames = ['DecisionTree.pkl', 'LogisticR.pkl', 'RandomForest.pkl', 'SVM.pkl']

@st.cache_resource
def load_models():
    mdls = []
    for mn in modelnames:
        with open(mn, 'rb') as f:
            mdls.append(pickle.load(f))
    return mdls

models = load_models()

def predict_all(data):
    return [m.predict(data)[0] for m in models]

# Dynamic recs
def get_recs(age, sex, cholesterol, resting_bp, fasting_bs, max_hr,
             exercise_angina, oldpeak, chest_pain, st_slope, final_pred, votes):
    recs = []
    if final_pred == 1:
        recs.append({"icon": "🏥", "title": "Seek Medical Attention Promptly",
            "desc": f"{votes} out of 4 models flagged heart disease risk. Book a cardiologist appointment within 7 days — do not wait for symptoms to worsen."})
    else:
        recs.append({"icon": "✅", "title": "Keep Up Healthy Habits",
            "desc": "Your results are encouraging. Maintain annual cardiovascular check-ups, stay active, and eat well to preserve your heart health long-term."})
    if cholesterol > 240:
        recs.append({"icon": "🥗", "title": f"High Cholesterol Detected ({cholesterol} mg/dl)",
            "desc": "Above 240 mg/dl is classified as high risk. Cut saturated fats (butter, red meat, fried food), increase oats and legumes, and ask your doctor about statin therapy."})
    elif cholesterol > 200:
        recs.append({"icon": "🥑", "title": f"Borderline Cholesterol ({cholesterol} mg/dl)",
            "desc": "At 200–240 mg/dl you are borderline high. Switch to a Mediterranean-style diet rich in olive oil, oily fish, nuts, and whole grains."})
    if resting_bp > 140:
        recs.append({"icon": "💊", "title": f"Hypertension Detected ({resting_bp} mmHg)",
            "desc": f"Resting BP of {resting_bp} mmHg is Stage 2 hypertension. Restrict sodium to <5g/day, avoid alcohol, exercise regularly, and consult your doctor about antihypertensives."})
    elif resting_bp > 120:
        recs.append({"icon": "🧂", "title": f"Elevated Blood Pressure ({resting_bp} mmHg)",
            "desc": f"Your BP of {resting_bp} mmHg is above the ideal 120 mmHg. Monitor weekly, reduce salt, and increase potassium-rich foods like bananas and spinach."})
    if fasting_bs == "> 120 mg/dl":
        recs.append({"icon": "🍬", "title": "Elevated Fasting Blood Sugar",
            "desc": "High blood sugar is a major independent cardiovascular risk factor. Monitor HbA1c every 3 months, reduce refined carbs and sugary drinks, and consult your endocrinologist."})
    if exercise_angina == "Yes":
        recs.append({"icon": "🚶", "title": "Exercise-Induced Chest Pain",
            "desc": "Chest discomfort during activity suggests reduced blood supply to the heart. Avoid strenuous exertion until medically cleared, and request a cardiac stress test."})
    if max_hr < 100:
        recs.append({"icon": "💓", "title": f"Low Peak Heart Rate ({max_hr} bpm)",
            "desc": f"A max HR of {max_hr} bpm is lower than expected. This may indicate deconditioning, beta-blocker use, or a conduction issue. Discuss with your doctor before increasing activity."})
    if oldpeak > 2:
        recs.append({"icon": "📉", "title": f"Significant ST Depression (Oldpeak {oldpeak})",
            "desc": "Oldpeak above 2 is a notable ECG finding suggesting potential myocardial ischaemia under stress. Urgent cardiology consultation is strongly recommended."})
    if chest_pain == "Typical Angina":
        recs.append({"icon": "⚠️", "title": "Classic Angina Pattern",
            "desc": "Typical angina is a strong indicator of coronary artery disease. Avoid triggers (cold weather, heavy meals, intense stress) and ask about nitrates or further imaging."})
    if age > 55 and sex == "Male":
        recs.append({"icon": "🧬", "title": "Elevated Age & Sex Risk",
            "desc": "Men over 55 have significantly higher baseline cardiovascular risk. Annual lipid panels, ECG, and blood pressure monitoring should be routine."})
    if st_slope == "Downsloping":
        recs.append({"icon": "📊", "title": "Downsloping ST Segment",
            "desc": "A downsloping ST segment is the most concerning ECG slope pattern, strongly associated with significant ischaemia. This warrants prompt cardiological evaluation."})
    if final_pred == 0 and votes == 0:
        recs.append({"icon": "🏃", "title": "Excellent Profile — Stay Active",
            "desc": "All 4 models returned clean results. Aim for 150 mins of moderate cardio weekly — it reduces lifetime cardiac risk by up to 35%. Keep monitoring annually."})
    return recs[:6]

# PDF generation
def _s(text):
    """Sanitize text for latin-1 FPDF encoding — replace special Unicode chars."""
    if not isinstance(text, str):
        text = str(text)
    replacements = {
        '\u2014': '-', '\u2013': '-', '\u2012': '-',   # em/en dashes
        '\u2018': "'", '\u2019': "'",                    # smart single quotes
        '\u201c': '"', '\u201d': '"',                    # smart double quotes
        '\u2026': '...', '\u2022': '-', '\u00b0': ' degrees',
        '\u00e9': 'e', '\u00e8': 'e', '\u00ea': 'e',
        '\u00e0': 'a', '\u00e2': 'a', '\u00f4': 'o',
        '\u00fc': 'u', '\u00f6': 'o', '\u00e4': 'a',
        '\u00df': 'ss', '\u00e7': 'c', '\u00f1': 'n',
        '\u00b1': '+/-', '\u00d7': 'x', '\u2265': '>=', '\u2264': '<=',
        '\u00a0': ' ',
    }
    for char, replacement in replacements.items():
        text = text.replace(char, replacement)
    # Final fallback: drop anything still outside latin-1
    return text.encode('latin-1', errors='replace').decode('latin-1')

def make_pdf(name, email, age, sex, cholesterol, resting_bp, fasting_bs,
             max_hr, exercise_angina, oldpeak, chest_pain, st_slope,
             resting_ecg, final_pred, votes, model_preds, recs):
    try:
        from fpdf import FPDF
    except ImportError:
        return None, "fpdf2 not installed - run: pip install fpdf2"

    # Sanitize every string that will be written into the PDF
    name            = _s(name)
    email           = _s(email) if email else ""
    sex             = _s(sex)
    fasting_bs      = _s(fasting_bs)
    chest_pain      = _s(chest_pain)
    st_slope        = _s(st_slope)
    resting_ecg     = _s(resting_ecg)
    exercise_angina = _s(exercise_angina)
    recs            = [{"icon": "", "title": _s(rc["title"]), "desc": _s(rc["desc"])} for rc in recs]

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=22)
    pdf.add_page()

    # Header
    pdf.set_fill_color(14, 30, 70)
    pdf.rect(0, 0, 210, 38, 'F')
    pdf.set_fill_color(220, 38, 38)
    pdf.rect(0, 38, 210, 4, 'F')
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", 'B', 24)
    pdf.set_xy(14, 7)
    pdf.cell(100, 12, "HEARTSHIELD", ln=False)
    pdf.set_font("Arial", '', 10)
    pdf.set_xy(14, 21)
    pdf.cell(100, 7, "Heart Disease Risk Assessment Report", ln=False)
    pdf.set_font("Arial", '', 9)
    pdf.set_text_color(180, 200, 240)
    for i, line in enumerate([
        f"Date: {datetime.datetime.now().strftime('%d %B %Y')}",
        f"Report ID: HS-{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}",
        "Physician: Dr. David Adewuyi"
    ]):
        pdf.set_xy(130, 9 + i * 8)
        pdf.cell(70, 7, line, ln=False)

    pdf.set_text_color(30, 58, 95)
    pdf.set_y(48)

    def section(title):
        pdf.ln(3)
        y = pdf.get_y()
        pdf.set_fill_color(234, 243, 251)
        pdf.set_draw_color(20, 82, 163)
        pdf.set_line_width(0.4)
        pdf.rect(10, y, 190, 9, 'DF')
        pdf.set_font("Arial", 'B', 10)
        pdf.set_text_color(20, 82, 163)
        pdf.set_xy(13, y + 1)
        pdf.cell(185, 7, title, ln=True)
        pdf.set_text_color(30, 58, 95)
        pdf.set_line_width(0.2)
        pdf.ln(2)

    section("PATIENT INFORMATION")
    pdf.set_font("Arial", '', 10)
    rows = [("Full Name", name), ("Gender", sex), ("Age", f"{age} years")]
    if email:
        rows.append(("Email", email))
    rows.append(("Assessment Date", datetime.datetime.now().strftime("%d %B %Y  %H:%M")))
    for k, v in rows:
        pdf.set_x(13)
        pdf.set_font("Arial", 'B', 9)
        pdf.set_text_color(80, 100, 130)
        pdf.cell(55, 7, k + ":", ln=False)
        pdf.set_font("Arial", '', 10)
        pdf.set_text_color(20, 40, 80)
        pdf.cell(130, 7, str(v), ln=True)

    section("CLINICAL INPUT VALUES")
    def val_status(key, num):
        if key == "bp":
            if num > 140: return "HIGH", (180, 30, 30)
            elif num > 120: return "ELEVATED", (180, 110, 0)
            return "NORMAL", (10, 120, 70)
        if key == "chol":
            if num > 240: return "HIGH", (180, 30, 30)
            elif num > 200: return "BORDERLINE", (180, 110, 0)
            return "HEALTHY", (10, 120, 70)
        if key == "hr":
            return ("LOW", (180, 110, 0)) if num < 100 else ("OK", (10, 120, 70))
        if key == "op":
            if num > 2: return "HIGH", (180, 30, 30)
            elif num > 1: return "MODERATE", (180, 110, 0)
            return "LOW", (10, 120, 70)
        return None, None

    inputs = [
        ("Resting Blood Pressure", f"{resting_bp} mmHg", "bp", resting_bp),
        ("Serum Cholesterol", f"{cholesterol} mg/dl", "chol", cholesterol),
        ("Fasting Blood Sugar", fasting_bs, None, None),
        ("Max Heart Rate", f"{max_hr} bpm", "hr", max_hr),
        ("Resting ECG", resting_ecg, None, None),
        ("Exercise Angina", exercise_angina, None, None),
        ("Oldpeak (ST Depression)", str(oldpeak), "op", float(oldpeak)),
        ("Chest Pain Type", chest_pain, None, None),
        ("ST Slope", st_slope, None, None),
    ]
    for label, value, key, num in inputs:
        pdf.set_x(13)
        pdf.set_font("Arial", '', 9)
        pdf.set_text_color(80, 100, 130)
        pdf.cell(75, 7, label + ":", ln=False)
        pdf.set_font("Arial", 'B', 9)
        pdf.set_text_color(20, 40, 80)
        pdf.cell(70, 7, value, ln=False)
        if key and num is not None:
            status, color = val_status(key, num)
            if status:
                pdf.set_font("Arial", 'B', 8)
                pdf.set_text_color(*color)
                pdf.cell(40, 7, f"[ {status} ]", ln=True)
            else:
                pdf.ln(7)
        else:
            pdf.ln(7)

    section("MACHINE LEARNING MODEL VOTES")
    for i, pred in enumerate(model_preds):
        pdf.set_x(13)
        pdf.set_font("Arial", 'B', 9)
        pdf.set_text_color(80, 100, 130)
        pdf.cell(65, 7, algorithms[i] + ":", ln=False)
        pdf.set_font("Arial", 'B', 10)
        if pred == 1:
            pdf.set_text_color(180, 30, 30)
            pdf.cell(0, 7, "HEART DISEASE DETECTED", ln=True)
        else:
            pdf.set_text_color(10, 120, 70)
            pdf.cell(0, 7, "NO HEART DISEASE", ln=True)
    pdf.set_text_color(20, 40, 80)
    pdf.ln(2)
    pdf.set_x(13)
    pdf.set_font("Arial", 'B', 10)
    pdf.cell(65, 7, "Consensus Votes:", ln=False)
    pdf.cell(0, 7, f"{votes} / 4 models detected heart disease", ln=True)

    # Final result box
    pdf.ln(4)
    y2 = pdf.get_y()
    if final_pred == 1:
        pdf.set_fill_color(255, 228, 228)
        pdf.set_draw_color(200, 50, 50)
    else:
        pdf.set_fill_color(218, 255, 232)
        pdf.set_draw_color(30, 160, 90)
    pdf.set_line_width(1)
    pdf.rect(10, y2, 190, 20, 'DF')
    pdf.set_line_width(0.2)
    pdf.set_font("Arial", 'B', 12)
    pdf.set_xy(13, y2 + 3)
    if final_pred == 1:
        pdf.set_text_color(160, 20, 20)
        pdf.cell(0, 7, "FINAL RESULT:  HEART DISEASE INDICATORS PRESENT", ln=True)
        pdf.set_font("Arial", '', 9)
        pdf.set_text_color(160, 50, 50)
        pdf.set_x(13)
        pdf.cell(0, 7, "Prompt medical follow-up is recommended.", ln=True)
    else:
        pdf.set_text_color(10, 100, 60)
        pdf.cell(0, 7, "FINAL RESULT:  NO SIGNIFICANT HEART DISEASE INDICATORS", ln=True)
        pdf.set_font("Arial", '', 9)
        pdf.set_text_color(10, 100, 60)
        pdf.set_x(13)
        pdf.cell(0, 7, "Continue healthy lifestyle and routine check-ups.", ln=True)

    section("PERSONALISED CLINICAL RECOMMENDATIONS")
    pdf.set_text_color(30, 58, 95)
    for i, rec in enumerate(recs[:5], 1):
        pdf.set_x(13)
        pdf.set_font("Arial", 'B', 10)
        pdf.set_text_color(14, 30, 70)
        pdf.cell(0, 7, f"{i}.  {rec['title']}", ln=True)
        pdf.set_x(18)
        pdf.set_font("Arial", '', 9)
        pdf.set_text_color(60, 80, 110)
        pdf.multi_cell(178, 5, rec['desc'])
        pdf.ln(1.5)

    # Signature
    pdf.ln(6)
    sy = pdf.get_y()
    pdf.set_draw_color(20, 82, 163)
    pdf.set_line_width(0.5)
    pdf.line(118, sy, 198, sy)
    pdf.ln(3)
    pdf.set_font("Arial", 'B', 10)
    pdf.set_text_color(14, 30, 70)
    pdf.set_x(118)
    pdf.cell(0, 5, "Dr. David Adewuyi", ln=True)
    pdf.set_font("Arial", 'I', 9)
    pdf.set_text_color(80, 100, 130)
    for ln_txt in ["Founder: HeartShield", "HeartShield Medical Division",
                   f"Digitally verified - {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}"]:
        pdf.set_x(118)
        pdf.cell(0, 5, ln_txt, ln=True)

    # Footer
    pdf.set_fill_color(14, 30, 70)
    pdf.rect(0, 272, 210, 25, 'F')
    pdf.set_font("Arial", 'I', 7.5)
    pdf.set_text_color(160, 185, 220)
    pdf.set_xy(10, 275)
    pdf.multi_cell(190, 4,
        "DISCLAIMER: This report is generated by an AI-assisted screening tool for educational purposes only. "
        "It does not constitute a medical diagnosis and must not replace professional clinical judgement. "
        "Always consult a qualified cardiologist or physician before making any medical decisions.")
    pdf.set_text_color(100, 140, 200)
    pdf.set_xy(10, 288)
    pdf.cell(0, 5, "HeartShield  |  Powered by Voting Ensemble AI  |  www.heartshield.ai", ln=True)

    buf = io.BytesIO()
    raw = pdf.output(dest='S')
    if isinstance(raw, str):
        raw = raw.encode('latin-1')
    buf.write(raw)
    buf.seek(0)
    return buf.read(), None


# ══════════════════════════════════
tab1, tab2, tab3, tab4 = st.tabs(["🩺 Predict", "📂 Bulk Predict", "📋 History", "🧠 Model Info"])

# ══════════════════════════════════
#  TAB 1
# ══════════════════════════════════
with tab1:

    st.markdown('<div class="card"><div class="card-title">👤 User Category</div>', unsafe_allow_html=True)
    user_type = st.radio("cat", ("Medical Practitioner", "Non-Medical Practitioner"),
                          horizontal=True, label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    is_non_med = user_type == "Non-Medical Practitioner"

    st.markdown('<div class="card"><div class="card-title">📋 Personal Information</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Full Name", placeholder="e.g. John Doe")
    with c2:
        email = st.text_input("Email Address (optional)", placeholder="e.g. john@email.com")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="card"><div class="card-title">🔬 Health Information</div>', unsafe_allow_html=True)

    if not is_non_med:
        c1, c2 = st.columns(2)
        with c1:
            age         = st.number_input("Age (years)", min_value=0, max_value=150, value=45)
            resting_bp  = st.number_input("Resting Blood Pressure (mm Hg)", min_value=0, max_value=300, value=120)
            fasting_bs  = st.selectbox("Fasting Blood Sugar", ["<= 120 mg/dl", "> 120 mg/dl"])
            max_hr      = st.number_input("Maximum Heart Rate Achieved", min_value=60, max_value=202, value=150)
            oldpeak     = st.number_input("Oldpeak (ST Depression)", min_value=0.0, max_value=10.0, value=0.0)
        with c2:
            sex             = st.selectbox("Gender", ["Male", "Female"])
            cholesterol     = st.number_input("Serum Cholesterol (mg/dl)", min_value=0, value=200)
            resting_ecg     = st.selectbox("Resting ECG Results", ["Normal", "ST-T Wave Abnormality", "Left Ventricular Hypertrophy"])
            exercise_angina = st.selectbox("Exercise-Induced Angina", ["Yes", "No"])
            st_slope        = st.selectbox("Slope of Peak Exercise ST Segment", ["Upsloping", "Flat", "Downsloping"])
        chest_pain = st.selectbox("Chest Pain Type", ["Typical Angina", "Atypical Angina", "Non-Anginal Pain", "Asymptomatic"])
    else:
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input("How old are you?", min_value=0, max_value=150, value=45)
            st.markdown('<p class="field-hint">💡 Enter your age in years.</p>', unsafe_allow_html=True)
            resting_bp = st.number_input("What is your blood pressure? (top number)", min_value=0, max_value=300, value=120)
            st.markdown('<p class="field-hint">💡 The top number from your BP reading. Normal ≈ 120.</p>', unsafe_allow_html=True)
            max_hr = st.number_input("Highest heart rate during activity (beats/min)", min_value=60, max_value=202, value=150)
            st.markdown('<p class="field-hint">💡 How fast your heart beats during brisk exercise. Typical: 100–170 bpm.</p>', unsafe_allow_html=True)
        with c2:
            sex = st.selectbox("Are you Male or Female?", ["Male", "Female"])
            cholesterol = st.number_input("What is your cholesterol level? (mg/dl)", min_value=0, value=200)
            st.markdown('<p class="field-hint">💡 From your last blood test. Healthy is below 200 mg/dl.</p>', unsafe_allow_html=True)
            oldpeak = st.number_input("ST level change — ask your doctor (leave 0 if unsure)", min_value=0.0, max_value=10.0, value=0.0)
            st.markdown('<p class="field-hint">💡 A number from an ECG report. If unsure, leave as 0.</p>', unsafe_allow_html=True)

        st.markdown("**Is your blood sugar level usually high?**")
        fbs_q = st.radio("bsq", ["🟢  No — it's normal (below 120 mg/dl)", "🔴  Yes — it's high or I have diabetes (above 120 mg/dl)"], label_visibility="collapsed")
        st.markdown('<p class="field-hint">💡 If your doctor told you that you have high blood sugar or diabetes, choose the red option.</p>', unsafe_allow_html=True)
        fasting_bs = "> 120 mg/dl" if "high" in fbs_q else "<= 120 mg/dl"

        st.markdown("**Do you experience any chest discomfort?**")
        cp_q = st.radio("cpq", ["🟢  No chest pain or discomfort at all", "🟡  Occasional mild tightness — not during exercise", "🟠  Chest discomfort mainly during physical activity", "🔴  Frequent or severe chest pain / pressure"], label_visibility="collapsed")
        chest_pain = {"🟢  No chest pain or discomfort at all": "Asymptomatic", "🟡  Occasional mild tightness — not during exercise": "Atypical Angina", "🟠  Chest discomfort mainly during physical activity": "Non-Anginal Pain", "🔴  Frequent or severe chest pain / pressure": "Typical Angina"}[cp_q]

        st.markdown("**What did your last heart check (ECG) show?**")
        ecg_q = st.radio("ecgq", ["✅  Normal — or I've never had a heart test", "⚠️  Doctor said there was a small irregularity", "🔴  Doctor said my heart is enlarged or under strain"], label_visibility="collapsed")
        resting_ecg = {"✅  Normal — or I've never had a heart test": "Normal", "⚠️  Doctor said there was a small irregularity": "ST-T Wave Abnormality", "🔴  Doctor said my heart is enlarged or under strain": "Left Ventricular Hypertrophy"}[ecg_q]

        st.markdown("**Do you feel chest pain when you exercise or walk fast?**")
        ea_q = st.radio("eaq", ["No — I feel fine during physical activity", "Yes — I feel chest discomfort or pain when I'm active"], label_visibility="collapsed", horizontal=True)
        exercise_angina = "Yes" if "Yes" in ea_q else "No"

        st.markdown("**How do you feel during or after physical activity?**")
        ss_q = st.radio("ssq", ["💪  Good — my energy improves as I keep going", "😐  Okay — my energy stays about the same", "😓  Bad — I feel more tired or worse the longer I exercise"], label_visibility="collapsed")
        st.markdown('<p class="field-hint">💡 Think about a brisk walk — does your body feel better, same, or worse as you continue?</p>', unsafe_allow_html=True)
        st_slope = {"💪  Good — my energy improves as I keep going": "Upsloping", "😐  Okay — my energy stays about the same": "Flat", "😓  Bad — I feel more tired or worse the longer I exercise": "Downsloping"}[ss_q]

    st.markdown('</div>', unsafe_allow_html=True)

    # Encode
    sex_enc  = 0 if sex == "Male" else 1
    cp_enc   = ["Typical Angina", "Atypical Angina", "Non-Anginal Pain", "Asymptomatic"].index(chest_pain)
    fbs_enc  = 1 if fasting_bs == "> 120 mg/dl" else 0
    ecg_enc  = ["Normal", "ST-T Wave Abnormality", "Left Ventricular Hypertrophy"].index(resting_ecg)
    ea_enc   = 1 if exercise_angina == "Yes" else 0
    sls_enc  = ["Upsloping", "Flat", "Downsloping"].index(st_slope)

    input_df = pd.DataFrame({
        'Age': [age], 'Sex': [sex_enc], 'ChestPainType': [cp_enc],
        'RestingBP': [resting_bp], 'Cholesterol': [cholesterol],
        'FastingBS': [fbs_enc], 'RestingECG': [ecg_enc],
        'MaxHR': [max_hr], 'ExerciseAngina': [ea_enc],
        'Oldpeak': [oldpeak], 'ST_Slope': [sls_enc]
    })

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🩺 Run Prediction"):
        with st.spinner("Analysing your health profile…"):
            preds  = predict_all(input_df)
            votes  = sum(preds)
            final  = 1 if votes >= 2 else 0
            recs   = get_recs(age, sex, cholesterol, resting_bp, fasting_bs,
                               max_hr, exercise_angina, oldpeak, chest_pain, st_slope, final, votes)

        # Build PDF bytes immediately and cache them
        pdf_bytes, pdf_err = make_pdf(
            name, email, age, sex, cholesterol, resting_bp, fasting_bs,
            max_hr, exercise_angina, oldpeak, chest_pain, st_slope,
            resting_ecg, final, votes, preds, recs
        )

        st.session_state.last_result = {
            "name": name, "email": email, "age": age, "sex": sex,
            "cholesterol": cholesterol, "resting_bp": resting_bp,
            "fasting_bs": fasting_bs, "max_hr": max_hr,
            "exercise_angina": exercise_angina, "oldpeak": oldpeak,
            "chest_pain": chest_pain, "st_slope": st_slope,
            "resting_ecg": resting_ecg, "final": final,
            "votes": votes, "preds": preds, "recs": recs,
            "pdf_bytes": pdf_bytes, "pdf_err": pdf_err,
            "ts": datetime.datetime.now().strftime("%d %b %Y %H:%M")
        }
        st.session_state.prediction_history.append({
            "name": name or "Anonymous",
            "date": datetime.datetime.now().strftime("%d %b %Y %H:%M"),
            "result": final, "age": age, "votes": votes
        })

    # ── Show results ──
    if st.session_state.last_result:
        r = st.session_state.last_result

        st.markdown("---")

        # Input summary with reference ranges
        st.markdown('<div class="card"><div class="card-title">📊 Your Values vs Reference Ranges</div>', unsafe_allow_html=True)

        def flag(v, warn, high, unit=""):
            if v > high:   return f'<span class="f-high">⬆ {v}{unit} — High</span>'
            elif v > warn: return f'<span class="f-warn">⚠ {v}{unit} — Elevated</span>'
            else:          return f'<span class="f-ok">✓ {v}{unit} — Normal</span>'

        st.markdown(f"""
        <div class="compare-grid">
          <div class="compare-card">
            <div class="compare-label">Resting Blood Pressure</div>
            <div class="compare-val">{flag(r['resting_bp'], 120, 140, ' mmHg')}</div>
            <div class="compare-ref">≤120 Normal  |  121–140 Elevated  |  >140 Hypertension</div>
          </div>
          <div class="compare-card">
            <div class="compare-label">Serum Cholesterol</div>
            <div class="compare-val">{flag(r['cholesterol'], 200, 240, ' mg/dl')}</div>
            <div class="compare-ref">≤200 Healthy  |  201–240 Borderline  |  >240 High</div>
          </div>
          <div class="compare-card">
            <div class="compare-label">Maximum Heart Rate</div>
            <div class="compare-val"><span class="{'f-warn' if r['max_hr']<100 else 'f-ok'}">{'⬇' if r['max_hr']<100 else '✓'} {r['max_hr']} bpm {'— Low' if r['max_hr']<100 else '— Normal'}</span></div>
            <div class="compare-ref">≥100 bpm expected during exertion</div>
          </div>
          <div class="compare-card">
            <div class="compare-label">ST Depression (Oldpeak)</div>
            <div class="compare-val">{flag(float(r['oldpeak']), 1.0, 2.0, '')}</div>
            <div class="compare-ref">≤1.0 Normal  |  1–2 Moderate  |  >2 Significant</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        fields = [("Age", f"{r['age']} yrs"), ("Gender", r['sex']),
                  ("Chest Pain", r['chest_pain']), ("Fasting Blood Sugar", r['fasting_bs']),
                  ("Resting ECG", r['resting_ecg']), ("Exercise Angina", r['exercise_angina']),
                  ("ST Slope", r['st_slope'])]
        for k, v in fields:
            st.markdown(f'<div class="summary-row"><span class="summary-key">{k}</span><span class="summary-val">{v}</span></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Votes
        st.markdown(f'<div class="card-title" style="color:{TITLE_COLOR};font-family:Sora,sans-serif;font-weight:700;">🧮 Model Votes</div>', unsafe_allow_html=True)
        icons = ["🌳", "📈", "🌲", "⚙️"]
        vh = '<div class="vote-grid">'
        for i, p in enumerate(r['preds']):
            css = "positive" if p == 1 else "negative"
            lbl = "💔 Heart Disease" if p == 1 else "💚 No Heart Disease"
            vh += f'<div class="vote-card {css}"><div class="vote-label">{icons[i]} {algorithms[i]}</div><div style="margin-top:0.3rem;color:{VOTE_TEXT}">{lbl}</div></div>'
        vh += '</div>'
        st.markdown(vh, unsafe_allow_html=True)

        st.markdown("---")
        if r['final'] == 1:
            st.error("🚨 **Final Decision: Heart disease detected.**")
        else:
            st.success("✅ **Final Decision: No heart disease detected.**")

        # Personalised recommendations
        st.markdown('<div class="card" style="margin-top:1rem"><div class="card-title">💡 Personalised Recommendations</div>', unsafe_allow_html=True)
        for rec in r['recs']:
            st.markdown(f"""
            <div class="rec-item">
              <div class="rec-icon">{rec['icon']}</div>
              <div class="rec-content">
                <div class="rec-title">{rec['title']}</div>
                <div class="rec-desc">{rec['desc']}</div>
              </div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Next steps
        if r['final'] == 1:
            steps = [("📞","Book a cardiologist appointment within 7 days"),
                     ("🧪","Request lipid panel, ECG, and echocardiogram"),
                     ("💊","Discuss current medications with your doctor"),
                     ("📵","Avoid strenuous activity until medically cleared"),
                     ("🥗","Start a heart-healthy diet immediately")]
        else:
            steps = [("🏃","Aim for 150 mins of moderate exercise per week"),
                     ("🥦","Eat 5+ portions of fruit and vegetables daily"),
                     ("💧","Stay hydrated — at least 2 litres of water daily"),
                     ("😴","Prioritise 7–8 hours of quality sleep each night"),
                     ("📅","Book your next annual health check-up today")]

        st.markdown(f'<div class="card"><div class="card-title">🗺️ Your Next Steps</div>', unsafe_allow_html=True)
        for icon, step in steps:
            st.markdown(f'<div style="display:flex;gap:0.8rem;align-items:center;padding:0.5rem 0;border-bottom:1px solid {HR_COLOR};"><span style="font-size:1.3rem">{icon}</span><span style="color:{REC_TEXT};font-size:0.88rem">{step}</span></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Report & Delivery
        st.markdown('<div class="card"><div class="card-title">📄 Report & Delivery</div>', unsafe_allow_html=True)

        if not r['name'].strip():
            st.info("Please enter your name above to generate a downloadable report.")
        elif r.get('pdf_err'):
            st.error(f"PDF generation failed: {r['pdf_err']}")
        elif r.get('pdf_bytes'):
            safe_name = r['name'].replace(' ', '_')
            fname = f"{safe_name}_HeartShield_{datetime.datetime.now().strftime('%Y%m%d')}.pdf"

            ca, cb = st.columns(2)
            with ca:
                st.download_button(
                    label="⬇️ Download Medical Report (PDF)",
                    data=r['pdf_bytes'],
                    file_name=fname,
                    mime="application/pdf"
                )
            with cb:
                if r['email'].strip():
                    result_txt = "Heart Disease Detected" if r['final'] == 1 else "No Heart Disease"
                    subj = f"HeartShield Report — {r['name']} — {result_txt}"
                    body = (
                        f"Dear {r['name']},\n\n"
                        f"Your HeartShield risk assessment is complete.\n\n"
                        f"RESULT: {result_txt}\n"
                        f"ASSESSED: {r['ts']}\n"
                        f"CONSENSUS: {r['votes']}/4 models\n\n"
                        "TOP RECOMMENDATIONS:\n"
                        + "\n".join([f"• {rc['title']}" for rc in r['recs'][:4]])
                        + "\n\nPlease find your full PDF report attached."
                        "\n\nDr. David Adewuyi \nHeartShield Medical AI Division\n\n"
                        "DISCLAIMER: AI-assisted screening only — not a medical diagnosis."
                    )
                    ml = f"mailto:{r['email']}?subject={urllib.parse.quote(subj)}&body={urllib.parse.quote(body)}"
                    st.markdown(f"""
                    <a href="{ml}" target="_blank" style="display:block;text-align:center;
                       background:linear-gradient(135deg,#0891b2,#0e7490);color:#fff;
                       padding:0.72rem 1rem;border-radius:12px;font-family:Sora,sans-serif;
                       font-weight:700;font-size:0.95rem;text-decoration:none;
                       box-shadow:0 4px 20px rgba(8,145,178,0.35);margin-top:0.1rem;">
                       📧 Send Summary to Email
                    </a>
                    <p style="color:{TEXT_HINT};font-size:0.76rem;text-align:center;margin-top:0.5rem">
                    Opens your mail client — attach the PDF you downloaded above.
                    </p>
                    """, unsafe_allow_html=True)
                else:
                    st.info("Enter your email above to enable the email button.")
        st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════
#  TAB 2 — BULK
# ══════════════════════════════════
with tab2:
    st.markdown(f'<div class="card"><div class="card-title">📂 Bulk CSV Prediction</div>', unsafe_allow_html=True)
    st.markdown(f'<p style="color:{TEXT_SUB};font-size:0.87rem;margin-bottom:0.8rem">Required columns: Age, Sex, ChestPainType, RestingBP, Cholesterol, FastingBS, RestingECG, MaxHR, ExerciseAngina, Oldpeak, ST_Slope</p>', unsafe_allow_html=True)
    up = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)

    if up is not None:
        df = pd.read_csv(up)
        st.dataframe(df.head(), use_container_width=True)
        st.markdown(f'<p style="color:{TEXT_SUB};font-size:0.85rem">{len(df)} records loaded</p>', unsafe_allow_html=True)
        if st.button("▶️ Run Bulk Prediction"):
            with st.spinner(f"Running predictions on {len(df)} records…"):
                results = [m.predict(df) for m in models]
                out = df.copy()
                for i in range(4):
                    out[f'{algorithms[i]}_Pred'] = results[i]
                out['Votes'] = out[[f'{algorithms[i]}_Pred' for i in range(4)]].sum(axis=1)
                out['Ensemble_Result'] = (out['Votes'] >= 2).astype(int)
                out['Label'] = out['Ensemble_Result'].apply(lambda x: "Heart Disease" if x == 1 else "No Heart Disease")

            dn = int(out['Ensemble_Result'].sum())
            hn = len(out) - dn
            st.success(f"✅ Done — {len(out)} records processed")
            st.markdown(f"""
            <div class="stat-grid">
              <div class="stat-cell"><div class="stat-num" style="color:#ef4444">{dn}</div><div class="stat-lbl">Heart Disease</div></div>
              <div class="stat-cell"><div class="stat-num" style="color:#10b981">{hn}</div><div class="stat-lbl">Healthy</div></div>
              <div class="stat-cell"><div class="stat-num" style="color:{TITLE_COLOR}">{round(dn/len(out)*100,1)}%</div><div class="stat-lbl">Positive Rate</div></div>
            </div>
            """, unsafe_allow_html=True)
            st.dataframe(out, use_container_width=True)
            st.download_button("⬇️ Download Results CSV", out.to_csv(index=False).encode(), "heart_predictions.csv", "text/csv")


# ══════════════════════════════════
#  TAB 3 — HISTORY
# ══════════════════════════════════
with tab3:
    st.markdown('<div class="card"><div class="card-title">📋 Prediction History</div>', unsafe_allow_html=True)
    if not st.session_state.prediction_history:
        st.info("No predictions made yet. Head to 🩺 Predict to get started.")
    else:
        total = len(st.session_state.prediction_history)
        pos   = sum(1 for h in st.session_state.prediction_history if h['result'] == 1)
        st.markdown(f"""
        <div class="stat-grid">
          <div class="stat-cell"><div class="stat-num" style="color:{TITLE_COLOR}">{total}</div><div class="stat-lbl">Total</div></div>
          <div class="stat-cell"><div class="stat-num" style="color:#ef4444">{pos}</div><div class="stat-lbl">Positive</div></div>
          <div class="stat-cell"><div class="stat-num" style="color:#10b981">{total-pos}</div><div class="stat-lbl">Negative</div></div>
        </div>
        """, unsafe_allow_html=True)
        for h in reversed(st.session_state.prediction_history):
            bc = "hist-pos" if h["result"] == 1 else "hist-neg"
            bt = "💔 Heart Disease" if h["result"] == 1 else "💚 Healthy"
            st.markdown(f"""
            <div class="hist-item">
              <div>
                <div class="hist-name">{h['name']}</div>
                <div class="hist-date">🕐 {h['date']}  •  Age {h['age']}  •  {h['votes']}/4 votes</div>
              </div>
              <span class="hist-badge {bc}">{bt}</span>
            </div>""", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑️ Clear History"):
            st.session_state.prediction_history = []
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)


# ══════════════════════════════════
#  TAB 4 — MODEL INFO
# ══════════════════════════════════
with tab4:
    st.markdown(f"""
    <div class="card">
      <div class="card-title">🔍 How HeartShield Works</div>
      <p style="color:{TEXT_SUB};line-height:1.8;margin-bottom:1rem">
        HeartShield uses a <strong style="color:{TITLE_COLOR}">Voting Ensemble</strong> of four machine learning models.
        Each independently analyses your 11 clinical inputs and casts a vote.
        If <strong style="color:{TITLE_COLOR}">2 or more models</strong> vote positive, heart disease is flagged.
      </p>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;margin-bottom:1.2rem">
        <div style="background:{MINI_CARD};border-radius:12px;padding:1rem;border-left:3px solid {TITLE_COLOR}">
          <div style="color:{TITLE_COLOR};font-weight:700;margin-bottom:0.4rem">🌳 Decision Tree</div>
          <div style="color:{MINI_TEXT};font-size:0.85rem;line-height:1.5">Rule-based splits on clinical thresholds. Highly interpretable — mirrors how clinicians reason through symptoms.</div>
        </div>
        <div style="background:{MINI_CARD};border-radius:12px;padding:1rem;border-left:3px solid #0891b2">
          <div style="color:#0891b2;font-weight:700;margin-bottom:0.4rem">📈 Logistic Regression</div>
          <div style="color:{MINI_TEXT};font-size:0.85rem;line-height:1.5">Statistical linear classifier. Produces calibrated probability scores — a time-tested medical prediction method.</div>
        </div>
        <div style="background:{MINI_CARD};border-radius:12px;padding:1rem;border-left:3px solid #10b981">
          <div style="color:#059669;font-weight:700;margin-bottom:0.4rem">🌲 Random Forest</div>
          <div style="color:{MINI_TEXT};font-size:0.85rem;line-height:1.5">Ensemble of 100+ decision trees. Robust against overfitting, captures complex non-linear clinical interactions.</div>
        </div>
        <div style="background:{MINI_CARD};border-radius:12px;padding:1rem;border-left:3px solid #7c3aed">
          <div style="color:#7c3aed;font-weight:700;margin-bottom:0.4rem">⚙️ SVM</div>
          <div style="color:{MINI_TEXT};font-size:0.85rem;line-height:1.5">Support Vector Machine using an optimal hyperplane. Excellent generalisation on structured clinical data.</div>
        </div>
      </div>
      <div style="background:{FEAT_BG};border-radius:10px;padding:1rem;border:1px solid {FEAT_BOR}">
        <div style="color:{FEAT_TITLE};font-weight:600;margin-bottom:0.5rem">📊 11 Input Features Analysed</div>
        <div>
          <span class="stat-badge">Age</span><span class="stat-badge">Sex</span>
          <span class="stat-badge">Chest Pain Type</span><span class="stat-badge">Resting BP</span>
          <span class="stat-badge">Cholesterol</span><span class="stat-badge">Fasting Blood Sugar</span>
          <span class="stat-badge">Resting ECG</span><span class="stat-badge">Max Heart Rate</span>
          <span class="stat-badge">Exercise Angina</span><span class="stat-badge">Oldpeak</span>
          <span class="stat-badge">ST Slope</span>
        </div>
      </div>
    </div>
    <div class="card">
      <div class="card-title">📋 What's in Your PDF Report</div>
      <div style="display:flex;flex-direction:column;gap:0.6rem">
        {"".join([f'<div style="display:flex;gap:0.7rem;align-items:center"><span>{ic}</span><span style="color:{TEXT_SUB};font-size:0.86rem">{tx}</span></div>' for ic, tx in [
          ("🔵","Patient header with report ID, date & issuing physician"),
          ("🟡","Clinical inputs colour-coded NORMAL / ELEVATED / HIGH"),
          ("🟠","Individual votes from all 4 ML models"),
          ("🟢","Final verdict box — highlighted red or green"),
          ("💡","Up to 5 personalised clinical recommendations"),
          ("✍️","Digital signature by Dr. David Adewuyi, MBBS FWACP"),
          ("📌","Footer disclaimer + HeartShield branding"),
        ]])}
      </div>
    </div>
    <div class="card" style="border-color:{DISC_BOR}">
      <div class="card-title">⚠️ Disclaimer</div>
      <p style="color:{DISC_TEXT};font-size:0.875rem;line-height:1.7;margin:0">
        HeartShield is designed for <strong style="color:{DISC_STRONG}">educational and research purposes only</strong>.
        Predictions must not replace professional medical advice, diagnosis, or treatment.
        Always consult a qualified healthcare professional for any health concerns.
      </p>
    </div>
    """, unsafe_allow_html=True)
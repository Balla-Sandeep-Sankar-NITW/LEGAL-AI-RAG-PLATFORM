import streamlit as st
import time


from ingestion import extract_text, clean_text
from processing import (
    split_into_clauses,
    is_legal_document,
    classify_document,
    detect_risks,
    simplify_clause,
    explain_terms,
    translate_text,
    text_to_audio
)

# ======================================
# PAGE CONFIG
# ======================================
st.set_page_config(page_title="Legal Risk Intelligence System", layout="wide")

# ======================================
# ADVANCED UI + ANIMATIONS
# ======================================
st.markdown("""
<style>

            
/* ===== STREAMLIT TOP HEADER BAR (DEPLOY BAR) ===== */

/* Main top header */
header[data-testid="stHeader"] {
    background: #000000 !important;
    box-shadow: none !important;
    border-bottom: 1px solid #111 !important;
}

/* Deploy button + icons */
header[data-testid="stHeader"] button,
header[data-testid="stHeader"] svg {
    color: #ffffff !important;
}

/* Three-dot menu */
header[data-testid="stHeader"] [data-testid="stToolbar"] {
    background: transparent !important;
}

/* Remove white spacing */
header[data-testid="stHeader"]::before {
    background: #000000 !important;
}

/* Prevent header overlap glow */
header[data-testid="stHeader"] * {
    background-color: transparent !important;
}

            
/* ===============================
   FILE UPLOAD – PREMIUM STYLING
   =============================== */

/* Outer upload container */
div[data-testid="stFileUploader"] {
    background: rgba(255, 255, 255, 0.06);
    border-radius: 22px;
    padding: 28px;
    border: 2px dashed rgba(59, 130, 246, 0.7);
    box-shadow:
        0 0 0 1px rgba(255,255,255,0.05),
        0 15px 40px rgba(0,0,0,0.45);
    transition: all 0.35s ease;
}

/* Hover effect */
div[data-testid="stFileUploader"]:hover {
    border-color: #3b82f6;
    box-shadow:
        0 0 0 1px rgba(59,130,246,0.5),
        0 0 25px rgba(59,130,246,0.35);
    transform: translateY(-2px);
}

/* Inner upload card */
div[data-testid="stFileUploader"] section {
    background: rgba(255, 255, 255, 0.92);
    border-radius: 18px;
    padding: 22px;
}

/* Upload text */
div[data-testid="stFileUploader"] span,
div[data-testid="stFileUploader"] p {
    color: #1f2937 !important;
    font-weight: 500;
}

/* Limit text */
div[data-testid="stFileUploader"] small {
    color: #6b7280 !important;
    font-size: 0.85rem;
}

/* Browse files button */
div[data-testid="stFileUploader"] button {
    background: linear-gradient(135deg, #2563eb, #3b82f6);
    color: white !important;
    font-weight: 600;
    border-radius: 14px;
    padding: 10px 22px;
    border: none;
    box-shadow: 0 8px 20px rgba(37,99,235,0.45);
    transition: all 0.25s ease;
}

/* Browse button hover */
div[data-testid="stFileUploader"] button:hover {
    background: linear-gradient(135deg, #1d4ed8, #2563eb);
    transform: translateY(-1px) scale(1.04);
    box-shadow: 0 12px 28px rgba(37,99,235,0.6);
}

/* Remove default focus ring */
div[data-testid="stFileUploader"] button:focus {
    outline: none;
    box-shadow: 0 0 0 2px rgba(59,130,246,0.6);
}


/* ==============================
   GLOBAL
============================== */
.stApp {
    background-color: #0e1117;
    color: #e5e7eb;
    font-family: Inter, system-ui, sans-serif;
}

html, body, [class*="css"] {
    color: black !important;
}

/* ==============================
   HEADER
============================== */
.main-header {
    font-size: 2.5rem;
    font-weight: 700;
    text-align: center;
    color: #f9fafb;
    margin-bottom: 6px;
}

.subtitle {
    text-align: center;
    font-size: 1rem;
    color: #9ca3af;
    margin-bottom: 28px;
}

/* ==============================
   CARDS
============================== */
.glass, .metric {
    background: #111827;
    border: 1px solid #1f2937;
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 20px;
}

/* ==============================
   FILE UPLOADER (FULLY STYLED)
============================== */
.stFileUploader {
    background: #111827;
    border: 2px dashed #2563eb;
    border-radius: 14px;
    padding: 18px;
    color : white;
}

.stFileUploader:hover {
    border-color: #3b82f6;
}
            


.stFileUploader label {
    color: #e5e7eb !important;
}

/* Browse Files Button */
.stFileUploader button {
    background-color: #2563eb !important;
    color: white !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    border: none !important;
    padding: 0.5rem 1.2rem !important;
}

.stFileUploader button:hover {
    background-color: #1d4ed8 !important;
}

/* ==============================
   BUTTONS
============================== */
.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    padding: 0.6rem 1.4rem;
    font-weight: 600;
    border: none;
}

.stButton button:hover {
    background-color: #1d4ed8;
}

/* ==============================
   SIDEBAR
============================== */
section[data-testid="stSidebar"] {
    background-color: #020617;
    border-right: 1px solid #1f2937;
}

section[data-testid="stSidebar"] * {
    color: #e5e7eb !important;
}

/* Selectbox, Toggle */
.stSelectbox, .stToggle {
    background: #111827;
    border-radius: 10px;
}

/* ==============================
   INFO / ALERT BOXES
============================== */
.stInfo, .stWarning, .stSuccess {
    background-color: #111827 !important;
    border: 1px solid #1f2937 !important;
    border-radius: 10px !important;
    color: #e5e7eb !important;
}

/* ==============================
   PROGRESS BAR
============================== */
.stProgress > div > div > div {
    background-color: #22c55e;
}

.stProgress span {
    color: #ffffff !important;
}

/* ==============================
   RISK TAGS
============================== */
.high {
    background: #ef4444;
    color: white;
    padding: 6px 12px;
    border-radius: 8px;
    font-weight: 600;
}

.medium {
    background: #f59e0b;
    color: black;
    padding: 6px 12px;
    border-radius: 8px;
    font-weight: 600;
}

.low {
    background: #22c55e;
    color: black;
    padding: 6px 12px;
    border-radius: 8px;
    font-weight: 600;
}

/* ==============================
   RISK METER
============================== */
.meter {
    width: 100%;
    height: 12px;
    background: #1f2937;
    border-radius: 999px;
    overflow: hidden;
}

.meter-fill {
    height: 100%;
    border-radius: 999px;
}

/* ==============================
   REMOVE COLOR CHAOS
============================== */
h1, h2, h3, h4 {
    color: #f9fafb;
}

p {
    color: #9ca3af;
}
            
/* Selected value text */
section[data-testid="stSidebar"] 
div[data-baseweb="select"] 
span {
    color: #000000 !important;
    font-weight: 600;
}

/* Dropdown menu options */
section[data-testid="stSidebar"] 
ul li {
    color: #000000 !important;
}

/* Dropdown background */
section[data-testid="stSidebar"] 
div[data-baseweb="select"] > div {
    background-color: #000000 !important;
}

/* Arrow icon */
section[data-testid="stSidebar"] 
svg {
    fill: #ffffff !important;
}

/* Force uploader title text to white */
div[data-testid="stFileUploader"] p {
    color: #ffffff !important;
}

/* Specifically target the "Upload Legal Document" text */
div[data-testid="stFileUploader"] [data-testid="stMarkdownContainer"] p {
    color: #ffffff !important;
    font-weight: 600;
}
              
</style>
""", unsafe_allow_html=True)


# ======================================
# HEADER
# ======================================
st.markdown("<div class='main-header'>⚖️ Legal Risk Intelligence System</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>AI-powered legal document analysis with explainable risk detection</div>",

    unsafe_allow_html=True
)

# ======================================
# SIDEBAR CONTROLS
# ======================================
use_llm = st.sidebar.toggle("🧠 Enable Plain-English Explanation", True)

st.sidebar.markdown("### 🌍 Language")
language = st.sidebar.selectbox(
    "Choose explanation language",
    [
        "English",
        "Hindi",
        "Telugu",
        "Tamil",
        "Malayalam",
        "Kannada",
        "Marathi"
    ]
)


# ======================================
# FILE UPLOAD
# ======================================
uploaded_file = st.file_uploader(
    "📤 Upload Legal Document",
    type=["pdf", "png", "jpg", "jpeg"]
)

# ======================================
# PIPELINE
# ======================================
if uploaded_file:
    with st.spinner("📄 Extracting text from document..."):
        raw_text = extract_text(uploaded_file)
        cleaned_text = clean_text(raw_text)

    if not is_legal_document(cleaned_text):
        st.warning("⚠️ This does not appear to be a legal document.")
        st.stop()

    doc_type = classify_document(cleaned_text)
    clauses = split_into_clauses(cleaned_text)

    # ======================================
    # ANALYSIS PROGRESS ANIMATION
    # ======================================
    progress = st.progress(0)
    status = st.empty()

    for i in range(0, 101, 20):
        status.markdown(f"🔍 Analyzing document… {i}%")
        progress.progress(i)
        time.sleep(0.15)

    # ======================================
    # DASHBOARD COUNTS
    # ======================================
    high = medium = low = 0

    for clause in clauses:
        for r in detect_risks(clause):
            if r["severity"] == "HIGH":
                high += 1
            elif r["severity"] == "MEDIUM":
                medium += 1
            else:
                low += 1

    c1, c2, c3 = st.columns(3)
    c1.markdown(f"<div class='metric'><h2>{high}</h2><p>🔴 High Risk</p></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='metric'><h2>{medium}</h2><p>🟡 Medium Risk</p></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='metric'><h2>{low}</h2><p>🟢 Low Risk</p></div>", unsafe_allow_html=True)

    # ======================================
    # RISK METER
    # ======================================
    total = max(high + medium + low, 1)
    risk_score = int((high*3 + medium*2 + low) / (total*3) * 100)

    color = "#ef4444" if risk_score > 65 else "#f59e0b" if risk_score > 35 else "#22c55e"

    st.markdown("## 🎯 Overall Risk Meter")
    st.markdown(f"""
    <div class="meter">
        <div class="meter-fill" style="width:{risk_score}%; background:{color};"></div>
    </div>
    <p style="font-weight:700;margin-top:8px;">Risk Score: {risk_score}/100</p>
    """, unsafe_allow_html=True)

    # ======================================
    # ONE-PAGE SUMMARY
    # ======================================
    st.markdown("## 📄 One-Page Legal Summary")

    if risk_score > 65:
        st.markdown("<div class='high'>🚨 HIGH RISK DOCUMENT – Immediate legal review advised</div>", unsafe_allow_html=True)
    elif risk_score > 35:
        st.markdown("<div class='medium'>⚠️ MEDIUM RISK – Review clauses carefully</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='low'>✅ LOW RISK – No major red flags detected</div>", unsafe_allow_html=True)

    # ======================================
    # CLAUSE-WISE ANALYSIS
    # ======================================
    st.markdown("## 📑 Clause-wise Analysis")

    for i, clause in enumerate(clauses):
        st.markdown("<div class='glass'>", unsafe_allow_html=True)

        st.markdown(f"### Clause {i+1}")
        st.write(clause)

        if use_llm:
            plain_text = simplify_clause(clause)

            st.markdown("**🧠 Plain-English Meaning**")
            st.write(plain_text)

            english_audio = text_to_audio(plain_text, "English")
            if english_audio:
                st.audio(english_audio, format="audio/mp3")

            if language != "English":
                translated = translate_text(plain_text, language)
                st.markdown("**🌍 Local Language Explanation**")
                st.success(translated)

                local_audio = text_to_audio(translated, language)
                if local_audio:
                    st.audio(local_audio, format="audio/mp3")

        terms = explain_terms(clause)
        for t in terms:
            st.info(t)

        risks = detect_risks(clause)
        if risks:
            for r in risks:
                css = "high" if r["severity"] == "HIGH" else "medium"
                st.markdown(
                    f"<div class='{css}'>⚠️ {r['type']} ({r['severity']})</div>",
                    unsafe_allow_html=True
                )
        else:
            st.markdown("<div class='low'>✅ No obvious legal risks detected</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    

    # ======================================
    # DATA GATHERING FOR DOWNLOAD
    # ======================================
    full_report_text = f"⚖️ LEGAL RISK INTELLIGENCE REPORT\n{'='*40}\n"
    full_report_text += f"Document Type: {doc_type}\n"
    full_report_text += f"Overall Risk Score: {risk_score}/100\n"
    full_report_text += f"Summary: {high} High Risk, {medium} Medium Risk, {low} Low Risk detected.\n"
    full_report_text += f"{'='*40}\n\n"

    for i, clause in enumerate(clauses):
        full_report_text += f"### CLAUSE {i+1} ###\n"
        full_report_text += f"ORIGINAL TEXT: {clause}\n\n"
        
        # 1. Plain English Explanation
        explanation = simplify_clause(clause)
        full_report_text += f"PLAIN ENGLISH MEANING:\n{explanation}\n\n"
        
        # 2. Local Language Explanation (If selected)
        if language != "English":
            local_trans = translate_text(explanation, language)
            full_report_text += f"LOCAL LANGUAGE ({language}):\n{local_trans}\n\n"
        
        # 3. Specific Risks Found
        risks_found = detect_risks(clause)
        if risks_found:
            full_report_text += "RISKS DETECTED:\n"
            for r in risks_found:
                full_report_text += f"- [{r['severity']}] {r['type']}\n"
        else:
            full_report_text += "RISKS DETECTED: None\n"
            
        full_report_text += "\n" + "-"*30 + "\n\n"

    # ======================================
    # DOWNLOAD BUTTON IN SIDEBAR
    # ======================================
    st.sidebar.markdown("---")
    st.sidebar.download_button(
        label="📥 Download Full Analysis Results",
        data=full_report_text,
        file_name=f"Legal_Analysis_{doc_type.replace(' ', '_')}.txt",
        mime="text/plain"
    )
import os
import sys
import uuid
import io
import streamlit as st
from PIL import Image
from streamlit_mic_recorder import mic_recorder
from gtts import gTTS

# ── Ensure sibling packages are importable ──────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
for sub in ("services", "models", "vector_store"):
    path = os.path.join(BASE_DIR, sub)
    if path not in sys.path:
        sys.path.insert(0, path)

from query_pipeline import retrieve
from groq_service import generate_ai_answer, transcribe_audio, translate_text
from disease_inference import predict_disease
from schemes_data import search_schemes
from ui_translations import UI_LANG

# ─── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Kisan AI Assistant",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── State Management ──────────────────────────────────────────────────────────
if "current_mode" not in st.session_state:
    st.session_state.current_mode = "QA"
if "conversations" not in st.session_state:
    st.session_state.conversations = [] # list of dict: {id, q, kcc, other_kcc, ai}
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = None
if "enable_ai" not in st.session_state:
    st.session_state.enable_ai = True
if "ui_lang" not in st.session_state:
    st.session_state.ui_lang = "English"
if "target_language" not in st.session_state:
    st.session_state.target_language = "English"

# Get active UI dictionary
ui = UI_LANG[st.session_state.ui_lang]

# ─── CSS OVERHAUL ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800;900&display=swap');
    
    html, body, [class*="css"], .stApp, header[data-testid="stHeader"], [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif !important;
        background-color: #ffffff !important;
        color: #111111 !important;
    }
    
    [data-testid="stSidebar"] {
        background-color: #f8fafc !important;
        border-right: 1px solid #e2e8f0;
    }

    /* Huge Bold Hero Title */
    .hero-title {
        text-align: center;
        font-size: 4rem;
        font-weight: 900;
        color: #1B5E20;
        margin-bottom: 0.2rem;
        letter-spacing: -1px;
    }
    .hero-title span {
        color: #F9A825; /* Yellow Accent */
    }
    
    .hero-subtitle {
        text-align: center; 
        color: #4B5563; 
        font-weight: 600; 
        font-size: 1.25rem;
        margin-bottom: 1.5rem;
    }

    /* Styling for the 3 Square Navigation Feature Cards via :has selector */
    div[data-testid="stVerticalBlock"] > div:has(.nav-start) + div[data-testid="stHorizontalBlock"] .stButton > button {
        height: 180px !important;
        border-radius: 20px !important;
        background-color: #ffffff !important;
        border: 2px solid #e2e8f0 !important;
        color: #1e293b !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        font-size: 1.4rem !important;
        font-weight: 800 !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
        transition: all 0.2s ease-in-out !important;
        white-space: pre-wrap !important;
        line-height: 1.6 !important;
    }

    div[data-testid="stVerticalBlock"] > div:has(.nav-start) + div[data-testid="stHorizontalBlock"] .stButton > button:hover {
        border-color: #22c55e !important;
        box-shadow: 0 10px 15px -3px rgba(34, 197, 94, 0.15) !important;
        transform: translateY(-5px) !important;
    }

    /* Active Nav Button */
    div[data-testid="stVerticalBlock"] > div:has(.nav-start) + div[data-testid="stHorizontalBlock"] .stButton > button[kind="primary"] {
        border-color: #15803d !important;
        background-color: #f0fdf4 !important;
        color: #15803d !important;
        box-shadow: 0 4px 6px -1px rgba(21, 128, 61, 0.2) !important;
    }

    /* General standard buttons (like Get Answer) */
    .stButton>button:not([kind="secondary"]) {
        font-weight: 800 !important;
        font-size: 1.3rem !important;
        border-radius: 12px !important;
        padding: 0.8rem 1rem !important;
        transition: 0.2s;
        background-color: #1B5E20 !important;
        color: white !important;
        border: none !important;
    }
    .stButton>button:not([kind="secondary"]):hover {
        background-color: #2E7D32 !important;
    }
    
    /* Input fields styling */
    .stTextInput input {
        font-size: 1.25rem !important;
        font-weight: 600 !important;
        padding: 1.2rem !important;
        border: 2px solid #D1D5DB !important;
        border-radius: 16px !important;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.02) !important;
        color: #111111 !important;
        background-color: #ffffff !important;
    }
    .stTextInput input:focus {
        border-color: #1B5E20 !important;
        box-shadow: 0 0 0 3px rgba(27,94,32,0.2) !important;
    }

    /* Answer Cards */
    .answer-card {
        background: #ffffff;
        border: 1px solid #E5E7EB;
        border-left: 8px solid #1B5E20;
        padding: 2rem;
        border-radius: 16px;
        margin-top: 1.5rem;
        box-shadow: 0 10px 20px rgba(0,0,0,0.05);
        color: #111111;
    }
    .answer-card.ai {
        border-left: 8px solid #F9A825;
        background: #FFFEF5;
    }
    
    .answer-card h4 {
        margin-top: 0;
        margin-bottom: 1.2rem;
        font-size: 1.4rem;
        font-weight: 900;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Sidebar Styling */
    .sidebar-title {
        color: #F9A825; /* Yellow Accent for Sidebar Header */
        font-weight: 900;
        font-size: 2.2rem;
        margin-bottom: 1rem;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    
    [data-testid="stSidebar"] .stButton > button {
        height: auto !important;
        border-radius: 10px !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        padding: 0.6rem !important;
        text-align: left !important;
        display: block !important;
        white-space: normal !important;
        background-color: #ffffff !important;
        color: #111111 !important;
        border: 1px solid #e2e8f0 !important;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        background-color: #f1f5f9 !important;
    }
    [data-testid="stSidebar"] .stButton > button[kind="primary"] {
        background-color: #1B5E20 !important;
        color: white !important;
    }
    
    /* Language Selection Custom Rectangular Boxes */
    .lang-btn {
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ─── Sidebar: History Collection ───────────────────────────────────────────────
with st.sidebar:
    st.markdown(f'<div class="sidebar-title">{ui["sb_title"]}</div>', unsafe_allow_html=True)
    
    if st.button(ui["sb_new_chat"], use_container_width=True, type="primary"):
        st.session_state.current_chat_id = None
        st.session_state.current_mode = "QA"
        st.rerun()
        
    st.write("---")
    
    # Expandable History
    with st.expander(ui["sb_history"], expanded=True):
        if not st.session_state.conversations:
            st.write(ui["sb_no_hist"])
        else:
            for conv in reversed(st.session_state.conversations):
                # Unique key for button
                btitle = conv["q"][:22] + "..." if len(conv["q"]) > 22 else conv["q"]
                
                if st.button(f"💬 {btitle}", key=f"hist_{conv['id']}", use_container_width=True):
                    st.session_state.current_chat_id = conv['id']
                    st.session_state.current_mode = "HISTORY"
                    st.rerun()

# ─── Main Content Title ────────────────────────────────────────────────────────
st.markdown(f'<div class="hero-title">{ui["title_kisan"]}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="hero-subtitle">{ui["subtitle"]}</div>', unsafe_allow_html=True)

# ─── Global Language Selection (Rectangular Boxes) ─────────────────────────────
st.markdown('<div class="lang-btn"></div>', unsafe_allow_html=True)
_, lc1, lc2, lc3, _ = st.columns([2, 1, 1, 1, 2])
with lc1:
    if st.button("English", type="primary" if st.session_state.ui_lang == "English" else "secondary", use_container_width=True):
        st.session_state.ui_lang = "English"
        st.session_state.target_language = "English"
        st.rerun()
with lc2:
    if st.button("हिंदी (Hindi)", type="primary" if st.session_state.ui_lang == "Hindi" else "secondary", use_container_width=True):
        st.session_state.ui_lang = "Hindi"
        st.session_state.target_language = "Hindi"
        st.rerun()
with lc3:
    if st.button("తెలుగు (Telugu)", type="primary" if st.session_state.ui_lang == "Telugu" else "secondary", use_container_width=True):
        st.session_state.ui_lang = "Telugu"
        st.session_state.target_language = "Telugu"
        st.rerun()
        
st.write("<br>", unsafe_allow_html=True)

# ─── Navigation Feature Cards ──────────────────────────────────────────────────
# The CSS strictly targets the columns block immediately following this marker!
st.markdown('<div class="nav-start"></div>', unsafe_allow_html=True)
nav1, nav2, nav3 = st.columns(3, gap="large")
with nav1:
    btn1 = st.button(ui["nav_ask"], type="primary" if st.session_state.current_mode in ["QA", "HISTORY"] else "secondary", use_container_width=True)
    if btn1:
        st.session_state.current_mode = "QA"
        st.session_state.current_chat_id = None
        st.rerun()
with nav2:
    btn2 = st.button(ui["nav_disease"], type="primary" if st.session_state.current_mode == "DISEASE" else "secondary", use_container_width=True)
    if btn2:
        st.session_state.current_mode = "DISEASE"
        st.rerun()
with nav3:
    btn3 = st.button(ui["nav_schemes"], type="primary" if st.session_state.current_mode == "SCHEMES" else "secondary", use_container_width=True)
    if btn3:
        st.session_state.current_mode = "SCHEMES"
        st.rerun()

st.divider()

# ─── Mode Handlers ─────────────────────────────────────────────────────────────

if st.session_state.current_mode == "QA":
    st.markdown(f"<h2 style='text-align:center; font-weight:900; color:#1B5E20; margin-bottom: 1.5rem;'>{ui['qa_header']}</h2>", unsafe_allow_html=True)
    
    # QA Layout 
    _, center_col, _ = st.columns([1, 2, 1])
    with center_col:
        
        # Target Language and AI Toggle (Properly Aligned)
        col_lang, col_ai = st.columns([1, 1])
        with col_lang:
            display_langs = {"English": "English", "Hindi": "हिंदी", "Telugu": "తెలుగు"}
            reverse_langs = {v: k for k, v in display_langs.items()}
            
            # Use localized names format in the dropdown box
            sel_val = st.selectbox(
                ui["qa_resp_lang"], 
                options=["English", "हिंदी", "తెలుగు"], 
                index=["English", "Hindi", "Telugu"].index(st.session_state.target_language),
                key="lang_select"
            )
            # Commit the selected back as exactly English/Hindi/Telugu to backend
            st.session_state.target_language = reverse_langs[sel_val]
            
        with col_ai:
            st.write("<br>", unsafe_allow_html=True) # Aligns checkbox physically with the selectbox
            st.session_state.enable_ai = st.checkbox(ui["qa_inc_ai"], value=st.session_state.enable_ai)
            
        # Input row with Mic inside a form for native "Enter to Submit" behavior
        with st.form("chat_form", clear_on_submit=True, border=False):
            
            # Create a cohesive container instead of a bordered form
            st.markdown("<div style='background-color:#F5F7F5; padding: 1.5rem; border-radius: 12px; border: 1px solid #E5E7EB;'>", unsafe_allow_html=True)
            
            col_q, col_mic = st.columns([4, 1])
            with col_q:
                # Pre-fill text box if we just recorded audio
                default_q = st.session_state.pop("pasted_audio_text", "")
                question = st.text_input("Question", value=default_q, placeholder=ui["qa_placeholder"], label_visibility="collapsed")
                st.write("<br>", unsafe_allow_html=True)
                submit_btn = st.form_submit_button(ui["qa_btn"], use_container_width=True, type="primary")
            with col_mic:
                # Handle the audio control directly next to the input
                st.write("<div style='margin-top: 2px;'></div>", unsafe_allow_html=True)
                audio_data = mic_recorder(start_prompt=f"🎤 {ui['qa_mic_start']}", stop_prompt=f"⏹ {ui['qa_mic_stop']}", format="wav", use_container_width=True, key="mic_rec")
            
            st.markdown("</div>", unsafe_allow_html=True)
        
        final_question = question.strip()
        is_audio = False
        if audio_data and "bytes" in audio_data:
            is_audio = True

        # Process audio to populate the input box (do not auto-submit)
        if is_audio:
            with st.spinner(ui["msg_transcribing"]):
                transcription = transcribe_audio(("audio.wav", audio_data["bytes"]))
                if not transcription.lower().startswith("error"):
                    # Translate the transcription to the target language immediately if needed
                    target_lang = st.session_state.target_language
                    if target_lang.lower() != "english":
                        transcription = translate_text(transcription, target_lang)
                        
                    # Push it to the session state so it renders in the text box next re-run
                    st.session_state.pasted_audio_text = transcription
                else:
                    st.error(transcription)
            st.rerun()

        if submit_btn:
            if final_question:
                with st.spinner(ui["msg_thinking"]):
                    # Initialize default values to avoid NameErrors if FAISS fails
                    best_matches = []
                    best_match = None
                    other_kcc = []
                    
                    # 1. FAISS Search
                    try:
                        raw_results = retrieve(final_question, top_k=5)
                        # Main result MUST be a good match (>= 0.30)
                        best_matches = [r for r in raw_results if r.get('score', 0) >= 0.30]
                        best_match = best_matches[0] if best_matches else None
                        
                        # Related searches can be the next best things regardless of strict threshold
                        other_kcc = raw_results[1:4] if raw_results and len(raw_results) > 1 else []
                    except Exception as e:
                        # Log error internally and fall back to pure AI
                        st.warning("⚠️ Local Database Search unavailable. Falling back to AI.")
                        best_match = None
                        best_matches = []
                        other_kcc = []
                    
                    # 2. AI Gen if enabled
                    ai_ans = None
                    ai_audio = None
                    lang = st.session_state.target_language
                    if st.session_state.enable_ai:
                        ai_ans, ai_audio = generate_ai_answer(final_question, best_matches, force=True, target_language=lang)
                        
                    # 3. Save to history
                    new_id = str(uuid.uuid4())
                    
                    # Store audio_summary too
                    ans_dict = {
                        "id": new_id, 
                        "q": final_question, 
                        "kcc": best_match, 
                        "other_kcc": other_kcc, 
                        "ai": ai_ans, 
                        "audio_summary": ai_audio,
                        "lang": lang
                    }
                    st.session_state.conversations.append(ans_dict)
                    st.session_state.current_chat_id = new_id
                    st.session_state.current_mode = "HISTORY"
                    st.rerun()
            else:
                st.warning(ui["msg_req_input"])


elif st.session_state.current_mode == "HISTORY":
    current_chat = next((c for c in st.session_state.conversations if c["id"] == st.session_state.current_chat_id), None)
    
    if current_chat:
        lang = st.session_state.target_language
        if current_chat.get('lang') != lang:
            with st.spinner(ui["msg_thinking"]):
                current_chat['q'] = translate_text(current_chat['q'], lang)
                if current_chat.get('ai'):
                    current_chat['ai'] = translate_text(current_chat['ai'], lang)
                if current_chat.get('audio_summary'):
                    current_chat['audio_summary'] = translate_text(current_chat['audio_summary'], lang)
                if current_chat.get('kcc'):
                    current_chat['kcc']['question'] = translate_text(current_chat['kcc']['question'], lang)
                    current_chat['kcc']['answer'] = translate_text(current_chat['kcc']['answer'], lang)
                if current_chat.get('other_kcc'):
                    for r in current_chat['other_kcc']:
                        r['question'] = translate_text(r['question'], lang)
                        r['answer'] = translate_text(r['answer'], lang)
                current_chat['lang'] = lang
                
        st.markdown(f"<h2 style='color:#1B5E20; font-weight:900;'>💬 {current_chat['q']}</h2>", unsafe_allow_html=True)
        
        # KCC Card
        best = current_chat['kcc']
        if best:
            kcc_card = f"""
            <div class="answer-card">
                <h4 style="color:#1B5E20;">📚 {ui['kcc_expert']} <span style="font-size:0.9rem; background:#E8F5E9; padding:4px 10px; border-radius:12px; font-weight:800; margin-left:12px; color:#1B5E20;">{ui['kcc_conf']} {best['score']:.2f}</span></h4>
                <p style="color:#6B7280; font-size:1.1rem; font-weight:600; margin-bottom:0.8rem;">{ui['kcc_match']} <em>"{best.get('question', '')}"</em></p>
                <p style="font-weight:700; font-size:1.25rem; color:#111111; line-height:1.6;">{best.get('answer', '')}</p>
            </div>
            """
            st.markdown(kcc_card, unsafe_allow_html=True)
            
            # Other KCC Matches
            if current_chat.get('other_kcc'):
                show_related = st.checkbox(ui['kcc_related'], value=False, key=f"rel_{current_chat['id']}")
                if show_related:
                    st.markdown("<div style='background-color:#F5F7F5; padding:1.5rem; border-radius:12px; margin-top:1rem; border:1px solid #E5E7EB;'>", unsafe_allow_html=True)
                    st.markdown(f"<h4 style='color:#1B5E20; margin-top:0;'>{ui['kcc_related_hdr']}</h4>", unsafe_allow_html=True)
                    for r in current_chat['other_kcc'][:3]: # Limit to 3 other questions as requested
                        st.markdown(f"**Q:** {r.get('question', 'N/A')}")
                        st.markdown(f"<span style='color:#1B5E20;'>**A:** {r.get('answer', 'N/A')}</span>", unsafe_allow_html=True)
                        st.caption(f"{ui['kcc_score']} {r.get('score', 0):.2f}")
                        st.divider()
                    st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info(ui["kcc_no_match"])
            
        # AI Card
        if current_chat.get('ai'):
            ai_card = f"""
            <div class="answer-card ai">
                <h4 style="color:#F9A825;">{ui['ai_exp']} ({display_langs.get(current_chat.get('lang', 'English'), 'English') if 'display_langs' in locals() else current_chat.get('lang', 'English')})</h4>
                <div style="font-size:1.2rem; color:#111111; line-height:1.7; font-weight:600;">{current_chat['ai']}</div>
            </div>
            """
            st.markdown(ai_card, unsafe_allow_html=True)
            
            # gTTS Text-to-Speech Engine
            lang_code_map = {"English": "en", "Hindi": "hi", "Telugu": "te"}
            target_code = lang_code_map.get(current_chat.get('lang', 'English'), "en")
            
            # Use columns to position the audio player neatly
            st.write("<br>", unsafe_allow_html=True)
            aud_col, _ = st.columns([2, 1])
            with aud_col:
                with st.spinner(ui["ai_gen_audio"].replace("{lang}", current_chat.get('lang', 'English'))):
                    try:
                        # Use the 1-sentence precise summary to avoid lag
                        short_text = current_chat.get('audio_summary', current_chat['ai'])
                        if not short_text: short_text = current_chat['ai']
                        tts = gTTS(text=short_text, lang=target_code, slow=False)
                        fp = io.BytesIO()
                        tts.write_to_fp(fp)
                        fp.seek(0)
                        st.audio(fp, format='audio/mp3')
                    except Exception as e:
                        st.warning(f"Could not generate text-to-speech audio: {e}")
            
    else:
        st.session_state.current_mode = "QA"
        st.rerun()


elif st.session_state.current_mode == "DISEASE":
    col1, col2 = st.columns([1, 1], gap="large")
    with col1:
        st.markdown(f"<h3 style='font-weight:800;'>{ui['dis_hdr']}</h3>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader(ui['dis_upload'], type=["jpg", "jpeg", "png"], label_visibility="collapsed")
        if uploaded_file:
            image = Image.open(uploaded_file)
            st.image(image, caption='Uploaded Image', use_container_width=True)
            
            st.write("<br>", unsafe_allow_html=True)
            if st.button(ui['dis_btn'], use_container_width=True, type="primary"):
                with st.spinner(ui['dis_analyzing']):
                    try:
                        disease_name, solution, confidence = predict_disease(image)
                        
                        # Translate if UI language is not English
                        if st.session_state.target_language.lower() != "english":
                            solution = translate_text(solution, st.session_state.target_language)
                            disease_name = translate_text(disease_name, st.session_state.target_language)
                            
                        st.session_state.d_pred = {"name": disease_name, "sol": solution, "conf": confidence}
                    except FileNotFoundError:
                        st.error(ui["dis_err_model"])
                        
    with col2:
        if "d_pred" in st.session_state and uploaded_file:
            pd = st.session_state.d_pred
            st.markdown(f"""
            <div class="answer-card" style="margin-top:0;">
                <h3 style="margin-top:0; color:#1B5E20; font-weight:900; font-size:2.2rem;">🦠 {pd['name']}</h3>
                <div style="font-weight:800; font-size:1.2rem; color:#4B5563; margin-top:1.5rem; margin-bottom:0.5rem;">{ui['dis_ai_conf']}</div>
            </div>
            """, unsafe_allow_html=True)
            
            st.progress(pd["conf"], text=f"{pd['conf']*100:.1f} {ui['dis_match']}")
            
            st.markdown(f"""
            <div class="answer-card ai" style="margin-top:1.5rem;">
                <h4 style="margin-top:0; color:#F9A825; font-size:1.5rem;">{ui['dis_treat']}</h4>
                <div style="color:#111111; font-weight:700; font-size:1.25rem; line-height:1.6; margin-top:1rem;">{pd['sol']}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            if not uploaded_file:
                st.info(ui["dis_info"])


elif st.session_state.current_mode == "SCHEMES":
    st.write("<br>", unsafe_allow_html=True)
    
    # Medium search bar for schemes
    _, center_col, _ = st.columns([1, 2, 1])
    with center_col:
        query = st.text_input(ui["sch_placeholder"], placeholder=ui["sch_placeholder"], label_visibility="collapsed")
        
    schemes = search_schemes(query, lang=st.session_state.ui_lang)
    
    st.write("<br>", unsafe_allow_html=True)
    if not schemes:
        st.info(ui["sch_no_match"])
    else:
        central = [s for s in schemes if s.get("category") == "central"]
        ts = [s for s in schemes if s.get("category") == "ts"]
        ap = [s for s in schemes if s.get("category") == "ap"]
        
        def render_category(title, scheme_list):
            if scheme_list:
                st.markdown(f"<h2 style='font-weight:900; color:#F9A825; padding-top:1rem; border-bottom: 3px solid #e2e8f0; padding-bottom: 0.5rem; margin-top:2rem;'>{title}</h2>", unsafe_allow_html=True)
                for s in scheme_list:
                    st.markdown(f"<h3 style='font-weight:800; color:#1B5E20; padding-top:1rem;'>🏛 {s['name']}</h3>", unsafe_allow_html=True)
                    with st.expander(ui["sch_click"]):
                        st.markdown(f"<p style='font-size:1.15rem; color:#111;'><strong style='color:#1B5E20;'>{ui['sch_ben']}</strong> {s['benefits']}</p>", unsafe_allow_html=True)
                        st.markdown(f"<p style='font-size:1.15rem; color:#111;'><strong style='color:#1B5E20;'>{ui['sch_eli']}</strong> {s['eligibility']}</p>", unsafe_allow_html=True)
                        st.markdown(f"<p style='font-size:1.15rem; color:#111;'><strong style='color:#1B5E20;'>{ui['sch_app']}</strong> {s['application_process']}</p>", unsafe_allow_html=True)
                    st.divider()

        render_category(ui.get("sch_cat_central", "🇮🇳 Indian Government Schemes"), central)
        render_category(ui.get("sch_cat_ts", "📍 Telangana Government Schemes"), ts)
        render_category(ui.get("sch_cat_ap", "📍 Andhra Pradesh Government Schemes"), ap)
        
        # Fallback for any schemes that might not have a category assigned
        other = [s for s in schemes if s.get("category") not in ["central", "ts", "ap"]]
        if other:
            render_category("More Schemes", other)

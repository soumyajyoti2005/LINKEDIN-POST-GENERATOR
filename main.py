import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

st.set_page_config(layout="centered", page_title="LinkedIn Post Generator")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500&display=swap');

[data-testid="stAppViewContainer"] { background: #0a0a0f !important; }
[data-testid="stHeader"]           { background: transparent !important; }
[data-testid="stBottom"]           { background: #0a0a0f !important; }
#MainMenu, footer, header          { visibility: hidden; }

.block-container {
    padding-top: 2.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 800px !important;
}

div[data-baseweb="select"] > div {
    background: #1a1a28 !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #f0f0f5 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    font-weight: 500 !important;
}
div[data-baseweb="select"] svg { fill: #6366f1 !important; }
div[data-baseweb="popover"] ul  { background: #1a1a28 !important; }
div[data-baseweb="popover"] li  { color: #f0f0f5 !important; }
div[data-baseweb="popover"] li:hover { background: #22223a !important; }

.stSelectbox label {
    color: #5a5a6e !important;
    font-size: 10px !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
}

.stButton > button {
    background: linear-gradient(135deg, #6366f1, #818cf8) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    padding: 14px 32px !important;
    box-shadow: 0 4px 28px rgba(99,102,241,0.4) !important;
    width: 100% !important;
}
.stButton > button:hover {
    box-shadow: 0 8px 36px rgba(99,102,241,0.6) !important;
    transform: translateY(-2px) !important;
}

hr {
    border: none !important;
    border-top: 1px solid rgba(255,255,255,0.06) !important;
    margin: 0.5rem 0 !important;
}
</style>
""", unsafe_allow_html=True)

# ── HERO ──
st.markdown(
    '<div style="margin-bottom:32px;">'
    '<div style="display:inline-flex;align-items:center;gap:6px;padding:5px 14px;border-radius:99px;border:1px solid rgba(99,102,241,0.35);background:rgba(99,102,241,0.08);color:#818cf8;font-size:11px;letter-spacing:0.08em;text-transform:uppercase;margin-bottom:16px;font-family:DM Sans,sans-serif;">* AI POWERED</div>'
    '<div style="font-family:Syne,sans-serif;font-size:52px;font-weight:800;line-height:1.05;letter-spacing:-0.03em;color:#f0f0f5;margin-bottom:12px;">LinkedIn <span style="background:linear-gradient(135deg,#818cf8,#c084fc,#f472b6);-webkit-background-clip:text;-webkit-text-fill-color:transparent;">Post Generator</span></div>'
    '<div style="color:#9898aa;font-size:15px;font-weight:300;font-family:DM Sans,sans-serif;margin-bottom:20px;">Craft compelling posts in seconds - pick a topic, tune the style, hit generate.</div>'
    '<div style="display:flex;flex-wrap:wrap;gap:8px;">'
    '<span style="padding:5px 14px;border-radius:99px;border:1px solid rgba(255,255,255,0.07);background:#1a1a28;color:#9898aa;font-size:12px;">Productivity</span>'
    '<span style="padding:5px 14px;border-radius:99px;border:1px solid rgba(255,255,255,0.07);background:#1a1a28;color:#9898aa;font-size:12px;">Leadership</span>'
    '<span style="padding:5px 14px;border-radius:99px;border:1px solid rgba(255,255,255,0.07);background:#1a1a28;color:#9898aa;font-size:12px;">AI &amp; Technology</span>'
    '<span style="padding:5px 14px;border-radius:99px;border:1px solid rgba(255,255,255,0.07);background:#1a1a28;color:#9898aa;font-size:12px;">Career Growth</span>'
    '<span style="padding:5px 14px;border-radius:99px;border:1px solid rgba(255,255,255,0.07);background:#1a1a28;color:#9898aa;font-size:12px;">Entrepreneurship</span>'
    '</div>'
    '</div>',
    unsafe_allow_html=True
)

# ── CONTROLS ──
fs = FewShotPosts()

col1, col2, col3 = st.columns(3)
with col1:
    topic = st.selectbox("Tag / Topic", options=fs.get_tags(), key="Topic")
with col2:
    language = st.selectbox("Language", options=["English", "Hindi", "Hinglish"], key="lang")
with col3:
    length = st.selectbox("Length", options=["Short", "Medium", "Large"], key="length")

st.markdown("<hr>", unsafe_allow_html=True)

_, btn_col = st.columns([2, 1])
with btn_col:
    generate = st.button("✶ Generate Post")

# ── OUTPUT ──
if generate:
    with st.spinner("Generating your post..."):
        post = generate_post(topic, length, language)

    st.markdown(f"""
    <div style="background:#111118;border:1px solid rgba(255,255,255,0.08);
        border-radius:16px;padding:24px 28px 28px;margin-top:20px;">
        <div style="display:flex;align-items:center;gap:10px;font-size:11px;
            font-weight:600;color:#5a5a6e;text-transform:uppercase;
            letter-spacing:0.1em;font-family:'DM Sans',sans-serif;margin-bottom:16px;">
            <div style="width:3px;height:16px;border-radius:2px;
                background:linear-gradient(to bottom,#6366f1,#c084fc);flex-shrink:0;"></div>
            Generated Post
        </div>
        <div style="color:#e0e0ea;font-size:15px;line-height:1.78;
            white-space:pre-wrap;font-family:'DM Sans',sans-serif;">{post}</div>
    </div>
    """, unsafe_allow_html=True)
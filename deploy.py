import streamlit as st
import joblib
import os

st.set_page_config(
    page_title="Nepali News Classifier",
    page_icon="📰",
    layout="centered"
)


st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #ffffff, #f5f7fb);
    color: #111111;
}

h1 {
    text-align: center;
    font-size: 2.6rem;
    font-weight: 700;
    color: #111111;
}

p {
    text-align: center;
    font-size: 1.05rem;
    color: #333333;
}

textarea {
    border-radius: 14px !important;
    font-size: 15px !important;
    padding: 14px !important;
    background-color: #ffffff !important;
    color: #111111 !important;
    border: 1px solid #d0d7e2 !important;
}

textarea::placeholder {
    font-size: 13px;
    color: #888888;
}

.stButton > button {
    width: 100%;
    background:  #64B5F6;
    color: #ffffff !important;           
    font-size: 15px;
    font-weight: 600;
    border-radius: 8px;
    padding: 8px 16px;
    border: none;
    transition: background 0.3s ease;
}

.stButton > button:hover {
    background: #42A5F5;
}

/* Success / info boxes */
.stAlert {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------- MODEL ----------
@st.cache_resource
def load_model():
    base_dir = os.path.dirname(__file__)
    return joblib.load(os.path.join(base_dir, "model.joblib"))

model = load_model()

st.title("📰 नेपाली समाचार वर्गीकरण प्रणाली")
st.markdown(
    "तलको बाकसमा **नेपाली समाचारको पाठ** प्रविष्ट गर्नुहोस्।  \n"
    "<span style='font-size:0.9rem; color:#555;'>Enter Nepali news text below to identify its category.</span>",
    unsafe_allow_html=True
)

st.subheader("🚀 छिटो परीक्षणका लागि नमुना समाचार")

examples = {
    "देश": "सरकारले आगामी आर्थिक वर्षका लागि नीति तथा कार्यक्रम सार्वजनिक गरेको छ। संघीय संसदमा प्रस्तुत कार्यक्रममा पूर्वाधार विकास र रोजगारीलाई प्राथमिकता दिइएको छ।",
    "खेलकुद": "एसीसी पुरुष प्रिमियर कपअन्तर्गत नेपालले सिंगापुरलाई पराजित गर्दै सेमिफाइनलमा स्थान सुरक्षित गरेको छ।",
    "अर्थ": "विदेशी मुद्राको सञ्चिति बढेसँगै नेपाल राष्ट्र बैंकले आर्थिक सूचकहरूमा सुधार देखिएको जनाएको छ।",
    "मनोरञ्जन": "लोकप्रिय गायकको नयाँ गीत सार्वजनिक भएको केही घण्टामै युट्युब ट्रेन्डिङ सूचीमा प्रवेश गरेको छ।",
}

cols = st.columns(len(examples))
for col, (label, text) in zip(cols, examples.items()):
    if col.button(f"📰 {label}"):
        st.session_state["news_text"] = text

st.markdown("### ✍️ समाचार पाठ")

news_text = st.text_area(
    label="",
    height=260,
    key="news_text",
    placeholder="यहाँ नेपाली समाचारको पूरा पाठ लेख्नुहोस्…"
)

# spell-checker: disable
if st.button("🔎 समाचार वर्ग पहिचान गर्नुहोस्"):
    if not news_text.strip():
        st.warning("कृपया पहिले नेपाली समाचारको पाठ लेख्नुहोस्।\n\nPlease enter news text before predicting.")
    else:
        prediction = model.predict([news_text])[0]

        st.success(f"🗂️ अनुमानित समाचार श्रेणी: **{prediction}**")
        st.caption("Predicted news category")

        if hasattr(model, "predict_proba"):
            confidence = model.predict_proba([news_text]).max()
            st.info(f"📊 Confidence score: **{confidence:.2%}**")

# spell-checker: enable

st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; font-size: 0.9em; color:#555;">
        👨‍💻 Built with ❤️ by <b>Shiv Yadav</b><br>
        <span style="font-size:0.8em;">Nepali News Classification </span>
    </div>
    """,
    unsafe_allow_html=True
)

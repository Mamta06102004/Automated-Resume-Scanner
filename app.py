import streamlit as st
from sentence_transformers import SentenceTransformer, util
from pypdf import PdfReader
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Automated Resume Scanner",
    page_icon="📄",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #f8f9fa;
}

h1 {
    text-align: center;
    font-size: 42px;
}

h3 {
    text-align: center;
    color: #6c757d;
}

.stButton>button {
    width: 100%;
    height: 55px;
    font-size: 18px;
    border-radius: 15px;
    background: linear-gradient(90deg, #4facfe, #00f2fe);
    color: white;
    border: none;
    margin-top: 10px;
}

.stButton>button:hover {
    background: linear-gradient(90deg, #00f2fe, #4facfe);
    transform: scale(1.02);
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<h1>📄 Automated Resume Scanner</h1>", unsafe_allow_html=True)
st.markdown("<h3>AI-Powered ATS Resume Matching System</h3>", unsafe_allow_html=True)

# ---------------- MODEL LOAD ----------------
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

# ---------------- INPUT CARD ----------------
st.markdown('<div class="card">', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "📤 Upload Your Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "📝 Paste Job Description",
    height=180,
    placeholder="Paste the job description here..."
)

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ANALYZE BUTTON ----------------
if st.button("🔍 Analyze Resume"):
    if uploaded_file is None or job_description.strip() == "":
        st.error("❗ Please upload a resume and paste the job description.")
    else:
        with st.spinner("🤖 AI is analyzing your resume..."):
            time.sleep(1)

            reader = PdfReader(uploaded_file)
            resume_text = ""
            for page in reader.pages:
                resume_text += page.extract_text()

            resume_embedding = model.encode(resume_text, convert_to_tensor=True)
            jd_embedding = model.encode(job_description, convert_to_tensor=True)

            score = util.cos_sim(resume_embedding, jd_embedding).item()
            match_percentage = round(score * 100, 2)

        # ---------------- RESULT CARD ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📊 ATS Match Result")
        st.metric(label="Resume Match Score", value=f"{match_percentage}%")

        if match_percentage >= 70:
            st.success("🎯 STRONG MATCH — Your resume fits the job very well!")
        elif match_percentage >= 50:
            st.warning("⚠️ MODERATE MATCH — Some improvements recommended.")
        else:
            st.error("❌ WEAK MATCH — Resume needs significant improvements.")

        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown(
    "<p style='text-align:center; color:gray; margin-top:40px;'>"
    "Made with ❤️ using AI & Streamlit</p>",
    unsafe_allow_html=True
)

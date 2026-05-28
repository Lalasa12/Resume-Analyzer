import streamlit as st
from resume_parser import extract_text_from_pdf
from analyser import analyze_resume
# ── Page Setup ──────────────────────────────────────
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get instant honest feedback!")

# ── Job Role Selector ────────────────────────────────
job_role = st.selectbox(
    "Select the job role you are applying for:",
    [
        "Data Scientist",
        "Machine Learning Engineer",
        "Software Engineer",
        "Data Analyst",
        "Cyber Security Analyst",
        "Python Developer"
    ]
)

# ── File Upload ──────────────────────────────────────
uploaded_file = st.file_uploader("Upload your Resume (PDF only)", type=["pdf"])

# ── Analyze Button ───────────────────────────────────
if uploaded_file is not None:
    if st.button("🔍 Analyze My Resume"):
        with st.spinner("Reading your resume and analyzing..."):

            # Step 1: Extract text from PDF
            resume_text = extract_text_from_pdf(uploaded_file)

            # Step 2: Send to Gemini AI
            result = analyze_resume(resume_text, job_role)

        # ── Show Results ─────────────────────────────
        st.markdown("---")
        st.subheader("📊 Your Results")

        # Score display
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Overall Score", f"{result['overall_score']} / 10")
        with col2:
            st.metric("ATS Score", f"{result['ats_score']} / 100")

        st.markdown("---")

        # Strengths
        st.subheader("✅ Strengths")
        for s in result["strengths"]:
            st.success(s)

        # Weaknesses
        st.subheader("❌ Weaknesses")
        for w in result["weaknesses"]:
            st.error(w)

        # Missing Skills
        st.subheader("🔧 Missing Skills")
        for skill in result["missing_skills"]:
            st.warning(skill)

        # Quick Wins
        st.subheader("⚡ Quick Wins (Do This Week)")
        for tip in result["quick_wins"]:
            st.info(tip)

        # Verdict
        st.markdown("---")
        st.subheader("🎯 Final Verdict")
        st.write(result["verdict"])
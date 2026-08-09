import csv
import streamlit as st
import matplotlib.pyplot as plt
from modules.workflow import run_clauseai
from datetime import datetime

# ---------------- SAVE FEEDBACK ----------------
def save_feedback(rating, feedback_text):
    with open("feedback.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([rating, feedback_text])

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="ClauseAI",
    page_icon="📄",
    layout="wide"
)

# ---------------- CUSTOM UI STYLE ----------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to right, #e3f2fd, #fce4ec);
}

h1 {
    color: #2E7D32;
    text-align: center;
}

h2 {
    color: #1565C0;
}

.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}

.stDownloadButton>button {
    background-color: #2196F3;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("📄 ClauseAI - Contract Analysis System")

# ---------------- FILE UPLOAD ----------------
uploaded_file = st.file_uploader("Upload a contract (.txt)", type=["txt"])

if uploaded_file:
    contract_text = uploaded_file.read().decode("utf-8")

    # ---------------- PREVIEW ----------------
    st.subheader("📄 Document Preview")
    st.text_area("Preview", contract_text, height=200)

    # ---------------- CONFIG ----------------
    st.subheader("⚙️ Report Configuration")

    report_tone = st.selectbox(
        "Select Report Tone",
        ["Professional", "Simple Explanation", "Legal Expert", "Executive Summary"]
    )

    report_focus = st.selectbox(
        "Select Report Focus",
        ["Full Contract Analysis", "Risk Analysis Only", "Obligations Only", "Summary Only"]
    )

    # ---------------- BUTTON ----------------
    if st.button("🚀 Generate Report"):

        with st.spinner("Generating AI Report..."):
            result = run_clauseai(contract_text, report_tone, report_focus)

        st.success("✅ Report Generated!")

        # ---------------- METRICS ----------------
        st.subheader("📊 Key Metrics")

        col1, col2, col3 = st.columns(3)
        col1.metric("Risk Score", "75%", "High")
        col2.metric("Clauses Missing", "3")
        col3.metric("Compliance Level", "Medium")

        # ---------------- GRAPHS SIDE BY SIDE ----------------
        st.subheader("📊 Visual Analysis")

        labels = ['Compliance', 'Finance', 'Legal', 'Operations']
        scores = [70, 50, 80, 60]

        sizes = [40, 20, 25, 15]
        labels2 = ['Compliance', 'Finance', 'Legal', 'Operations']

        col1, col2 = st.columns(2)

        with col1:
            fig, ax = plt.subplots(figsize=(5, 3))
            ax.bar(labels, scores)
            ax.set_title("Risk Analysis")
            st.pyplot(fig)

        with col2:
            fig2, ax2 = plt.subplots(figsize=(4, 4))
            ax2.pie(sizes, labels=labels2, autopct='%1.1f%%')
            ax2.set_title("Issue Distribution")
            st.pyplot(fig2)

        # ---------------- REPORT ----------------
        st.subheader("📑 Generated Report")
        st.write(result)

        # ---------------- DOWNLOAD ----------------
        file_name = f"ClauseAI_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        st.download_button(
            label="⬇ Download Report",
            data=result,
            file_name=file_name,
            mime="text/plain"
        )

        # ---------------- FEEDBACK ----------------
        st.subheader("📝 Provide Feedback")

        rating = st.slider("Rate this report (1-5)", 1, 5, 3)
        feedback_text = st.text_area("Additional Feedback")

        if st.button("Submit Feedback"):
            save_feedback(rating, feedback_text)
            st.success("Thank you for your feedback!")
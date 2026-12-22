"""
Fake Job Offer Detector - Streamlit web application.

Run:  streamlit run app.py
Paste a job posting, press the button and see if it looks real or fake.
"""
import json
from pathlib import Path

import joblib
import streamlit as st

from red_flags import find_red_flags

MODEL_FILE = Path(__file__).parent / "model.pkl"
METRICS_FILE = Path(__file__).parent / "metrics.json"

EXAMPLE_FAKE = ("Data Entry Clerk - Work From Home. Earn up to $5,000 per month from the comfort of your home. "
                "No experience required. Flexible hours, immediate start. We pay weekly by wire transfer. "
                "To apply, send your full name, address and bank account details to our hiring manager by email. "
                "Training is provided. Apply today, positions are limited!")
EXAMPLE_REAL = ("Software Engineer - Backend. We are a growing fintech company based in Pune. You will design and build "
                "REST APIs in Python and Django, write unit tests, review code and work with a team of five engineers. "
                "Requirements: B.Tech or MCA in Computer Science, 2+ years of experience with Python, SQL and Git. "
                "Benefits: health insurance, 24 paid leaves and a learning budget. "
                "Apply through our careers page with your resume.")

st.set_page_config(page_title="Fake Job Offer Detector", page_icon="🕵️")


@st.cache_resource
def load_model():
    """Load the trained model once and keep it in memory."""
    if not MODEL_FILE.exists():
        return None, {}
    metrics = json.loads(METRICS_FILE.read_text()) if METRICS_FILE.exists() else {}
    return joblib.load(MODEL_FILE), metrics


def suspicious_words(model, text, top_n=6):
    """Words of this text that pushed the model towards 'fake'."""
    tfidf = model.named_steps["tfidf"]
    classifier = model.named_steps["classifier"]
    names = tfidf.get_feature_names_out()
    contribution = tfidf.transform([text]).multiply(classifier.coef_[0]).tocoo()
    pairs = sorted(zip(contribution.data, contribution.col), reverse=True)
    return [names[col] for value, col in pairs[:top_n] if value > 0]


model, metrics = load_model()

st.title("🕵️ Fake Job Offer Detector")
st.write("Got a job offer on WhatsApp, e-mail or a website? Paste its text below and check whether it looks **real or fake**.")

if model is None:
    st.error("model/model.pkl not found. Please run 'python train_model.py' first to create the model.")
    st.stop()

with st.sidebar:
    st.header("How it works")
    st.write("1. The model was trained on **17,880** job postings, of which **866** were fake.\n"
             "2. It learned which words and phrases are common in fake postings.\n"
             "3. For your text it gives a **fake chance**. Extra rules also look for well-known scam signs.")
    if metrics:
        st.header("Model performance")
        st.caption(f"Tested on {metrics['test_size']:,} postings that the model had never seen.")
        st.metric("Fake postings caught", f"{metrics['recall']:.0%}")
        st.metric("Correct when it says 'fake'", f"{metrics['precision']:.0%}")
        st.caption(f"Overall accuracy is {metrics['accuracy']:.1%}, but a model that always says 'real' would also score "
                   f"{metrics['baseline_accuracy']:.1%}, so the two numbers above matter more.")
    st.header("Limitations")
    st.caption("The model learned from English postings of 2012-2014, so it can miss new scam styles. "
               "It is a learning project and does not replace your own checking.")

if "job_text" not in st.session_state:
    st.session_state["job_text"] = ""
col1, col2 = st.columns(2)
if col1.button("Try a fake-looking example"):
    st.session_state["job_text"] = EXAMPLE_FAKE
if col2.button("Try a genuine-looking example"):
    st.session_state["job_text"] = EXAMPLE_REAL

text = st.text_area("Job posting text", key="job_text", height=220,
                    placeholder="Paste the full job offer here (title, description, requirements, how to apply)...")

if st.button("Check this job", type="primary"):
    if len(text.split()) < 8:
        st.warning("Please paste a longer text (at least a few lines) so that the model has something to check.")
    else:
        fake_chance = float(model.predict_proba([text])[0][1])
        flags = find_red_flags(text)
        st.subheader("Result")
        if fake_chance >= 0.5:
            st.error(f"⚠️ LIKELY FAKE - the model gives a {fake_chance:.0%} fake chance.")
        elif len(flags) >= 2:
            st.warning(f"🤔 SUSPICIOUS - the model's fake chance is low ({fake_chance:.0%}), "
                       f"but {len(flags)} red flags were found in the text.")
        else:
            st.success(f"✅ Looks genuine - the model gives only a {fake_chance:.0%} fake chance. Still verify the company yourself.")
        st.write("Fake chance according to the model:")
        st.progress(min(max(fake_chance, 0.0), 1.0))

        if flags:
            st.subheader("Red flags found")
            for title, why in flags:
                st.markdown(f"- **{title}:** {why}")
        words = suspicious_words(model, text)
        if words:
            st.subheader("Words that made the model suspicious")
            st.write(", ".join(words))
            st.caption("These words come from what the model learned in the data; a word alone does not prove a job is fake.")
        st.caption("This is an estimate from a Machine Learning model, not a final judgement. "
                   "Never pay money to get a job and always verify the company on its official website.")

import streamlit as st

from src.preprocess import clean_text
from src.tokenizer import tokenize
from src.match_extractor import find_common_words
from src.phrase_matcher import extract_matching_phrases
from src.similarity import plagiarism_percentage

# ===================================
# PAGE CONFIG
# ===================================

st.set_page_config(
    page_title="Plagiarism Detector",
    page_icon="🔍",
    layout="wide"
)

# ===================================
# TITLE
# ===================================

st.title("🔍 Plagiarism Detector Using String Matching Algorithms")

st.markdown("""
This project demonstrates:

- Naive String Matching
- KMP Algorithm
- Rabin-Karp Algorithm
- Text Preprocessing
- Similarity Detection
- Report Generation
""")

# ===================================
# INPUT SECTION
# ===================================

col1, col2 = st.columns(2)

with col1:
    original_text = st.text_area(
        "Original Document",
        height=250
    )

with col2:
    submitted_text = st.text_area(
        "Submitted Document",
        height=250
    )

# ===================================
# DETECT BUTTON
# ===================================

if st.button("Detect Plagiarism"):

    if original_text and submitted_text:

        # Clean
        original_clean = clean_text(original_text)
        submitted_clean = clean_text(submitted_text)

        # Tokenize
        original_tokens = tokenize(original_clean)
        submitted_tokens = tokenize(submitted_clean)

        # Common words
        common_words = find_common_words(
            original_tokens,
            submitted_tokens
        )

        # Matching phrases
        phrases = extract_matching_phrases(
            original_tokens,
            submitted_tokens,
            min_length=3
        )

        # Score
        score = plagiarism_percentage(
            len(common_words),
            len(submitted_tokens)
        )

        # ===================================
        # RESULTS
        # ===================================

        st.success("Analysis Complete")

        st.subheader("Similarity Score")

        st.metric(
            label="Plagiarism %",
            value=f"{score}%"
        )

        st.progress(min(score / 100, 1.0))

        st.subheader("Statistics")

        st.write(
            f"Original Words: {len(original_tokens)}"
        )

        st.write(
            f"Submitted Words: {len(submitted_tokens)}"
        )

        st.write(
            f"Common Words: {len(common_words)}"
        )

        st.subheader("Common Words")

        st.write(common_words)

        st.subheader("Matching Phrases")

        for phrase in phrases:
            st.write("•", phrase)

    else:

        st.warning(
            "Please enter both documents."
        )
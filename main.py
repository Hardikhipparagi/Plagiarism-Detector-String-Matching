from src.file_reader import read_document
from src.preprocess import clean_text
from src.tokenizer import tokenize
from src.match_extractor import find_common_words
from src.phrase_matcher import extract_matching_phrases
from src.similarity import plagiarism_percentage

# ==================================
# Read Documents
# ==================================

original = read_document("documents/original.txt")
submitted = read_document("documents/submitted.txt")

# ==================================
# Clean Text
# ==================================

original_clean = clean_text(original)
submitted_clean = clean_text(submitted)

# ==================================
# Tokenize
# ==================================

original_tokens = tokenize(original_clean)
submitted_tokens = tokenize(submitted_clean)

# ==================================
# Common Words
# ==================================

common_words = find_common_words(
    original_tokens,
    submitted_tokens
)

# ==================================
# Matching Phrases
# ==================================

matching_phrases = extract_matching_phrases(
    original_tokens,
    submitted_tokens,
    min_length=3
)

# ==================================
# Similarity Score
# ==================================

percentage = plagiarism_percentage(
    len(common_words),
    len(submitted_tokens)
)

# ==================================
# Report
# ==================================

print("\n" + "=" * 50)
print("PLAGIARISM DETECTION REPORT")
print("=" * 50)

print(f"\nOriginal Words   : {len(original_tokens)}")
print(f"Submitted Words  : {len(submitted_tokens)}")
print(f"Common Words     : {len(common_words)}")
print(f"Similarity Score : {percentage}%")

print("\nCOMMON WORDS:")
print("-" * 30)

for word in common_words:
    print(word)

print("\nMATCHING PHRASES:")
print("-" * 30)

for phrase in matching_phrases:
    print(phrase)

print("\nAnalysis Complete.")

from src.report_generator import save_report

report = f"""
PLAGIARISM DETECTION REPORT
=================================

Original Words : {len(original_tokens)}
Submitted Words : {len(submitted_tokens)}
Common Words : {len(common_words)}
Similarity Score : {percentage}%

MATCHING PHRASES
=================================

{chr(10).join(matching_phrases)}
"""

save_report(
    report,
    "outputs/plagiarism_report.txt"
)

print("\nReport saved to outputs/plagiarism_report.txt")
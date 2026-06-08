# Plagiarism Detector Using String Matching Algorithms

## Overview

A plagiarism detection system built using classic Data Structures and Algorithms concepts such as String Matching, Hashing, Sliding Window, KMP Algorithm, and Rabin-Karp Algorithm.

The system compares two text documents, identifies copied content, calculates a similarity score, and generates a plagiarism report.

---

## Problem Statement

Educational institutions, publishers, and content platforms require efficient mechanisms to detect duplicated or copied content.

This project provides a lightweight plagiarism detection solution using string matching algorithms and text preprocessing techniques.

---

## Features

* Text File Reading
* Text Cleaning and Preprocessing
* Tokenization
* Common Word Detection
* Phrase Matching
* Naive String Matching
* KMP Algorithm
* Rabin-Karp Algorithm
* Similarity Score Calculation
* Report Generation
* Interactive Streamlit Dashboard

---

## DSA Concepts Used

* Strings
* Pattern Matching
* Hashing
* Sliding Window
* Arrays
* Sets
* File Handling

### Algorithms

1. Naive String Matching
2. KMP (Knuth-Morris-Pratt)
3. Rabin-Karp

---

## Project Structure

Plagiarism-Detector-String-Matching/

├── documents/

├── src/

├── outputs/

├── reports/

├── images/

├── docs/

├── README.md

├── requirements.txt

├── app.py

└── main.py

---

## Installation

```bash
pip install -r requirements.txt
```

Run CLI Version:

```bash
python main.py
```

Run Dashboard:

```bash
streamlit run app.py
```

---

## Sample Output

Similarity Score: 75%

Common Words Found: 18

Matching Phrases Found: 10

---

## Screenshots

Add screenshots inside the images folder:

* dashboard_home.png
* dashboard_results.png
* kmp_output.png
* rabin_karp_output.png
* naive_output.png

---

## Learning Outcomes

* Understanding String Matching Algorithms
* Implementing KMP and Rabin-Karp
* Working with Text Processing
* Building DSA Projects
* Creating Streamlit Applications
* GitHub Project Documentation

---

## Future Improvements

* PDF Support
* DOCX Support
* Multiple Document Comparison
* Semantic Similarity Detection
* AI-Based Plagiarism Detection
* Highlight Matched Text Sections

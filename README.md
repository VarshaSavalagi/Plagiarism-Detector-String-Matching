# Plagiarism Detector Using String Matching Algorithms

## Project Overview

The **Plagiarism Detector Using String Matching Algorithms** is a Data Structures and Algorithms (DSA) project that detects similarities between text documents and identifies potentially copied content.

The system compares an original document with a submitted document, preprocesses the text, applies multiple string matching algorithms, calculates a similarity score, and generates a plagiarism report.

This project demonstrates practical applications of DSA concepts such as string processing, hashing, pattern matching, and similarity analysis.

---

## Problem Statement

Manual plagiarism detection is time-consuming and unreliable when dealing with large numbers of documents.

This project automates the process by:

* Detecting exact text matches
* Identifying duplicated phrases
* Calculating similarity percentages
* Generating detailed reports
* Providing explainable evidence of copied content

The solution can be applied in:

* Universities and colleges
* EdTech platforms
* Publishers
* Content review systems
* Freelancing platforms

---

## Objectives

* Read and process text documents
* Clean and normalize text
* Implement string matching algorithms
* Compare document similarity
* Calculate plagiarism percentage
* Generate plagiarism reports
* Demonstrate DSA concepts in a real-world application

---

## DSA Concepts Used

### Strings

Used for document storage and text comparison.

### Arrays / Lists

Used for token storage and pattern processing.

### Hashing

Used in Rabin-Karp algorithm for efficient matching.

### Sliding Window

Used for rolling hash calculations.

### Pattern Matching

Core concept behind plagiarism detection.

### Hash Maps / Dictionaries

Used for storing word frequencies and matches.

### Sets

Used for similarity calculation and common word detection.

### File Handling

Used to read documents and generate reports.

---

## Algorithms Used

### 1. Naive String Matching

The simplest string matching approach.

**Working:**

* Compare pattern with every possible position in the text.
* If all characters match, record the position.

**Time Complexity:**

O(n × m)

Where:

* n = text length
* m = pattern length

---

### 2. Knuth-Morris-Pratt (KMP) Algorithm

An optimized pattern matching algorithm.

**Working:**

* Builds an LPS (Longest Prefix Suffix) array.
* Avoids unnecessary comparisons.
* Efficiently skips already matched characters.

**Time Complexity:**

O(n + m)

Advantages:

* Faster than naive matching.
* Efficient for large documents.

---

### 3. Rabin-Karp Algorithm

A hashing-based pattern matching algorithm.

**Working:**

* Computes hash values for patterns and text windows.
* Uses rolling hash to update values efficiently.
* Verifies matches to avoid hash collisions.

**Time Complexity:**

Average Case: O(n + m)

Advantages:

* Efficient for multiple pattern matching.
* Uses hashing for speed.

---

## System Workflow

Input Documents

↓

Text Preprocessing

↓

Tokenization

↓

Naive Matching

↓

KMP Matching

↓

Rabin-Karp Matching

↓

Similarity Calculation

↓

Plagiarism Percentage

↓

Report Generation

---

## Features

* Document comparison
* Text preprocessing
* Lowercase conversion
* Punctuation removal
* Tokenization
* Naive string matching
* KMP algorithm implementation
* Rabin-Karp algorithm implementation
* Similarity score calculation
* Matched phrase detection
* Plagiarism percentage calculation
* Report generation
* Command-line interface
* GitHub-ready project structure

---

## Project Structure

```text
Plagiarism-Detector-String-Matching/
│
├── documents/
│   ├── original.txt
│   └── submitted.txt
│
├── src/
│   ├── preprocess.py
│   ├── naive.py
│   ├── kmp.py
│   ├── rabin_karp.py
│   ├── similarity.py
│   └── report.py
│
├── outputs/
│   └── output.txt
│
├── reports/
│   └── plagiarism_report.txt
│
├── images/
│   └── screenshots/
│
├── docs/
│   └── architecture.md
│
├── requirements.txt
├── README.md
├── .gitignore
└── main.py
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/VarshaSavalagi/Plagiarism-Detector-String-Matching.git

cd Plagiarism-Detector-String-Matching
```

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## How to Run

### Step 1

Add content to:

```text
documents/original.txt
```

and

```text
documents/submitted.txt
```

### Step 2

Run:

```bash
python main.py
```

### Step 3

View generated report:

```text
reports/plagiarism_report.txt
```

---

## Sample Input

### original.txt

```text
Machine learning is a branch of artificial intelligence.

It allows computers to learn from data.

Data science combines statistics and computing.
```

### submitted.txt

```text
Machine learning is a branch of artificial intelligence.

It allows computers to learn from data.

Data science combines mathematics and computing.
```

---

## Sample Output

```text
PLAGIARISM REPORT
========================================

Similarity Score: 84.62%

Matched Phrases:

- machine
- learning
- artificial
- intelligence
- computers
- data
- science
- computing
```
---

## Applications

* Academic integrity systems
* Assignment checking
* Research paper verification
* Content originality verification
* Publishing industry
* EdTech platforms
* Freelancing platforms

---

## Future Enhancements

* PDF support
* DOCX support
* Multi-document comparison
* Web dashboard
* FastAPI backend
* MinHash implementation
* Locality Sensitive Hashing (LSH)
* Winnowing fingerprinting
* Semantic similarity detection
* AI-assisted plagiarism detection

---

## Learning Outcomes

After completing this project, I learned:

* String matching algorithms
* KMP algorithm implementation
* Rabin-Karp implementation
* Rolling hash techniques
* Similarity calculations
* Text preprocessing
* File handling in Python
* DSA applications in real-world systems
* Project structuring for GitHub
* Report generation
* Software engineering best practices

---


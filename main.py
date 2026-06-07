from src.preprocess import clean_text
from src.similarity import calculate_similarity
from src.report import generate_report

# Read files
with open("documents/original.txt", "r", encoding="utf-8") as f:
    original = f.read()

with open("documents/submitted.txt", "r", encoding="utf-8") as f:
    submitted = f.read()

# Clean text
original_clean = clean_text(original)
submitted_clean = clean_text(submitted)

# Similarity
similarity = calculate_similarity(
    original_clean,
    submitted_clean
)

# Common words
matches = list(
    set(original_clean.split())
    .intersection(
        set(submitted_clean.split())
    )
)

# Report
report = generate_report(
    similarity,
    matches
)

print(report)

# Save report
with open(
    "reports/plagiarism_report.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write(report)

print("\nReport saved successfully!")
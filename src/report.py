def generate_report(similarity, matches):

    report = []

    report.append("PLAGIARISM REPORT")
    report.append("=" * 40)

    report.append(f"Similarity Score: {similarity}%")

    report.append("")
    report.append("Matched Phrases:")

    for match in matches:
        report.append(f"- {match}")

    return "\n".join(report)
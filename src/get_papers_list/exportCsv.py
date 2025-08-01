import csv
from typing import List, Dict

def save_to_csv(papers: List[Dict], filename: str):
    headers = [
        "PubmedID",
        "Title",
        "Publication Date",
        "Non-academic Author(s)",
        "Company Affiliation(s)",
        "Corresponding Author Email"
    ]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        for paper in papers:
            writer.writerow({
                "PubmedID": paper["PubmedID"],
                "Title": paper["Title"],
                "Publication Date": paper["Publication Date"],
                "Non-academic Author(s)": "; ".join(paper["Non-academic Author(s)"]),
                "Company Affiliation(s)": "; ".join(paper["Company Affiliation(s)"]),
                "Corresponding Author Email": paper["Corresponding Author Email"]
            })

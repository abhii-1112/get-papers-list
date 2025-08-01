import requests
import xml.etree.ElementTree as ET
from typing import List, Dict

def fetch_ids(query: str) -> List[str]:
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        "db": "pubmed",
        "term": query,
        "retmode": "json",
        "retmax": 100
    }
    res = requests.get(url, params=params).json()
    return res.get("esearchresult", {}).get("idlist", [])

def fetch_full_paper_details(pmids: List[str], debug: bool = False) -> List[Dict]:
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml"
    }
    res = requests.get(url, params=params)
    root = ET.fromstring(res.text)
    papers = []

    for article in root.findall(".//PubmedArticle"):
        paper = {"PubmedID": article.findtext(".//PMID", default="Unknown"),
                 "Title": article.findtext(".//ArticleTitle", default="Unknown"), "Publication Date": None,
                 "Non-academic Author(s)": [], "Company Affiliation(s)": [], "Corresponding Author Email": "N/A"}

        pub_date_elem = article.find(".//PubDate")
        if pub_date_elem is not None:
            year = pub_date_elem.findtext("Year", default="")
            month = pub_date_elem.findtext("Month", default="")
            day = pub_date_elem.findtext("Day", default="")
            paper["Publication Date"] = f"{year} {month} {day}".strip()
        else:
            paper["Publication Date"] = "n.d."

        authors = article.findall(".//Author")
        for author in authors:
            firstname = author.findtext("ForeName", "")
            lastname = author.findtext("LastName", "")
            full_name = f"{firstname} {lastname}".strip()

            aff_info = author.find(".//AffiliationInfo")
            aff = aff_info.findtext("Affiliation", default="") if aff_info is not None else ""

            if aff and not any(x in aff.lower() for x in ["university", "college", "hospital", "institute", "school", "center"]):
                paper["Non-academic Author(s)"].append(full_name)
                paper["Company Affiliation(s)"].append(aff)

                if "@" in aff and paper["Corresponding Author Email"] == "N/A":
                    email_candidates = [w for w in aff.split() if "@" in w]
                    if email_candidates:
                        paper["Corresponding Author Email"] = email_candidates[0]

        if paper["Non-academic Author(s)"]:
            papers.append(paper)
            if debug:
                print(paper)

    return papers

def search_and_filter_papers(query: str, debug: bool = False) -> List[Dict]:
    ids = fetch_ids(query)
    return fetch_full_paper_details(ids, debug=debug)

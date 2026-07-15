import os
import certifi
import requests
import time
import nltk

from docx import Document
from ddgs import DDGS
from bs4 import BeautifulSoup

os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()
os.environ['SSL_CERT_FILE'] = certifi.where()


def extract_paragraphs(file_path):
    """
    Read entire document and return list of paragraphs
    """
    if not file_path.lower().endswith(".docx"):
        raise ValueError("Only .docx files are supported")

    doc = Document(file_path)
    paragraphs = []

    for para in doc.paragraphs:
        text = para.text.strip()
        # Only take paragraphs with at least 10 words
        if text and len(text.split()) >= 10:
            paragraphs.append(text)

    return paragraphs


def fetch_page_text(url):
    """
    Download webpage and extract all text
    """
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(
            url, headers=headers,
            timeout=6,
            verify=certifi.where()
        )
        soup = BeautifulSoup(response.text, "html.parser")
        return soup.get_text(separator=" ", strip=True).lower()
    except:
        return ""


def check_paragraph(paragraph):
    """
    Search one paragraph on internet and check if it exists
    """
    try:
        words = paragraph.lower().split()

        ddgs = DDGS()
        # Search first 120 characters of paragraph
        results = list(ddgs.text(paragraph[:120], max_results=5))
        print(f"  Results found: {len(results)}")

        for result in results:
            url = result.get('href', '')

            # Step 1 — Check in search snippet first
            snippet = (
                result.get('title', '') + ' ' +
                result.get('body', '')
            ).lower()

            match_count = 0
            for i in range(len(words) - 5):
                phrase = ' '.join(words[i:i+6])
                if phrase in snippet:
                    match_count += 1

            if match_count >= 2:
                print(f"  ✔ Found in snippet: {url}")
                return True, url

            # Step 2 — Fetch full webpage and check
            page_text = fetch_page_text(url)

            if page_text:
                match_count = 0
                for i in range(len(words) - 5):
                    phrase = ' '.join(words[i:i+6])
                    if phrase in page_text:
                        match_count += 1

                if match_count >= 2:
                    print(f"  ✔ Found in full page: {url}")
                    return True, url

        return False, None

    except Exception as e:
        print(f"  Error: {e}")
        return False, None


def check_plagiarism(text):
    """
    Main function — check entire document paragraph by paragraph
    """
    if not text.strip():
        return 0, "Not Plagiarized", []

    # Get all paragraphs from document
    paragraphs = [
        p for p in text.split('\n')
        if len(p.strip().split()) >= 10
    ]

    # If no paragraph splits found, split by sentences into groups
    if not paragraphs:
        words = text.split()
        paragraphs = []
        for i in range(0, len(words), 60):
            chunk = ' '.join(words[i:i+60])
            if len(chunk.split()) >= 10:
                paragraphs.append(chunk)

    if not paragraphs:
        return 0, "Not Plagiarized", []

    total = len(paragraphs)
    matched = 0
    sources = []

    print(f"\nTotal paragraphs to check: {total}")
    print("=" * 60)

    for i, paragraph in enumerate(paragraphs):
        print(f"\nParagraph {i+1}/{total}:")
        print(f"  {paragraph[:80]}...")

        found, url = check_paragraph(paragraph)
        time.sleep(1)

        if found:
            matched += 1
            if url and url not in sources:
                sources.append(url)
            print(f"  ✔ PLAGIARIZED")
        else:
            print(f"  ✘ Original")

    percentage = round((matched / total) * 100, 2)
    status = "Plagiarized" if percentage >= 20 else "Not Plagiarized"
    print(f"\nFinal Score: {percentage}% — {status}")
    print(f"Sources: {sources}")

    return percentage, status, sources


def extract_text(file_path):
    """
    Extract full text from docx — used by views.py
    """
    if not file_path.lower().endswith(".docx"):
        raise ValueError("Only .docx files are supported")

    doc = Document(file_path)
    paragraphs = []

    for para in doc.paragraphs:
        if para.text.strip():
            paragraphs.append(para.text.strip())

    return "\n".join(paragraphs)  # ← join with newline so paragraphs are separated

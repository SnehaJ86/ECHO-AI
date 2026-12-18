import requests

from bs4 import BeautifulSoup
from pypdf import PdfReader
from io import BytesIO


def extract_text_from_pdf(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_text_from_url(url):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    for tag in soup([
        "script",
        "style",
        "nav",
        "footer",
        "header"
    ]):

        tag.decompose()

    text = soup.get_text(
        separator=" ",
        strip=True
    )

    return text


def extract_text_from_input(
    input_type,
    content
):

    if input_type == "text":

        return content

    elif input_type == "pdf":

        return extract_text_from_pdf(content)

    elif input_type == "url":

        return extract_text_from_url(content)

    else:

        raise ValueError(
            "Unsupported input type"
        )
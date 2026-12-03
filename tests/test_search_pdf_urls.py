from flask import url_for

from app.routes import search


def test_search_pdf_result_url_escapes_filename(app, monkeypatch):
    page = {
        "title": "Signal Notes",
        "filename": "signal #1 notes.pdf",
        "page": 3,
        "text": "unique search phrase",
        "has_text": True,
    }
    monkeypatch.setattr(search, "_pdf_page_index", lambda _directory: [page])

    with app.test_request_context():
        results = search.search_content("unique")
        expected_url = url_for(
            "static", filename="source-pdfs/signal #1 notes.pdf"
        ) + "#page=3"

    pdf_result = next(result for result in results["results"] if result["kind"] == "source PDF")
    assert pdf_result["url"] == expected_url
    assert "%23" in pdf_result["url"]

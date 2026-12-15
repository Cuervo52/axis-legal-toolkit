import unittest
from axis_legal_toolkit.citations import extract_citations

class CitationTests(unittest.TestCase):
    def test_offsets(self):
        text = "Conforme al artículo 12-A y al artículo 3 bis."
        citations = extract_citations(text)
        self.assertEqual([c.number for c in citations], ["12-A", "3 bis"])
        for citation in citations:
            self.assertEqual(text[citation.start:citation.end], citation.text)

    def test_no_reference(self):
        self.assertEqual(extract_citations("Expediente 123/2025"), ())

import unittest
from axis_legal_toolkit import parse_legislation, parse_judgment

class ParsingTests(unittest.TestCase):
    def test_articles(self):
        result = parse_legislation("LEY DE EJEMPLO\r\nArtículo 1o. Texto con artículo 9.\r\nARTÍCULO 2 Bis. Otro texto.")
        self.assertEqual(result.preamble, "LEY DE EJEMPLO")
        self.assertEqual([a.number for a in result.articles], ["1", "2 bis"])
        self.assertEqual(result.articles[0].text, "Texto con artículo 9.")

    def test_suffix_and_long_body(self):
        result = parse_legislation("Art. 12-A. " + "x" * 6000)
        self.assertEqual(result.articles[0].number, "12-A")
        self.assertEqual(len(result.articles[0].text), 6000)

    def test_no_headings(self):
        self.assertEqual(parse_legislation("Texto").articles, ())

    def test_case(self):
        self.assertEqual(parse_judgment("EXPEDIENTE: 123/2025"), {"expediente": "123/2025"})

    def test_unknown_metadata(self):
        self.assertEqual(parse_judgment("Sin datos"), {})

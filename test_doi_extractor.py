import unittest
from doi_extractor import extract

TEXT = """
Smith (2020). Deep nets. doi:10.1000/xyz123.
Lee (2021), https://doi.org/10.1016/j.jmb.2021.01.001, and again 10.1000/XYZ123.
(parenthetical 10.5281/zenodo.1234567)
Not a DOI: version 10.20/abc or 10.123/short.
"""
class TestDoi(unittest.TestCase):
    def test_extracts_and_dedupes(self):
        self.assertEqual(extract(TEXT), [
            "10.1000/xyz123",
            "10.1016/j.jmb.2021.01.001",
            "10.5281/zenodo.1234567",
        ])
    def test_trailing_punctuation_stripped(self):
        self.assertEqual(extract("See 10.1000/abc; also (10.1000/def)."),
                         ["10.1000/abc", "10.1000/def"])
    def test_none_found(self):
        self.assertEqual(extract("no identifiers here"), [])

if __name__ == "__main__":
    unittest.main()

"""Unit tests for regex_extraction.py"""

import unittest
from regex_extraction import extract_client_name, extract_zip_code, extract_all


class TestExtractClientName(unittest.TestCase):

    def test_simple_two_word_name(self):
        content = "Acme Corp PVT limited, 400001"
        self.assertEqual(extract_client_name(content), "Acme Corp")

    def test_single_word_name(self):
        content = "GlobalTech PVT limited 110001"
        self.assertEqual(extract_client_name(content), "GlobalTech")

    def test_name_exactly_10_chars(self):
        # 10-char name right before PVT limited
        content = "SunriseCo  PVT limited 560001"
        self.assertEqual(extract_client_name(content), "SunriseCo")

    def test_case_insensitive_pvt(self):
        content = "Blue Star pvt Limited, 700001"
        self.assertEqual(extract_client_name(content), "Blue Star")

    def test_no_pvt_limited(self):
        content = "Some random text without company name"
        self.assertIsNone(extract_client_name(content))

    def test_multiline_content(self):
        content = (
            "Invoice #1234\n"
            "Client: Nova Tech PVT limited\n"
            "Address: Mumbai 400001\n"
        )
        self.assertEqual(extract_client_name(content), "Nova Tech")


class TestExtractZipCode(unittest.TestCase):

    def test_6_digit_indian_zip(self):
        content = "Mumbai office, pin 400001"
        self.assertEqual(extract_zip_code(content), "400001")

    def test_5_digit_us_zip(self):
        content = "New York, NY 10001"
        self.assertEqual(extract_zip_code(content), "10001")

    def test_5_digit_us_zip_plus4(self):
        content = "Los Angeles, CA 90210-1234"
        self.assertEqual(extract_zip_code(content), "90210-1234")

    def test_no_zip(self):
        content = "No zip code here"
        self.assertIsNone(extract_zip_code(content))

    def test_zip_in_full_content(self):
        content = "Acme Corp PVT limited, Address: Pune 411001"
        self.assertEqual(extract_zip_code(content), "411001")


class TestExtractAll(unittest.TestCase):

    def test_full_extraction(self):
        content = "Acme Corp PVT limited, Pune 411001"
        result = extract_all(content)
        self.assertEqual(result["client_name"], "Acme Corp")
        self.assertEqual(result["zip_code"], "411001")

    def test_returns_dict_with_both_keys(self):
        result = extract_all("Some text")
        self.assertIn("client_name", result)
        self.assertIn("zip_code", result)

    def test_missing_both(self):
        result = extract_all("Hello World")
        self.assertIsNone(result["client_name"])
        self.assertIsNone(result["zip_code"])


if __name__ == "__main__":
    unittest.main()

from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PortfolioParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.title_text = []
        self.in_title = False
        self.heading_count = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.heading_count += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title_text.append(data.strip())


class PortfolioSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.css = (ROOT / "styles.css").read_text(encoding="utf-8")
        cls.parser = PortfolioParser()
        cls.parser.feed(cls.html)

    def test_page_has_title_and_main_heading(self):
        self.assertTrue("".join(self.parser.title_text).strip())
        self.assertEqual(self.parser.heading_count, 1)

    def test_stylesheet_exists_and_is_linked(self):
        self.assertRegex(self.html, r'href="styles\.css(?:\?[^\"]*)?"')
        self.assertTrue((ROOT / "styles.css").is_file())

    def test_navigation_targets_exist(self):
        for href in self.parser.links:
            if href.startswith("#"):
                self.assertIn(href[1:], self.parser.ids)

    def test_key_sections_exist(self):
        for section in ("home", "work", "stack", "process", "contact"):
            self.assertIn(section, self.parser.ids)

    def test_styles_include_mobile_layout(self):
        self.assertIn("@media(max-width:700px)", self.css)


if __name__ == "__main__":
    unittest.main()

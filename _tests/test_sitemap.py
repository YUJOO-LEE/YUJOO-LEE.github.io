import unittest
from pathlib import Path
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


class SitemapTest(unittest.TestCase):
    def test_advertised_sitemap_contains_homepage(self):
        origin = "https://" + (ROOT / "CNAME").read_text().strip()
        robots = (ROOT / "robots.txt").read_text().splitlines()
        self.assertIn(f"Sitemap: {origin}/sitemap.xml", robots)
        self.assertIn(f"Sitemap: {origin}/yurich/sitemap.xml", robots)

        sitemap = ROOT / "sitemap.xml"
        self.assertTrue(sitemap.is_file(), "Missing /sitemap.xml advertised in robots.txt")
        root = ElementTree.parse(sitemap).getroot()
        self.assertEqual(root.tag, f"{NS}urlset")
        locations = root.findall(f"{NS}url/{NS}loc")
        self.assertIn(f"{origin}/", [loc.text for loc in locations])


if __name__ == "__main__":
    unittest.main()

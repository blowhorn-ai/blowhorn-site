import json
import unittest

import check_home_seo as seo

URLS = ["https://x.com/blowhorn_ai", "https://github.com/blowhorn-ai"]


def page(title="Blowhorn: social media console, not a bot", org=None, site=None):
    org = org if org is not None else {
        "@type": "Organization", "@id": seo.ORG_ID, "name": "Blowhorn", "url": seo.SITE_URL,
        "logo": "https://blowhorn.ai/l.png", "sameAs": URLS}
    site = site if site is not None else {
        "@type": "WebSite", "name": "Blowhorn", "url": seo.SITE_URL, "publisher": {"@id": seo.ORG_ID}}
    graph = json.dumps({"@context": "https://schema.org", "@graph": [org, site]})
    return f'<title>{title}</title><script type="application/ld+json">{graph}</script>'


class HomeSeo(unittest.TestCase):
    def test_good_page(self):
        self.assertEqual(seo.problems(page(), URLS), [])

    def test_missing_category(self):
        self.assertTrue(any("category" in p for p in seo.problems(page(title="Blowhorn: not a bot"), URLS)))

    def test_title_must_lead_with_brand(self):
        self.assertTrue(any("lead" in p for p in seo.problems(page(title="Social media console"), URLS)))

    def test_same_as_drift(self):
        bad = {"@type": "Organization", "@id": seo.ORG_ID, "name": "Blowhorn", "url": seo.SITE_URL,
               "logo": "x", "sameAs": URLS[:1]}
        self.assertTrue(any("sameAs" in p for p in seo.problems(page(org=bad), URLS)))

    def test_missing_graph(self):
        self.assertTrue(any("Organization" in p for p in seo.problems("<title>Blowhorn: social media console</title>", URLS)))

    def test_bad_publisher(self):
        bad = {"@type": "WebSite", "name": "Blowhorn", "url": seo.SITE_URL}
        self.assertTrue(any("publisher" in p for p in seo.problems(page(site=bad), URLS)))


if __name__ == "__main__":
    unittest.main()

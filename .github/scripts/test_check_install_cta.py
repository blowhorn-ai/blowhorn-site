import tempfile
import unittest
from pathlib import Path

import check_install_cta as check

PRIMARY = '<a class="button button-primary" href="/download/">Download</a>'
ENLIST = '<button type="button" class="button button-primary" data-enlist hidden>Enlist a computer</button>'
SECONDARY = '<a class="button button-secondary" href="/download/">Download</a>'


def page(main="", outside=""):
    return f"<html><body>{outside}<main id=\"main\">{main}</main></body></html>"


class PrimaryPerViewTest(unittest.TestCase):
    def problems(self, html):
        return check.problems_in("for/marketing/index.html", html)

    def test_one_primary_in_main_passes(self):
        self.assertEqual(self.problems(page(PRIMARY + SECONDARY)), [])

    def test_two_primaries_in_main_fail(self):
        problems = self.problems(page(PRIMARY + '<a class="button button-primary" href="/x/">See it</a>'))
        self.assertEqual(len(problems), 1)
        self.assertIn("2 primary buttons in main", problems[0])
        self.assertIn("'See it'", problems[0])

    def test_header_and_footer_primaries_are_not_counted(self):
        html = page(PRIMARY, outside='<header><a class="button button-primary" href="/download/">Download</a></header>')
        self.assertEqual(self.problems(html), [])

    def test_form_submit_buttons_are_not_counted(self):
        form = '<form><button class="button button-primary" type="submit">Subscribe</button></form>'
        self.assertEqual(self.problems(page(PRIMARY + form)), [])

    def test_a_form_primary_does_not_count_toward_the_limit(self):
        form = '<form><button class="button button-primary" type="submit">Subscribe</button></form>'
        self.assertEqual(self.problems(page(form + PRIMARY + PRIMARY)), [
            "for/marketing/index.html: 2 primary buttons in main ('Download', 'Download'); a view has one"
        ])

    def test_os_alternatives_in_one_switch_count_once(self):
        step = ('<li data-os-switch><div data-os="mac">' + PRIMARY + '</div>'
                '<div data-os="windows" hidden><p>' + PRIMARY + '</p></div></li>')
        self.assertEqual(self.problems(page(step + SECONDARY)), [])

    def test_a_primary_after_the_switch_still_counts(self):
        step = '<li data-os-switch><div data-os="mac">' + PRIMARY + '</div></li>'
        problems = self.problems(page('<ol>' + step + '</ol>' + PRIMARY))
        self.assertIn("2 primary buttons in main", problems[0])

    def test_two_switches_count_once_each(self):
        step = '<div data-os-switch><div data-os="mac">' + PRIMARY + '</div><div data-os="windows">' + PRIMARY + '</div></div>'
        self.assertIn("2 primary buttons in main", self.problems(page(step + step))[0])

    def test_no_primary_passes(self):
        self.assertEqual(self.problems(page(SECONDARY)), [])


class ButtonKindTest(unittest.TestCase):
    def problems(self, html):
        return check.problems_in("pricing/index.html", html)

    def test_each_kind_alone_passes(self):
        for kind in ("button-primary", "button-secondary", "button-ghost"):
            with self.subTest(kind=kind):
                self.assertEqual(self.problems(page(f'<a class="button {kind}" href="/x/">Read the tips</a>')), [])

    def test_kindless_or_double_kind_button_fails(self):
        cases = {
            '<a class="button" href="/compare/">See how we compare</a>': "with no kind",
            '<a class="button button-secondary button-ghost" href="/x/">Read</a>': "with button-secondary and button-ghost",
            '<button class="button" type="button">Open</button>': "with no kind",
        }
        for html, expected in cases.items():
            with self.subTest(html=html):
                problems = self.problems(page(html))
                self.assertEqual(len(problems), 1)
                self.assertIn(expected, problems[0])

    def test_a_component_button_with_its_own_style_passes(self):
        html = page('<a class="button tells-thanks-button" href="https://tells.blowhorn.ai/">Run the free check</a>')
        self.assertEqual(self.problems(html), [])

    def test_kind_check_applies_outside_main_too(self):
        html = page(outside='<header><a class="button" href="/download/">Download</a></header>')
        self.assertIn("with no kind", self.problems(html)[0])


class OldLabelTest(unittest.TestCase):
    def problems(self, html):
        return check.problems_in("pricing/index.html", html)

    def test_old_label_on_a_secondary_link_fails(self):
        problems = self.problems(page('<a class="button button-secondary" href="/download/">Download free</a>'))
        self.assertEqual(len(problems), 1)
        self.assertIn("'Download free'", problems[0])

    def test_old_label_in_the_header_fails(self):
        html = page(outside='<header><a href="/download/">Get Blowhorn</a></header>')
        self.assertIn("'Get Blowhorn'", self.problems(html)[0])

    def test_enlist_is_no_longer_an_old_label(self):
        # The in-page Enlist button is current markup; the Enlist rule has its own tests.
        self.assertEqual(self.problems(page(ENLIST)), [])

    def test_install_the_cli_is_fine_as_a_secondary(self):
        self.assertEqual(self.problems(page('<a class="button button-secondary" href="/docs/">Install the CLI</a>')), [])

    def test_install_the_cli_as_a_primary_fails(self):
        problems = self.problems(page('<a class="button button-primary" href="/docs/">Install the CLI</a>'))
        self.assertEqual(len(problems), 1)
        self.assertIn("'Install the CLI'", problems[0])

    def test_label_text_is_whitespace_normalised(self):
        html = page('<a href="/download/">\n    Download   free\n</a>')
        self.assertEqual(len(self.problems(html)), 1)

    def test_the_download_label_passes(self):
        self.assertEqual(self.problems(page(PRIMARY + SECONDARY)), [])


class EnlistControlTest(unittest.TestCase):
    """Issue #720: "Enlist a computer" is an in-page button and never navigates."""

    def problems(self, html, rel="index.html"):
        return check.enlist_problems_in(rel, html)

    def test_the_in_page_button_passes(self):
        self.assertEqual(self.problems(page(ENLIST)), [])

    def test_the_no_js_download_fallback_passes(self):
        fallback = '<span data-machines-static><a class="button button-secondary" href="/download/">Download</a></span>'
        self.assertEqual(self.problems(page(ENLIST + fallback)), [])

    def test_a_link_to_download_fails(self):
        problems = self.problems(page('<a class="button button-secondary" href="/download/">Enlist a computer</a>'))
        self.assertEqual(len(problems), 1)
        self.assertIn("a reads 'Enlist a computer'", problems[0])
        self.assertIn("'/download/'", problems[0])

    def test_a_link_to_anywhere_fails(self):
        self.assertEqual(len(self.problems(page('<a href="/pricing/">Enlist a computer</a>'))), 1)

    def test_a_button_with_an_href_fails(self):
        html = page('<button type="button" data-enlist href="/download/">Enlist a computer</button>')
        self.assertEqual(len(self.problems(html)), 1)

    def test_a_button_with_a_bare_href_fails(self):
        html = page('<button type="button" data-enlist href>Enlist a computer</button>')
        self.assertEqual(len(self.problems(html)), 1)

    def test_a_button_without_the_enlist_marker_fails(self):
        self.assertEqual(len(self.problems(page('<button type="button">Enlist a computer</button>'))), 1)

    def test_a_submit_button_fails(self):
        self.assertEqual(len(self.problems(page('<button type="submit" data-enlist>Enlist a computer</button>'))), 1)

    def test_label_is_whitespace_normalised(self):
        html = page('<a href="/download/">\n  Enlist   a computer\n</a>')
        self.assertEqual(len(self.problems(html)), 1)

    def test_other_labels_are_not_enlist_controls(self):
        self.assertEqual(self.problems(page('<a href="/download/">Download</a>')), [])


class CheckTreeTest(unittest.TestCase):
    def run_on(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, body in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body, encoding="utf-8")
            return check.check(root)

    def test_home_allows_multiple_primaries_but_checks_labels(self):
        self.assertEqual(self.run_on({"index.html": page(PRIMARY + PRIMARY + ENLIST)}), [])
        problems = self.run_on({"index.html": page(PRIMARY + '<a href="/download/">Download free</a>')})
        self.assertEqual(len(problems), 1)
        self.assertIn("Download free", problems[0])

    def test_home_is_covered_by_the_enlist_rule(self):
        problems = self.run_on({"index.html": page(PRIMARY + '<a class="button button-secondary" href="/download/">Enlist a computer</a>')})
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].startswith("index.html:"))
        self.assertIn("never navigates", problems[0])

    def test_home_reveille_preview_is_covered_by_the_enlist_rule(self):
        problems = self.run_on({"home-reveille/index.html": page('<a href="/download/">Enlist a computer</a>')})
        self.assertEqual(len(problems), 1)

    def test_docs_pages_skip_the_enlist_rule(self):
        self.assertEqual(self.run_on({"docs/x/index.html": page('<a href="/download/">Enlist a computer</a>')}), [])

    def test_home_reveille_preview_allows_multiple_primaries(self):
        self.assertEqual(self.run_on({"home-reveille/index.html": page(PRIMARY + PRIMARY)}), [])

    def test_docs_pages_are_skipped(self):
        self.assertEqual(self.run_on({"docs/reference/cli/index.html": page(PRIMARY + PRIMARY)}), [])

    def test_other_pages_are_checked(self):
        problems = self.run_on({
            "ai/index.html": page(PRIMARY + PRIMARY),
            "download/index.html": page(PRIMARY),
        })
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].startswith("ai/index.html:"))

    def test_main_exits_zero_on_a_clean_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "download").mkdir()
            Path(tmp, "download", "index.html").write_text(page(PRIMARY + SECONDARY), encoding="utf-8")
            self.assertEqual(check.main(["check", tmp]), 0)

    def test_main_exits_one_on_a_violation(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "ai").mkdir()
            Path(tmp, "ai", "index.html").write_text(page(PRIMARY + PRIMARY), encoding="utf-8")
            self.assertEqual(check.main(["check", tmp]), 1)


if __name__ == "__main__":
    unittest.main()

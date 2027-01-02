#!/usr/bin/env python3
"""Tests for product_links_live.py, with the site's answers and gh played by stand-ins.

Intent: once a day, request every address the product links on the published
site; a page that does not answer, an alias that leads nowhere or a missing
anchor opens or updates one tracking issue, and a healthy run closes it.

Run with `make test-scripts` (CI runs it too).
"""

import json
import unittest

import product_links_live as live
from test_published_docs import alias, page

ORIGIN = "https://blowhorn.ai"
PROFILES = {"url": "/docs/reference/profiles/", "from": ["feature profiles docs[0]"]}
EXPORT = {"url": "/docs/how-to/measure/analytics/#export-a-chart", "from": ["feature analytics docs[0]"]}
ANALYTICS = {"url": "/docs/how-to/measure/analytics/", "from": ["feature analytics docs[1]"]}


class Site:
    """A published site: address -> (status, html), a list of answers to give in turn, or an OSError."""

    def __init__(self, pages):
        self.pages = pages
        self.requests = []

    def __call__(self, url):
        self.requests.append(url)
        answer = self.pages.get(url, (404, ""))
        if isinstance(answer, list):
            answer = answer.pop(0) if len(answer) > 1 else answer[0]
        if isinstance(answer, OSError):
            raise answer
        return answer


def check(site, links, known_broken=None):
    return live.check_links(links, known_broken or {}, fetch_page=site, wait=0, concurrency=1)


class CheckLinksTest(unittest.TestCase):
    def test_pages_that_answer_with_their_anchors_pass_and_each_page_is_requested_once(self):
        site = Site({
            f"{ORIGIN}/docs/reference/profiles/": (200, page()),
            f"{ORIGIN}/docs/how-to/measure/analytics/": (200, page('<h2 id="export-a-chart">x</h2>')),
        })
        self.assertEqual(check(site, [PROFILES, EXPORT, ANALYTICS]), ([], []))
        self.assertEqual(sorted(site.requests), [
            f"{ORIGIN}/docs/how-to/measure/analytics/", f"{ORIGIN}/docs/reference/profiles/"])

    def test_a_page_that_answers_404_is_broken_and_names_what_links_it(self):
        failures, _ = check(Site({}), [PROFILES])
        self.assertEqual(failures, [{
            "url": f"{ORIGIN}/docs/reference/profiles/", "reason": "answered 404",
            "from": ["feature profiles docs[0]"]}])

    def test_an_alias_page_is_followed_to_a_page_that_answers(self):
        site = Site({
            f"{ORIGIN}/docs/reference/profiles/": (200, alias(f"{ORIGIN}/docs/reference/profile-fields/")),
            f"{ORIGIN}/docs/reference/profile-fields/": (200, page()),
        })
        self.assertEqual(check(site, [PROFILES]), ([], []))

    def test_an_alias_page_that_leads_to_a_404_is_broken(self):
        site = Site({f"{ORIGIN}/docs/reference/profiles/": (200, alias(f"{ORIGIN}/docs/how-to/set-up/add-a-profile/"))})
        failures, _ = check(site, [PROFILES])
        self.assertEqual(failures[0]["reason"],
                         f"redirects to {ORIGIN}/docs/how-to/set-up/add-a-profile/, which answered 404")

    def test_a_missing_anchor_is_broken_while_the_page_itself_is_not(self):
        site = Site({f"{ORIGIN}/docs/how-to/measure/analytics/": (200, page('<h2 id="download-a-chart">x</h2>'))})
        failures, _ = check(site, [EXPORT, ANALYTICS])
        self.assertEqual([(f["url"], f["reason"]) for f in failures], [
            (f"{ORIGIN}/docs/how-to/measure/analytics/#export-a-chart", "the page has no #export-a-chart")])

    def test_a_server_error_is_tried_again_before_it_counts(self):
        site = Site({f"{ORIGIN}/docs/reference/profiles/": [(503, ""), OSError("timed out"), (200, page())]})
        self.assertEqual(check(site, [PROFILES]), ([], []))
        self.assertEqual(len(site.requests), 3)

    def test_a_site_that_never_answers_is_broken_after_three_attempts(self):
        site = Site({f"{ORIGIN}/docs/reference/profiles/": OSError("timed out")})
        failures, _ = check(site, [PROFILES])
        self.assertEqual(failures[0]["reason"], "request failed: timed out")
        self.assertEqual(len(site.requests), 3)

    def test_a_known_broken_address_is_a_note(self):
        failures, notes = check(Site({}), [PROFILES], {"/docs/reference/profiles/": "a draft in the product"})
        self.assertEqual(failures, [])
        self.assertEqual(notes, [f"{ORIGIN}/docs/reference/profiles/: answered 404 (known: a draft in the product)"])


class Gh:
    """Stands in for the gh CLI: records each call and lists the issues it was given."""

    def __init__(self, issues=(), refuse_label=False):
        self.issues = list(issues)
        self.calls = []
        self.refuse_label = refuse_label

    def __call__(self, *args):
        self.calls.append(args)
        if args[:2] == ("issue", "list"):
            return json.dumps(self.issues)
        if args[:2] == ("issue", "create") and "--label" in args and self.refuse_label:
            raise RuntimeError("gh issue create failed: label not found")
        return ""

    def verbs(self):
        return [call[1] for call in self.calls if call[1] != "list"]


TRACKER = {"number": 41, "title": live.ISSUE_TITLE, "body": f"{live.ISSUE_MARKER}\nold list"}
REPORT = "1 of 321 addresses the product links are broken on https://blowhorn.ai:\n\n- https://blowhorn.ai/docs/reference/profiles/: answered 404 (linked by feature profiles docs[0])\n"


class TrackingIssueTest(unittest.TestCase):
    def test_broken_links_open_one_issue_carrying_the_list(self):
        gh = Gh()
        self.assertEqual(live.update_issue("broken", REPORT, "https://example.test/run/1", gh), "created")
        create = gh.calls[-1]
        self.assertEqual(create[:4], ("issue", "create", "--title", live.ISSUE_TITLE))
        body = create[create.index("--body") + 1]
        self.assertIn(live.ISSUE_MARKER, body)
        self.assertIn("/docs/reference/profiles/: answered 404", body)

    def test_broken_links_update_the_open_issue_instead_of_opening_another(self):
        gh = Gh([TRACKER])
        self.assertEqual(live.update_issue("broken", REPORT, "https://example.test/run/2", gh), "updated")
        self.assertEqual(gh.verbs(), ["edit"])
        self.assertEqual(gh.calls[-1][:3], ("issue", "edit", "41"))

    def test_an_issue_with_the_title_but_not_the_marker_is_left_alone(self):
        gh = Gh([{"number": 7, "title": live.ISSUE_TITLE, "body": "written by a person"}])
        self.assertEqual(live.update_issue("broken", REPORT, "", gh), "created")

    def test_a_missing_label_does_not_stop_the_issue_opening(self):
        gh = Gh(refuse_label=True)
        self.assertEqual(live.update_issue("broken", REPORT, "", gh), "created")
        self.assertEqual(gh.verbs(), ["create", "create"])
        self.assertNotIn("--label", gh.calls[-1])

    def test_a_healthy_run_closes_the_open_issue_and_opens_nothing(self):
        gh = Gh([TRACKER])
        self.assertEqual(live.update_issue("healthy", "", "", gh), "closed")
        self.assertEqual(gh.calls[-1][:3], ("issue", "close", "41"))
        self.assertEqual(live.update_issue("healthy", "", "", Gh()), "nothing")

    def test_a_check_that_could_not_run_keeps_the_last_list(self):
        gh = Gh([TRACKER])
        self.assertEqual(live.update_issue("failed", "", "https://example.test/run/3", gh), "commented")
        self.assertEqual(gh.verbs(), ["comment"])
        self.assertEqual(live.update_issue("failed", "", "", Gh()), "nothing")

    def test_a_list_too_long_for_one_issue_is_cut_and_says_so(self):
        body = live.issue_body("- https://blowhorn.ai/docs/x/: answered 404\n" * 3000, "https://example.test/run/4")
        self.assertLessEqual(len(body), live.BODY_LIMIT + 100)
        self.assertIn("The list is cut here", body)


if __name__ == "__main__":
    unittest.main()

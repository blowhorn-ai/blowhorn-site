import json
import tempfile
import unittest
from pathlib import Path

import check_download_links as check

LATEST = "https://github.com/blowhorn-ai/blowhorn-site/releases/latest/download/Blowhorn-mac.dmg"
ALIAS = "https://github.com/blowhorn-ai/blowhorn-site/releases/download/v1.27.3/Blowhorn-mac.dmg"
PINNED = "https://github.com/blowhorn-ai/blowhorn-site/releases/download/v1.27.3/Blowhorn-1.27.3-mac-universal.dmg"
INSTALLER = "https://github.com/blowhorn-ai/blowhorn-site/releases/download/v1.27.3/Blowhorn-1.27.3-x64-setup.exe"
WITH_WINDOWS = {"version": "1.27.3", "windows": {"sha256": "a" * 64, "size": 145991768}}
MAC_ONLY = {"version": "1.27.3"}
# The pinned release has no installer yet, so the page keeps the older one.
WITH_OLDER_WINDOWS = {"version": "1.27.3", "windows": {"version": "1.27.2", "sha256": "a" * 64, "size": 145991768}}
OLDER_INSTALLER = INSTALLER.replace("1.27.3", "1.27.2")


class CheckDownloadLinksTest(unittest.TestCase):
    def run_on(self, files, pinned=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "public"
            for name, body in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(body)
            args = ["check", str(root)]
            if pinned is not None:
                data = Path(tmp) / "download.json"
                data.write_text(json.dumps(pinned))
                args.append(str(data))
            return check.main(args)

    def test_pinned_links_pass(self):
        self.assertEqual(self.run_on({"download/index.html": f'<a href="{PINNED}">Download</a>'}), 0)

    def test_unversioned_alias_link_fails(self):
        self.assertEqual(self.run_on({"download/index.html": f'<a href="{ALIAS}">Download</a>'}), 1)

    def test_latest_link_in_a_page_fails(self):
        self.assertEqual(self.run_on({"docs/install/index.html": f'<a href="{LATEST}">dmg</a>'}), 1)

    def test_latest_url_in_json_ld_fails(self):
        self.assertEqual(self.run_on({"index.html": f'<script type="application/ld+json">{{"downloadUrl":"{LATEST}"}}</script>'}), 1)

    def test_latest_url_in_a_script_fails(self):
        self.assertEqual(self.run_on({"js/main.js": f'location.href = "{LATEST}";'}), 1)

    def test_prose_about_the_hazard_passes(self):
        self.assertEqual(self.run_on({"docs/index.html": "<p>/releases/latest/download resolves to an axi release.</p>"}), 0)

    def test_the_recorded_windows_installer_and_its_sha256_pass(self):
        page = f'<a href="{INSTALLER}">Download</a> <a href="{INSTALLER}.sha256">SHA-256</a>'
        self.assertEqual(self.run_on({"download/index.html": page}, WITH_WINDOWS), 0)

    def test_an_installer_link_without_the_windows_record_fails(self):
        self.assertEqual(self.run_on({"download/index.html": f'<a href="{INSTALLER}">Download</a>'}, MAC_ONLY), 1)

    def test_an_installer_sha256_link_without_the_windows_record_fails(self):
        self.assertEqual(self.run_on({"download/index.html": f'<a href="{INSTALLER}.sha256">SHA-256</a>'}, MAC_ONLY), 1)

    def test_an_installer_on_another_version_fails(self):
        other = INSTALLER.replace("1.27.3", "1.27.2")
        self.assertEqual(self.run_on({"download/index.html": f'<a href="{other}">Download</a>'}, WITH_WINDOWS), 1)

    def test_the_older_installer_named_by_windows_version_and_its_sha256_pass(self):
        page = f'<a href="{OLDER_INSTALLER}">Download</a> <a href="{OLDER_INSTALLER}.sha256">SHA-256</a>'
        self.assertEqual(self.run_on({"download/index.html": page}, WITH_OLDER_WINDOWS), 0)

    def test_the_pinned_version_installer_fails_when_windows_version_is_older(self):
        for url in (INSTALLER, f"{INSTALLER}.sha256"):
            self.assertEqual(self.run_on({"download/index.html": f'<a href="{url}">Download</a>'}, WITH_OLDER_WINDOWS), 1, url)

    def test_an_installer_on_a_windows_pre_release_tag_fails(self):
        tagged = INSTALLER.replace("/v1.27.3/", "/windows-v1.27.3/")
        self.assertEqual(self.run_on({"download/index.html": f'<a href="{tagged}">Download</a>'}, WITH_WINDOWS), 1)

    def test_the_repository_data_file_is_read_by_default(self):
        recorded = json.loads(check.DOWNLOAD_JSON.read_text())
        expected = 0 if recorded.get("windows") else 1
        installer = INSTALLER.replace("1.27.3", (recorded.get("windows") or {}).get("version", recorded["version"]))
        self.assertEqual(self.run_on({"download/index.html": f'<a href="{installer}">Download</a>'}), expected)

    def test_an_unreadable_data_file_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(check.main(["check", tmp, str(Path(tmp) / "missing.json")]), 2)


if __name__ == "__main__":
    unittest.main()

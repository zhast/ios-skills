"""Offline branding regression checks using fictional compiled-catalog records."""
import copy
import importlib.util
import plistlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PATH = Path(__file__).resolve().parents[1] / "skills/ios-app-store-submission/scripts/verify_release_branding.py"
spec = importlib.util.spec_from_file_location("verify_release_branding", PATH)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


class BrandingTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.archive = self.root / "Example.xcarchive"
        self.app = self.archive / "Products/Applications/Example.app"
        self.app.mkdir(parents=True)
        (self.archive / "Info.plist").write_bytes(plistlib.dumps({
            "ApplicationProperties": {"ApplicationPath": "Applications/Example.app"}}))
        self.info = {"DTPlatformName": "iphoneos", "CFBundlePackageType": "APPL",
                     "CFBundleIdentifier": "org.example.fictional", "CFBundleShortVersionString": "1.0",
                     "CFBundleVersion": "9", "CFBundleDisplayName": "Example", "CFBundleIcons": {
                        "CFBundlePrimaryIcon": {"CFBundleIconName": "AppIcon",
                                                "CFBundleIconFiles": ["AppIcon60x60"]}}}
        (self.app / "Info.plist").write_bytes(plistlib.dumps(self.info))
        (self.app / "Assets.car").write_bytes(b"synthetic compiled asset catalog v2")
        self.png = self.app / "AppIcon60x60@2x.png"
        # Placeholder bytes for fingerprint/path tests (not a decoded image).
        self.png.write_bytes(b"\x89PNG\r\n\x1a\n" + b"synthetic reviewed raster")
        self.records = [
            {"AssetType": "Icon Image", "Name": "AppIcon", "Idiom": "phone", "PixelWidth": 1024,
             "PixelHeight": 1024, "Scale": 1, "SHA1Digest": "fictional-approved-compiled-icon"},
            {"AssetType": "Icon Image", "Name": "AppIcon", "Idiom": "phone", "PixelWidth": 1024,
             "PixelHeight": 1024, "Scale": 1, "Appearance": "UIAppearanceDark",
             "SHA1Digest": "fictional-approved-dark-icon"}]
        self.catalog = patch.object(gate, "catalog_info", return_value=self.records).start()
        self.addCleanup(patch.stopall)
        self.artwork = self.root / "artwork.png"
        self.artwork.write_bytes(b"approved source artwork fixture")
        self.contact = self.root / "compiled-review.png"
        self.contact.write_bytes(b"compiled visual review fixture")
        self.listing = {"app_id": "123", "bundle_id": "org.example.fictional", "version": "1.0",
                        "build": "9", "build_id": "fictional-build-id",
                        "localized_titles": {"en-US": "Example: Fresh Identity"},
                        "screenshot_sets": {"en-US/phone": ["a"*32, "b"*32]}}
        self.approval = {"schema": 1, "review": {"approved": True, "reviewer": "Fixture reviewer",
                         "reviewed_at": "2027-01-01", "approved_artwork_sha256": gate.digest(self.artwork),
                         "compiled_review_sha256": gate.digest(self.contact)},
                         "expected_artifact": gate.fingerprint(self.archive),
                         "expected_listing": copy.deepcopy(self.listing)}

    def verify(self, listing=None, require_listing=False):
        return gate.validate_approval(self.approval, gate.fingerprint(self.archive),
                                      self.artwork, self.contact, listing, require_listing)

    def test_reviewed_archive_matches(self):
        self.assertIn("matched", self.verify(self.listing, True)["listing"])

    def test_archive_path_and_direct_bundle_agree(self):
        self.assertEqual(gate.fingerprint(self.archive), gate.fingerprint(self.app))

    def test_old_blue_icon_same_name_and_bundle_metadata_is_rejected(self):
        # The developer replaced the mascot/UI but forgot the actual target icon.
        self.catalog.return_value = [dict(r, SHA1Digest="fictional-old-icon") for r in self.records]
        with self.assertRaisesRegex(gate.GateError, "Compiled branding differs"):
            self.verify()

    def test_changed_catalog_rejected_even_with_matching_rendition_metadata(self):
        (self.app / "Assets.car").write_bytes(b"same icon name, changed layered catalog")
        with self.assertRaisesRegex(gate.GateError, "Compiled branding differs"):
            self.verify()

    def test_changed_fallback_rejected_even_with_matching_catalog(self):
        self.png.write_bytes(b"\x89PNG\r\n\x1a\n" + b"old fallback raster fixture")
        with self.assertRaisesRegex(gate.GateError, "Compiled branding differs"):
            self.verify()

    def test_missing_default_rendition(self):
        self.catalog.return_value = [self.records[1]]
        with self.assertRaisesRegex(gate.GateError, "No default compiled"):
            self.verify()

    def test_missing_declared_fallback(self):
        self.png.unlink()
        with self.assertRaisesRegex(gate.GateError, "Missing declared"):
            self.verify()

    def test_pending_brand_approval_rejected(self):
        self.approval["review"]["approved"] = False
        with self.assertRaisesRegex(gate.GateError, "approval is pending"):
            self.verify()

    def test_reviewed_artwork_and_review_evidence_both_required(self):
        with self.assertRaisesRegex(gate.GateError, "Both approved"):
            gate.validate_approval(self.approval, gate.fingerprint(self.app), self.artwork, None)
        self.contact.write_bytes(b"different proof")
        with self.assertRaisesRegex(gate.GateError, "review evidence mismatch"):
            self.verify()

    def test_names_and_versions_are_pinned(self):
        for key, old in (("CFBundleDisplayName", "Previous App"), ("CFBundleVersion", "8")):
            with self.subTest(key=key):
                info = dict(self.info, **{key: old})
                (self.app / "Info.plist").write_bytes(plistlib.dumps(info))
                with self.assertRaisesRegex(gate.GateError, "Bundle identity"):
                    self.verify()

    def test_localized_old_display_name_is_rejected(self):
        locale = self.app / "fr.lproj"
        locale.mkdir()
        (locale / "InfoPlist.strings").write_bytes(plistlib.dumps({"CFBundleDisplayName": "Old App"}))
        with self.assertRaisesRegex(gate.GateError, "Compiled branding differs"):
            self.verify()

    def test_simulator_is_not_release(self):
        (self.app / "Info.plist").write_bytes(plistlib.dumps(dict(self.info, DTPlatformName="iphonesimulator")))
        with self.assertRaisesRegex(gate.GateError, "actual device build"):
            self.verify()

    def test_listing_is_required_for_store_gate(self):
        with self.assertRaisesRegex(gate.GateError, "readback is required"):
            self.verify(require_listing=True)

    def test_wrong_selected_version_or_build_is_rejected(self):
        for key, value in (("version", "2.0"), ("build", "10"), ("bundle_id", "org.example.other")):
            with self.subTest(key=key), self.assertRaisesRegex(gate.GateError, "does not match"):
                self.verify(dict(self.listing, **{key: value}), True)

    def test_wrong_store_build_id_app_id_title_or_order_rejected(self):
        cases = {"app_id": "456", "build_id": "different",
                 "localized_titles": {"en-US": "Old App"},
                 "screenshot_sets": {"en-US/phone": ["b"*32, "a"*32]}}
        for key, value in cases.items():
            with self.subTest(key=key), self.assertRaisesRegex(gate.GateError, "differs from approval"):
                self.verify(dict(self.listing, **{key: value}), True)

    def test_archive_escape_rejected(self):
        (self.archive / "Info.plist").write_bytes(plistlib.dumps(
            {"ApplicationProperties": {"ApplicationPath": "../Outside.app"}}))
        with self.assertRaisesRegex(gate.GateError, "invalid ApplicationPath"):
            self.verify()


if __name__ == "__main__":
    unittest.main()

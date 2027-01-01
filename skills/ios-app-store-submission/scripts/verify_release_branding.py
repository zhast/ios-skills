#!/usr/bin/env python3
"""Read-only branding gate for an iOS .app or .xcarchive; never approves an asset."""
import argparse
import hashlib
import json
import plistlib
import re
import subprocess
import sys
from pathlib import Path


class GateError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise GateError(message)


def digest(path):
    require(path.is_file() and not path.is_symlink(), f"Missing regular file: {path.name}")
    h = hashlib.sha256()
    with path.open("rb") as f:
        for part in iter(lambda: f.read(1024 * 1024), b""):
            h.update(part)
    return h.hexdigest()


def read_plist(path):
    try:
        return plistlib.loads(path.read_bytes())
    except plistlib.InvalidFileException:
        return plistlib.loads(subprocess.check_output(
            ["/usr/bin/plutil", "-convert", "xml1", "-o", "-", str(path)]))


def nonempty_string(value):
    return isinstance(value, str) and bool(value.strip())


def app_path(path):
    if path.suffix == ".xcarchive":
        properties = read_plist(path / "Info.plist").get("ApplicationProperties", {})
        relative = Path(properties.get("ApplicationPath", ""))
        # Xcode archives conventionally point to Applications/<host>.app within Products.
        require(relative.parts and not relative.is_absolute() and ".." not in relative.parts,
                "Archive has an invalid ApplicationPath")
        product = path / "Products" / relative
        require(product.resolve().is_relative_to((path / "Products").resolve()),
                "Archive application escapes Products")
        path = product
    require(path.suffix == ".app" and path.is_dir() and not path.is_symlink(),
            "Expected a host .app or valid .xcarchive")
    return path


def catalog_info(path):
    return json.loads(subprocess.check_output(["xcrun", "assetutil", "--info", str(path)]))


def fingerprint(path):
    app = app_path(path)
    info = read_plist(app / "Info.plist")
    identity = {key: info.get(key) for key in (
        "CFBundleIdentifier", "CFBundleShortVersionString", "CFBundleVersion")}
    require(all(nonempty_string(value) for value in identity.values()), "Missing bundle/version/build identity")
    require(info.get("CFBundlePackageType") == "APPL", "Expected host application, not extension")
    require(info.get("DTPlatformName") == "iphoneos", "Expected actual device build, not simulator")
    identity["CFBundleDisplayName"] = info.get("CFBundleDisplayName") or info.get("CFBundleName")
    require(nonempty_string(identity["CFBundleDisplayName"]), "Missing app display name")

    localized_names = {}
    for strings in sorted(app.glob("*.lproj/InfoPlist.strings")):
        require(strings.resolve().is_relative_to(app.resolve()) and not strings.is_symlink(),
                "Localized plist escaped the host bundle")
        localized = read_plist(strings)
        value = localized.get("CFBundleDisplayName") or localized.get("CFBundleName")
        if value is not None:
            require(nonempty_string(value), "Invalid localized app display name")
            localized_names[strings.parent.stem] = value

    icon_config = {key: info[key] for key in ("CFBundleIcons", "CFBundleIcons~ipad") if key in info}
    require(icon_config and "CFBundleIcons" in icon_config, "Missing primary icon declarations")
    primary = set()
    names = set()
    fallback_stems = set()
    for key, entry in icon_config.items():
        icon = entry["CFBundlePrimaryIcon"]
        name = icon.get("CFBundleIconName")
        require(nonempty_string(name), f"Missing catalog icon name in {key}")
        primary.add(name)
        for record in [icon] + list(entry.get("CFBundleAlternateIcons", {}).values()):
            name = record.get("CFBundleIconName")
            if name is not None:
                require(nonempty_string(name), "Invalid icon catalog name")
                names.add(name)
            for stem in record.get("CFBundleIconFiles", []):
                require(nonempty_string(stem) and Path(stem).name == stem,
                        "Invalid fallback icon file declaration")
                fallback_stems.add(stem.removesuffix(".png"))

    catalog = app / "Assets.car"
    catalog_hash = digest(catalog)
    require(catalog.stat().st_size > 0, "Empty compiled asset catalog")
    records = catalog_info(catalog)
    require(isinstance(records, list), "Unrecognized assetutil output; stop and review Xcode support")
    renditions = []
    for row in records:
        if row.get("Name") not in names or row.get("AssetType") != "Icon Image":
            continue
        image = {key: row.get(key) for key in (
            "Name", "Idiom", "PixelWidth", "PixelHeight", "Scale", "SHA1Digest")}
        image["Appearance"] = row.get("Appearance", "default")
        require(all(isinstance(image[k], int) and image[k] > 0 for k in ("PixelWidth", "PixelHeight")),
                "Invalid compiled icon dimensions")
        require(nonempty_string(image["SHA1Digest"]), "Missing compiled icon digest")
        renditions.append(image)
    for name in primary:
        require(any(r["Name"] == name and r["Appearance"] in (
            "default", "UIAppearanceAny", "UIAppearanceLight") for r in renditions),
            f"No default compiled icon image for {name}; do not approve unsupported assetutil output")
    for name in names:
        require(any(r["Name"] == name for r in renditions), f"No compiled icon image for {name}")
    fallback = {}
    for stem in sorted(fallback_stems):
        pattern = re.compile(re.escape(stem) + r"(?:(?:@\d+(?:\.\d+)?x)|(?:~(?:ipad|iphone)))*\.png$")
        matches = sorted(p for p in app.iterdir() if pattern.fullmatch(p.name))
        require(matches, f"Missing declared icon fallback PNG: {stem}")
        for image in matches:
            require(image.stat().st_size > 24, f"Empty fallback image: {image.name}")
            with image.open("rb") as f:
                require(f.read(8) == b"\x89PNG\r\n\x1a\n", f"Invalid fallback PNG: {image.name}")
            fallback[image.name] = digest(image)
    return {
        "identity": identity,
        "localized_display_names": localized_names,
        "icon_declarations": icon_config,
        "compiled_catalog_sha256": catalog_hash,
        "compiled_icon_renditions": sorted(renditions, key=lambda row: json.dumps(row, sort_keys=True)),
        "fallback_png_sha256": fallback,
    }


def validate_listing(data):
    require(isinstance(data, dict), "Expected normalized store listing")
    require(set(data) == {"app_id", "bundle_id", "version", "build", "build_id", "localized_titles",
                          "screenshot_sets"}, "Store readback fields missing or unsupported")
    require(all(nonempty_string(data[k]) for k in ("app_id", "bundle_id", "version", "build", "build_id")),
            "Missing store app or selected build identity")
    titles = data["localized_titles"]
    require(isinstance(titles, dict) and titles and
            all(nonempty_string(k) and nonempty_string(v) for k, v in titles.items()),
            "Missing localized store titles")
    screenshots = data["screenshot_sets"]
    require(isinstance(screenshots, dict) and screenshots and all(
        isinstance(items, list) and items and nonempty_string(k)
        and all(isinstance(x, str) and re.fullmatch(r"[0-9a-fA-F]{32,128}", x) for x in items)
        for k, items in screenshots.items()), "Missing ordered screenshot source checksums")
    require(all(k.split("/", 1)[0] in titles and "/" in k for k in screenshots),
            "Screenshot sets must be locale/display pairs with known titles")


def validate_approval(approval, actual, artwork, compiled_review, listing=None, require_listing=False):
    require(approval.get("schema") == 1, "Unsupported or missing approval schema")
    review = approval.get("review", {})
    require(review.get("approved") is True and all(nonempty_string(review.get(k)) for k in (
        "reviewer", "reviewed_at", "approved_artwork_sha256", "compiled_review_sha256")),
        "Brand approval is pending; compare the actual compiled icon with approved artwork first")
    require(artwork is not None and compiled_review is not None,
            "Both approved artwork and compiled-artifact review evidence are required")
    require(review["approved_artwork_sha256"] == digest(artwork), "Approved artwork fingerprint mismatch")
    require(review["compiled_review_sha256"] == digest(compiled_review), "Compiled review evidence mismatch")
    require(actual.get("identity") == approval.get("expected_artifact", {}).get("identity"),
            "Bundle identity, display name, version or build differs from approval")
    expected = approval.get("expected_artifact")
    require(expected and actual == expected,
            "Compiled branding differs from reviewed artifact (icon catalog, renditions, fallback or names)")

    if require_listing:
        require(listing is not None, "App Store readback is required before submission")
    if listing is not None:
        validate_listing(listing)
        validate_listing(approval.get("expected_listing"))
        identity = actual["identity"]
        require((listing["bundle_id"], listing["version"], listing["build"]) ==
                (identity["CFBundleIdentifier"], identity["CFBundleShortVersionString"], identity["CFBundleVersion"]),
                "Selected store app/version/build does not match the compiled candidate")
        require(listing == approval["expected_listing"],
                "Store app/build ID, localized title or ordered screenshot checksum differs from approval")
    return {"artifact": "matched exact reviewed compiled branding",
            "listing": "matched normalized readback" if listing is not None else "not checked (archive gate only)"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    inspect = subs.add_parser("inspect", help="Print actual compiled fingerprint; this is not approval.")
    inspect.add_argument("--app", type=Path, required=True)
    verify = subs.add_parser("verify", help="Fail unless actual branding matches independently reviewed artifact.")
    verify.add_argument("--app", type=Path, required=True)
    verify.add_argument("--approval", type=Path, required=True)
    verify.add_argument("--artwork", type=Path)
    verify.add_argument("--compiled-review", type=Path)
    verify.add_argument("--listing", type=Path)
    verify.add_argument("--require-listing", action="store_true")
    args = parser.parse_args()
    result = fingerprint(args.app)
    if args.command == "verify":
        approval = json.loads(args.approval.read_text())
        listing = json.loads(args.listing.read_text()) if args.listing else None
        result = validate_approval(approval, result, args.artwork, args.compiled_review, listing,
                                   args.require_listing)
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (GateError, KeyError, TypeError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(f"Branding gate failed: {exc}")

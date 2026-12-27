#!/usr/bin/env python3
"""Static NiagaraOS source preflight. Does not download, build, flash, or sign."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
manifest = ROOT / "gta3xlwifi.xml"
workflow = ROOT / ".github/workflows/build-rom.yml"
preflight_workflow = ROOT / ".github/workflows/niagara-preflight.yml"
source_audit = ROOT / "docs/ARM64_SOURCE_REQUIREMENTS.md"
baseline_audit = ROOT / "docs/ARM64_BASELINE_AUDIT.md"
errors = []
warnings = []

expected = {
    ("oddhap/android_device_samsung_gta3xlwifi", "device/samsung/gta3xlwifi"):
        "e6ef2fedeabe88b28d1899d4f865a05639c4c7ec",
    ("oddhap/android_kernel_samsung_gta3xlwifi", "kernel/samsung/gta3xlwifi"):
        "669b9584e678ce5865ed38e04c24639082d78de1",
    ("oddhap/android_vendor_samsung_gta3xlwifi", "vendor/samsung/gta3xlwifi"):
        "29e8615b2f4af1da936bd791af45cd9632c286f7",
}

if not manifest.is_file():
    errors.append("Missing gta3xlwifi.xml")
else:
    try:
        root = ET.parse(manifest).getroot()
        found = {}
        for project in root.findall("project"):
            key = (project.get("name", ""), project.get("path", ""))
            found[key] = project.get("revision", "")
        for key, revision in expected.items():
            actual = found.get(key)
            if actual != revision:
                errors.append(
                    f"Manifest pin mismatch for {key[0]} at {key[1]}: "
                    f"expected {revision}, found {actual or 'MISSING'}"
                )
        for key in found:
            if key not in expected:
                warnings.append(f"Unreviewed manifest project: {key[0]} at {key[1]}")
    except ET.ParseError as exc:
        errors.append(f"Invalid XML manifest: {exc}")

if workflow.is_file():
    build_text = workflow.read_text(encoding="utf-8")
    if not re.search(r"(?m)^\s*if:\s*\$\{\{\s*false\s*\}\}", build_text):
        errors.append("ROM build job is not explicitly disabled on this branch")
    for token in ("appops set", "latest/download", "mka bacon"):
        if token in build_text:
            errors.append(f"Unsafe/unpinned build workflow pattern remains: {token!r}")
else:
    errors.append("Missing .github/workflows/build-rom.yml")

for path, required in (
    (source_audit, ("1,430", "25 platform", "firmware", "licensing")),
    (baseline_audit, ("not contain a flashable ROM", "Do not run the existing NiagaraOS workflow")),
):
    if not path.is_file():
        errors.append(f"Missing required audit document: {path.relative_to(ROOT)}")
        continue
    contents = path.read_text(encoding="utf-8")
    for phrase in required:
        if phrase.lower() not in contents.lower():
            errors.append(
                f"Audit document {path.relative_to(ROOT)} is missing required topic: {phrase}"
            )

if preflight_workflow.is_file():
    ci_text = preflight_workflow.read_text(encoding="utf-8")
    if "contents: read" not in ci_text:
        errors.append("Preflight workflow must retain read-only repository permissions")
    for forbidden in ("upload-artifact", "gh release create", "fastboot", "adb sideload"):
        if forbidden in ci_text:
            errors.append(f"Preflight workflow contains a forbidden action: {forbidden!r}")
else:
    errors.append("Missing .github/workflows/niagara-preflight.yml")

print("NiagaraOS static preflight (no build, no flash, no signing)")
for item in warnings:
    print(f"WARNING: {item}")
for item in errors:
    print(f"BLOCKER: {item}")
if errors:
    print(f"\nRESULT: BLOCKED ({len(errors)} blocker(s))")
    sys.exit(1)
print("\nRESULT: static checks passed; this is not proof of build or device compatibility.")

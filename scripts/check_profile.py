#!/usr/bin/env python3
"""Static verification for Alex H. Raber's GitHub profile README and assets."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
readme_path = os.path.join(ROOT, "README.md")
text = open(readme_path, encoding="utf-8").read()

required_markers = [
    "<!-- profile:name=",
    "<!-- profile:roles=",
    "<!-- profile:portrait -->",
    "<!-- /profile:portrait -->",
    "<!-- profile:summary -->",
    "<!-- /profile:summary -->",
    "<!-- profile:metrics -->",
    "<!-- /profile:metrics -->",
    "<!-- profile:flagship -->",
    "<!-- /profile:flagship -->",
    "<!-- profile:opensource -->",
    "<!-- /profile:opensource -->",
    "<!-- profile:career -->",
    "<!-- /profile:career -->",
    "<!-- profile:research -->",
    "<!-- /profile:research -->",
    "<!-- profile:tools -->",
    "<!-- /profile:tools -->",
    "<!-- profile:domains -->",
    "<!-- /profile:domains -->",
    "<!-- profile:contact -->",
    "<!-- /profile:contact -->",
]
for m in required_markers:
    assert m in text, f"Missing required marker: {m}"

# Verify uniform ASCII banner alignment
pre = text.split("<pre>")[1].split("</pre>")[0]
widths = set()
for line in pre.splitlines():
    clean = line.replace("<!-- profile:portrait -->", "").replace("<!-- /profile:portrait -->", "")
    if clean.strip():
        widths.add(len(clean))
assert len(widths) == 1, f"ASCII banner lines have inconsistent widths: {widths}"

# Verify required local assets exist
for rel in ("assets/alex-raber-resume.pdf", "assets/badges/aws.svg", "assets/badges/jax.svg"):
    full = os.path.join(ROOT, rel)
    assert os.path.isfile(full) and os.path.getsize(full) > 0, f"Missing or empty asset: {rel}"

# Ensure no links to known private source repositories
# (DecapodLabs/darkmatter is open-source MIT public; bible-within-reach, propodus, and clack remain private.)
for private_slug in (
    "github.com/alexhraber/bible-within-reach",
    "github.com/DecapodLabs/propodus",
    "github.com/DecapodLabs/clack",
):
    assert private_slug not in text, f"Private repository URL found in public README: {private_slug}"

print("check_profile.py: OK")

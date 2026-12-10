#!/usr/bin/env python3
"""Zero-dependency validator for tirion-tools/graphein-tests.

Checks:
  1. Every JSON corpus/spec file parses cleanly and matches required keys.
  2. Case IDs are globally unique and follow PREFIX-NNN format.
  3. Referenced .eml files exist and use clean synthetic domains/addresses (privacy & safety linter).
  4. No real user addresses, tracking tokens, or suspicious live personal domains slip into commits.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CORPUS_FILES = [
    "corpus/phishing/cases.json",
    "corpus/html-sanitizer/cases.json",
    "corpus/redteam-security/cases.json",
    "corpus/threading/cases.json",
    "corpus/mime/cases.json",
    "specs/ui-invariants.json",
    "specs/imap-sync.json",
    "specs/performance-invariants.json",
    "specs/accessibility-invariants.json",
]

ID_RE = re.compile(r"^[A-Z0-9]+-\d{3}$")

# Public brand domains explicitly permitted in phishing false-positive regression fixtures with synthetic local-parts.
ALLOWED_BRAND_DOMAINS = {
    "alectrautilities.com",
    "amazon.ca",
    "americanexpress.com",
    "canadapost-postescanada.ca",
    "facebook.com",
    "getsentry.com",
    "go.amex",
    "instagram.com",
    "linkedin.com",
    "paypal.com",
    "sentry.io",
    "teamviewer.com",
    "wayfair.ca",
    "youtube.com",
}

EMAIL_RE = re.compile(r"\b([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
SYNTHETIC_LOCAL_PARTS = {
    "alerts",
    "alice",
    "americanexpress",
    "billing",
    "bob",
    "donotreply",
    "ebilling",
    "editor",
    "info",
    "news",
    "noreply",
    "order-update",
    "reader",
    "security",
    "sender",
    "shopper",
    "support",
}


def domain_allowed(dom):
    d = dom.lower().rstrip(".")
    if d.endswith(".example") or d in {"example.com", "example.org", "example.net"}:
        return True
    for allowed in ALLOWED_BRAND_DOMAINS:
        if d == allowed or d.endswith("." + allowed):
            return True
    return False


def check_text_privacy(rel_path, text, problems):
    for local, dom in EMAIL_RE.findall(text):
        if not domain_allowed(dom):
            problems.append(f"{rel_path}: non-synthetic email domain '{local}@{dom}' (use .example or allowlisted brand)")
        elif not dom.lower().endswith(".example") and local.lower() not in SYNTHETIC_LOCAL_PARTS:
            problems.append(f"{rel_path}: non-synthetic local-part '{local}@{dom}' on public brand domain")


def main():
    problems = []
    seen_ids = set()
    total_cases = 0

    for rel in CORPUS_FILES:
        full = os.path.join(ROOT, rel)
        if not os.path.isfile(full):
            problems.append(f"missing required file: {rel}")
            continue
        with open(full, encoding="utf-8") as fh:
            raw = fh.read()
        check_text_privacy(rel, raw, problems)
        try:
            doc = json.loads(raw)
        except json.JSONDecodeError as exc:
            problems.append(f"{rel}: invalid JSON: {exc}")
            continue
        if doc.get("schema_version") != 1:
            problems.append(f"{rel}: schema_version must be 1")
        cases = doc.get("cases")
        if not isinstance(cases, list) or not cases:
            problems.append(f"{rel}: 'cases' must be a non-empty list")
            continue
        for idx, case in enumerate(cases):
            cid = case.get("id", "")
            title = case.get("title", "")
            if not ID_RE.match(cid):
                problems.append(f"{rel}: case[{idx}] has invalid id '{cid}'")
            elif cid in seen_ids:
                problems.append(f"{rel}: duplicate case id '{cid}'")
            else:
                seen_ids.add(cid)
            if not isinstance(title, str) or len(title.strip()) < 8:
                problems.append(f"{rel}: {cid or idx} missing descriptive title")
            if "eml" in case:
                eml_path = os.path.join(os.path.dirname(full), case["eml"])
                if not os.path.isfile(eml_path):
                    problems.append(f"{rel}: {cid} references missing EML '{case['eml']}'")
                else:
                    with open(eml_path, encoding="utf-8") as efh:
                        check_text_privacy(os.path.relpath(eml_path, ROOT), efh.read(), problems)
            total_cases += 1

    for p in problems:
        print("FAIL:", p)
    print(f"graphein-tests validate: {total_cases} case(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

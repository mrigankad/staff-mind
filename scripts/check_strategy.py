#!/usr/bin/env python3
"""Lint a technical strategy or RFC written in markdown.

Usage:
    python -I check_strategy.py strategy.md

Layout is in references/rfc-template.md. Sections are matched by keyword in
their heading: problem, options, decision, build or buy, sequencing, owner,
metric, non-goal, risk, open question.

Checks: title, problem with a number, two or more options, a do-nothing option,
reversible or irreversible labels, cost to reverse, build-or-buy calls with run
cost, sequencing with a stop check, owners, metrics with a target number and a
review date, non-goals, risks, open questions, vague phrases, red-flag phrases,
placeholders.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import re

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
BULLET_RE = re.compile(r"^\s*([-*+]|\d+[.)])\s+\S")
VAGUE = ["best practice", "industry standard", "future proof", "world-class",
         "state of the art", "cutting edge", "big tech"]
RED_FLAGS = ["rewrite from scratch", "we will figure", "everyone agrees",
             "10x", "not a priority right now", "evaluate later"]
PLACEHOLDER_RE = re.compile(r"(?i)\b(tbd|todo|xxx|lorem)\b")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}|\b\d{1,2} (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b", re.I)
TARGET_RE = re.compile(r"\d+(\.\d+)?\s*(%|ms|s\b|usd|eur|inr|gb|tb|x\b|/s|fte|days?|weeks?|months?|quarters?|hours?)|under \d|below \d|at least \d|\d{2,}", re.I)


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        if not self.rows:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / len(self.rows))


def parse_sections(lines):
    sections = []
    current = {"title": "(preamble)", "level": 0, "body": []}
    for line in lines:
        m = HEADING_RE.match(line)
        if m:
            sections.append(current)
            current = {"title": m.group(2).lower(), "level": len(m.group(1)), "body": []}
        else:
            current["body"].append(line)
    sections.append(current)
    return sections


def find(sections, *keywords):
    return [s for s in sections if any(k in s["title"] for k in keywords)]


def body_text(found):
    return "\n".join("\n".join(s["body"]) for s in found)


def bullets(found):
    return [l for s in found for l in s["body"] if BULLET_RE.match(l)]


def require(sections, r, label, keyword, level):
    found = find(sections, keyword)
    if found:
        r.add("OK", f"{label} section present")
    else:
        r.add(level, f"{label} section missing")
    return found


def check_title(lines, r):
    if any((m := HEADING_RE.match(l)) and len(m.group(1)) == 1 for l in lines):
        r.add("OK", "title present (level 1 heading)")
    else:
        r.add("WARN", "no level 1 title heading")


def check_problem(sections, r):
    found = require(sections, r, "problem", "problem", "FAIL")
    if found:
        text = body_text(found)
        if re.search(r"\d", text):
            r.add("OK", "problem states a number")
        else:
            r.add("WARN", "problem has no number; give the observed size, cost or rate")


def check_options(sections, r):
    found = require(sections, r, "options", "option", "FAIL")
    if not found:
        return
    n = len(bullets(found))
    if n < 2:
        r.add("FAIL", f"options lists {n} item(s); list at least two real options")
    else:
        r.add("OK", f"options lists {n} item(s)")
    if re.search(r"(?i)do nothing|status quo", body_text(found)):
        r.add("OK", "options includes a do-nothing baseline")
    else:
        r.add("WARN", "options has no do-nothing or status quo baseline")


def check_decision(sections, r):
    found = require(sections, r, "decision", "decision", "FAIL")
    if not found:
        return
    text = body_text(found)
    if re.search(r"(?i)\birreversible\b|\breversible\b", text):
        r.add("OK", "decision is labelled reversible or irreversible")
    else:
        r.add("FAIL", "decision is not labelled reversible or irreversible")
    if re.search(r"(?i)irreversible", text) and not re.search(r"(?i)cost to reverse|to undo|to reverse|weeks?|quarters?|months?", text):
        r.add("WARN", "irreversible decision has no cost to reverse")


def check_build_buy(sections, r):
    found = require(sections, r, "build or buy", "build", "WARN")
    if not found:
        return
    text = body_text(found)
    if re.search(r"(?i)\bbuy\b", text) and re.search(r"(?i)\bbuild\b", text):
        r.add("OK", "build or buy names both options")
    else:
        r.add("WARN", "build or buy section does not name both build and buy")
    if re.search(r"(?i)run cost|per year|a year|yearly|FTE|on-call", text):
        r.add("OK", "build or buy counts a run cost")
    else:
        r.add("WARN", "build or buy has no run cost; count on-call, hosting and licences")


def check_sequencing(sections, r):
    found = require(sections, r, "sequencing", "sequenc", "WARN")
    if found and not re.search(r"(?i)stop|kill|threshold|abort", body_text(found)):
        r.add("WARN", "sequencing has no stop check")


def check_owners(sections, r):
    found = require(sections, r, "owners", "owner", "FAIL")
    if found and not re.search(r"(?i)owner|owning role", body_text(found)):
        r.add("WARN", "owners section names no owning role")


def check_metrics(sections, r):
    found = require(sections, r, "metrics", "metric", "FAIL")
    if not found:
        return
    text = body_text(found)
    if TARGET_RE.search(text):
        r.add("OK", "metrics has a target number")
    else:
        r.add("FAIL", "metrics has no target number")
    if DATE_RE.search(text) or re.search(r"(?i)review", text):
        r.add("OK", "metrics has a review date")
    else:
        r.add("WARN", "metrics has no review date")


def check_non_goals(sections, r):
    require(sections, r, "non-goals", "non-goal", "FAIL")


def check_risks(sections, r):
    found = require(sections, r, "risks", "risk", "WARN")
    if found and not bullets(found):
        r.add("WARN", "risks section has no items")


def check_questions(sections, r):
    found = require(sections, r, "open questions", "question", "WARN")
    if found and not bullets(found):
        r.add("WARN", "open questions has no items")


def check_phrases(lines, sections, r):
    text = "\n".join(lines).lower()
    vague = [p for p in VAGUE if p in text]
    if vague:
        r.add("WARN", f"vague phrase(s) {vague}; replace with a number or a named source")
    else:
        r.add("OK", "no vague phrases")
    flags = [p for p in RED_FLAGS if p in text]
    if flags:
        r.add("WARN", f"red-flag phrase(s) {flags}; see the red flags list in SKILL.md")
    else:
        r.add("OK", "no red-flag phrases")
    hits = [i for i, l in enumerate(lines, 1) if PLACEHOLDER_RE.search(l)]
    if hits:
        r.add("WARN", f"{len(hits)} placeholder line(s) (TBD, TODO, XXX)")
    else:
        r.add("OK", "no placeholders left")


def lint(text, r):
    lines = text.splitlines()
    sections = parse_sections(lines)
    check_title(lines, r)
    check_problem(sections, r)
    check_options(sections, r)
    check_decision(sections, r)
    check_build_buy(sections, r)
    check_sequencing(sections, r)
    check_owners(sections, r)
    check_metrics(sections, r)
    check_non_goals(sections, r)
    check_risks(sections, r)
    check_questions(sections, r)
    check_phrases(lines, sections, r)


def main():
    parser = argparse.ArgumentParser(description="Lint a strategy or RFC (.md).")
    parser.add_argument("path", help="strategy markdown file")
    args = parser.parse_args()
    r = Report()
    try:
        with open(args.path, encoding="utf-8") as fh:
            lint(fh.read(), r)
    except OSError as exc:
        r.add("FAIL", f"could not read strategy: {exc}")
    for status, msg in r.rows:
        print(f"{status:<5} {msg}")
    ok = sum(1 for s, _ in r.rows if s == "OK")
    warn = sum(1 for s, _ in r.rows if s == "WARN")
    fail = sum(1 for s, _ in r.rows if s == "FAIL")
    print(f"\nScore: {r.score()}/100  (OK {ok}, WARN {warn}, FAIL {fail})")


if __name__ == "__main__":
    main()

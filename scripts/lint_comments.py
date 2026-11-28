#!/usr/bin/env python3
"""Deterministic linter for linkedin-comment-engine 6-option comment outputs.

Validates raw copy-paste LinkedIn comment sets against strict formatting,
post-type sentence and celebratory word caps, first-person claim cap, banned
phrases and inflected stems (openers, AI filler, empty praise, pitching, and
optional user-profile banned terms), Markdown/HTML-entity leakage, prose and
Unicode dashes, archetype labels, emoji placement, duplicate lines, and unified
LOWERCASE_TOOLS / AI capitalization.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

MAX_WORDS_CELEBRATORY = 12
MAX_FIRST_PERSON_COMMENTS = 1

# Exact banned phrases matched against normalized lowercase text (curly
# apostrophes -> straight apostrophe, repeated whitespace -> single space).
BANNED_PHRASES: List[str] = [
    # Hard-banned generic openers and cliches
    "great post",
    "so true",
    "totally agree",
    "insightful",
    "valuable",
    "kudos",
    "spot on",
    "absolutely",
    "thanks for sharing",
    # Hollow AI filler words and tell phrases (non-inflected exact terms)
    "groundbreaking",
    "tapestry",
    "moreover",
    "furthermore",
    "whereas",
    "as someone who",
    # Empty praise wrappers
    "couldn't agree more",
    "well said",
    "100% this",
    "gold right here",
    "needed to hear this today",
    # Pitching and self-promotion
    "dm me",
    "book a call",
    "check out my",
    "link in bio",
    "link in comments",
    "hire me",
    "my agency",
    "we help companies",
    "happy to help you build this",
    "send me a message",
]

# Inflected stem and multi-variant banned patterns matched against normalized
# lowercase text.
BANNED_STEM_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("love this (inflected)", re.compile(r"(?<!\w)lov(?:e|ed|es|ing)\s+this(?!\w)")),
    ("this resonates (inflected)", re.compile(r"(?<!\w)this\s+resonate(?:s|d)?(?!\w)")),
    ("thought-provoking", re.compile(r"(?<!\w)thought[\s-]+provoking(?!\w)")),
    ("transformative", re.compile(r"(?<!\w)transformative(?:ly)?(?!\w)")),
    (
        "in today's world",
        re.compile(
            r"(?<!\w)in\s+today's\s+(?:world|landscape|era|fast[\s-]+paced\s+world|digital\s+(?:world|age|era))(?!\w)"
        ),
    ),
    ("delve (inflected)", re.compile(r"(?<!\w)delv(?:e|es|ed|ing)(?!\w)")),
    ("leverage (inflected)", re.compile(r"(?<!\w)leverag(?:e|es|ed|ing)(?!\w)")),
    ("synergy (inflected)", re.compile(r"(?<!\w)synerg(?:y|ies|istic)(?!\w)")),
    ("game changer", re.compile(r"(?<!\w)game[\s-]+changer(?:s)?(?!\w)")),
    ("unlock (inflected)", re.compile(r"(?<!\w)unlock(?:s|ed|ing)?(?!\w)")),
    ("elevate (inflected)", re.compile(r"(?<!\w)elevat(?:e|es|ed|ing)(?!\w)")),
    ("empower (inflected)", re.compile(r"(?<!\w)empower(?:s|ed|ing)?(?!\w)")),
    ("seamless (inflected)", re.compile(r"(?<!\w)seamless(?:ly)?(?!\w)")),
    ("robust (inflected)", re.compile(r"(?<!\w)robust(?:ly|ness)?(?!\w)")),
    ("cutting edge", re.compile(r"(?<!\w)cutting[\s-]+edge(?!\w)")),
    ("landscape (inflected)", re.compile(r"(?<!\w)landscapes?(?!\w)")),
    ("crucial (inflected)", re.compile(r"(?<!\w)crucial(?:ly)?(?!\w)")),
    ("it is worth noting", re.compile(r"(?<!\w)it(?:'s| is)\s+worth\s+noting(?!\w)")),
    ("i am excited to share", re.compile(r"(?<!\w)i(?:'m| am)\s+excited\s+to\s+share(?!\w)")),
    ("let's dive in", re.compile(r"(?<!\w)let'?s\s+dive\s+in(?!\w)")),
]

# First-person pronoun matcher: case-sensitive for I/I've/I'm, case-insensitive
# for my/we/we've/our (Hard Rule 9: at most 1 of 6 comments may use first-person).
FIRST_PERSON_RE = re.compile(r"\b(?:I(?:'ve|'m)?|(?i:my|we(?:'ve)?|our))\b")

ARCHETYPE_LABEL_PATTERNS = [
    re.compile(
        r"^\s*[\[\(]?\s*(light\s+humor|humor|respectful\s+contrarian|contrarian|"
        r"specific\s+pointed\s+question|pointed\s+question|question|"
        r"additive\s+detail|additive|1-sentence\s+micro-story|micro-story|story|"
        r"specific\s+commendation|commendation|celebratory|option\s*\d+|angle\s*\d+)"
        r"\s*[\]\)]?\s*[:\-]",
        re.IGNORECASE,
    ),
    re.compile(r"^\s*\[[^\]]{2,40}\]\s*"),
]

# Unified suite-wide list of standard tech tools and platforms kept lowercase.
# Third-party author company/product names not in this list keep natural casing.
LOWERCASE_TOOLS: Tuple[str, ...] = (
    "n8n",
    "claude",
    "gemini",
    "chatgpt",
    "openclaw",
    "hermes",
    "python",
    "github",
    "mcp",
    "docker",
    "slack",
    "notion",
    "cursor",
    "langchain",
    "make",
    "zapier",
    "openai",
    "anthropic",
    "linkedin",
    "reddit",
    "shopify",
    "stripe",
    "woocommerce",
    "terraform",
)

# Grapheme-aware emoji cluster regex (handles variation selectors, skin tones, and ZWJ).
_BASE_EMOJI = (
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]"
)
_EMOJI_MOD = r"[\uFE0E\uFE0F\U0001F3FB-\U0001F3FF]*"
EMOJI_RE = re.compile(
    rf"{_BASE_EMOJI}{_EMOJI_MOD}(?:\u200D{_BASE_EMOJI}{_EMOJI_MOD})*",
    flags=re.UNICODE,
)

UNICODE_DASHES: Tuple[Tuple[str, str], ...] = (
    ("\u2013", "en dash (U+2013)"),
    ("\u2014", "em dash (U+2014)"),
    ("\u2015", "horizontal bar (U+2015)"),
    ("\u2212", "minus sign (U+2212)"),
)

HTML_ENTITY_RE = re.compile(r"&(?:[a-zA-Z]{2,12}|#\d{2,6}|#x[0-9a-fA-F]{2,6});")

MARKDOWN_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Markdown bold (**)", re.compile(r"\*\*[^*]+\*\*|\*\*")),
    ("Markdown underline (__)", re.compile(r"__[^_]+__|__")),
    ("Markdown italic (*text*)", re.compile(r"(?<!\w)\*[^*\s][^*]*\*(?!\w)")),
    ("Markdown italic (_text_)", re.compile(r"(?<!\w)_[^_\s][^_]*_(?!\w)")),
    ("Markdown backtick (`)", re.compile(r"`")),
    ("Markdown heading (#)", re.compile(r"(?:^|\s)#{1,6}\s")),
    ("Markdown link ([text](url))", re.compile(r"\[[^\]]+\]\([^)]+\)")),
]

COMMON_ABBREVS = re.compile(r"\b(?:e\.g|i\.e|vs|mr|mrs|ms|dr|jr|sr|etc|st|inc|ltd)\.", re.IGNORECASE)


def normalize_text(text: str) -> str:
    """Normalize curly apostrophes and collapse repeated whitespace."""
    normalized = text.replace("\u2019", "'").replace("\u2018", "'")
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return normalized


def load_extra_banned_phrases(profile_path: Path) -> List[str]:
    """Load optional user-configured banned phrases from references/user_profile.md."""
    if not profile_path.is_file():
        return []
    content = profile_path.read_text(encoding="utf-8")
    match = re.search(
        r"^##\s+Extra Banned Phrases or Topics\s*$([\s\S]*?)(?:^##\s+|\Z)",
        content,
        flags=re.MULTILINE,
    )
    if not match:
        return []
    section = match.group(1).strip()
    if not section or "{{" in section:
        return []
    if section.lower() in {"none", "none (use defaults)", "use defaults", "n/a"}:
        return []

    phrases: List[str] = []
    for raw_line in section.splitlines():
        cleaned_line = re.sub(r"^\s*[-*]\s*", "", raw_line).strip()
        if not cleaned_line or "{{" in cleaned_line:
            continue
        for token in re.split(r"[,;]+", cleaned_line):
            phrase = normalize_text(token).strip("`\"' ").lower()
            if phrase and phrase not in {"none", "none (use defaults)", "use defaults", "n/a"}:
                phrases.append(phrase)
    return phrases


def count_words(text: str) -> int:
    """Count words after stripping emojis."""
    cleaned = EMOJI_RE.sub("", text).strip()
    if not cleaned:
        return 0
    return len(cleaned.split())


def count_sentences(text: str) -> int:
    """Count sentences conservatively, ignoring decimals, URLs, and common abbreviations."""
    cleaned = text.strip()
    if not cleaned:
        return 0
    cleaned = EMOJI_RE.sub("", cleaned).strip()
    cleaned = re.sub(r"https?://\S+", "URL", cleaned)
    cleaned = re.sub(r"\b\d+\.\d+\b", "NUM", cleaned)
    cleaned = re.sub(r"\b[a-zA-Z0-9_-]+\.(?:com|io|ai|org|net|dev|py|md|json|csv)\b", "DOMAIN", cleaned)
    cleaned = COMMON_ABBREVS.sub("ABBR", cleaned)
    parts = [p.strip() for p in re.split(r"[.!?]+", cleaned) if p.strip()]
    return max(1, len(parts))


def _is_sentence_initial(text: str, start_idx: int) -> bool:
    """Return True if start_idx is at the beginning of a sentence."""
    prefix = text[:start_idx].rstrip()
    if not prefix:
        return True
    return prefix[-1] in ".!?"


def lint_output(
    raw_text: str,
    post_type: str,
    extra_banned: Optional[List[str]] = None,
) -> Dict[str, object]:
    """Validate raw comment output and return a structured report."""
    errors: List[str] = []
    lines = raw_text.splitlines()

    if not lines:
        return {"passed": False, "post_type": post_type, "errors": ["Input is empty."]}

    if lines[0].strip() == "" or lines[-1].strip() == "":
        errors.append("Output must have nothing before '1.' and nothing after '6.' (remove leading/trailing blank lines).")

    non_empty_lines = [line for line in lines if line.strip() != ""]
    if len(lines) != 6 or len(non_empty_lines) != 6:
        errors.append(
            f"Expected exactly 6 non-empty lines ('1.' through '6.') with no intro, outro, or blank lines; found {len(lines)} total lines ({len(non_empty_lines)} non-empty)."
        )

    all_banned_phrases = list(BANNED_PHRASES)
    if extra_banned:
        for phrase in extra_banned:
            if phrase not in all_banned_phrases:
                all_banned_phrases.append(phrase)

    max_sentences = 1 if post_type == "celebratory" else 3
    seen_bodies: Set[str] = set()
    first_person_lines: List[int] = []

    for idx, line in enumerate(lines, start=1):
        if idx > 6:
            errors.append(f"Extra content after line 6: {line!r}")
            continue

        expected_prefix = f"{idx}. "
        if not line.startswith(expected_prefix):
            errors.append(f"Line {idx} must start with {expected_prefix!r}; got {line[:24]!r}.")
            continue

        body = line[len(expected_prefix):].strip()
        if not body:
            errors.append(f"Comment {idx} is empty.")
            continue

        normalized_body = normalize_text(body)
        lower_body = normalized_body.lower()

        # 0. Duplicate check
        if lower_body in seen_bodies:
            errors.append(f"Comment {idx} duplicates an earlier comment.")
        seen_bodies.add(lower_body)

        # 0b. Track first-person pronoun usage (Hard Rule 9)
        if FIRST_PERSON_RE.search(normalized_body):
            first_person_lines.append(idx)

        # 1. Archetype label check
        for pat in ARCHETYPE_LABEL_PATTERNS:
            if pat.search(normalized_body):
                errors.append(f"Comment {idx} contains a forbidden archetype or bracket label.")
                break

        # 2. Sentence count cap (and celebratory word cap)
        sentence_count = count_sentences(normalized_body)
        if sentence_count > max_sentences:
            errors.append(
                f"Comment {idx} has {sentence_count} sentences (max {max_sentences} for post type '{post_type}')."
            )

        if post_type == "celebratory":
            word_count = count_words(normalized_body)
            if word_count > MAX_WORDS_CELEBRATORY:
                errors.append(
                    f"Comment {idx} has {word_count} words (max {MAX_WORDS_CELEBRATORY} words for post type 'celebratory')."
                )

        # 3. Banned phrases and inflected stems (evaluated on normalized text)
        for phrase in all_banned_phrases:
            if re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", lower_body):
                errors.append(f"Comment {idx} contains banned phrase: '{phrase}'.")

        for label, pat in BANNED_STEM_PATTERNS:
            if pat.search(lower_body):
                errors.append(f"Comment {idx} contains banned phrase/stem: '{label}'.")

        # 4. Markdown and raw HTML entity leakage
        for label, pat in MARKDOWN_PATTERNS:
            if pat.search(body):
                errors.append(f"Comment {idx} contains {label}.")

        html_match = HTML_ENTITY_RE.search(body)
        if html_match:
            errors.append(f"Comment {idx} contains a raw HTML entity: '{html_match.group(0)}'.")

        # 5. Prose and Unicode dashes
        for dash_char, dash_label in UNICODE_DASHES:
            if dash_char in body:
                errors.append(f"Comment {idx} contains a forbidden {dash_label}.")
        if "--" in body:
            errors.append(f"Comment {idx} contains a double hyphen ('--').")
        if re.search(r"\s-\s", body):
            errors.append(f"Comment {idx} contains a spaced hyphen (' - ') used as a prose dash.")

        # 6. Emoji rules (no opening emoji, max 1 emoji total, closing only)
        emoji_matches = list(EMOJI_RE.finditer(body))
        if emoji_matches:
            if emoji_matches[0].start() == 0:
                errors.append(f"Comment {idx} starts with an opening emoji (forbidden).")
            if len(emoji_matches) > 1:
                errors.append(f"Comment {idx} has {len(emoji_matches)} emojis (max 1 closing emoji allowed).")
            last_emoji = emoji_matches[-1]
            trailing_after_emoji = body[last_emoji.end():].strip()
            if trailing_after_emoji:
                errors.append(f"Comment {idx} has an emoji before the end of the comment (closing emoji only).")

        # 7. Capitalization rules: uppercase AI, lowercase unified LOWERCASE_TOOLS
        if re.search(r"\b(?:ai|Ai|aI)\b", normalized_body):
            errors.append(f"Comment {idx} must write 'AI' in uppercase.")

        for term in LOWERCASE_TOOLS:
            for match in re.finditer(rf"\b{re.escape(term)}\b", normalized_body, flags=re.IGNORECASE):
                matched_text = match.group(0)
                if matched_text == term:
                    continue
                if term == "make" and _is_sentence_initial(normalized_body, match.start()):
                    after_match = normalized_body[match.end():]
                    if not after_match.lower().startswith(".com"):
                        continue
                errors.append(
                    f"Comment {idx} must write '{term}' in lowercase (found '{matched_text}')."
                )

    # 8. First-person pronoun cap across the 6-comment block (Hard Rule 9)
    if len(first_person_lines) > MAX_FIRST_PERSON_COMMENTS:
        line_list = ", ".join(str(n) for n in first_person_lines)
        errors.append(
            f"Too many comments use first-person pronouns ({len(first_person_lines)} lines: {line_list}; max {MAX_FIRST_PERSON_COMMENTS} allowed per 6-comment block)."
        )

    return {
        "passed": len(errors) == 0,
        "post_type": post_type,
        "line_count": len(lines),
        "errors": errors,
    }


def parse_args(argv: List[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        prog="lint_comments.py",
        description="Validate linkedin-comment-engine 6-option comment output against all formatting, length, first-person cap, ban, emoji, HTML entity, duplicate, and capitalization rules.",
    )
    parser.add_argument(
        "--post-type",
        required=True,
        choices=["celebratory", "opinion", "question", "story"],
        help="Classified LinkedIn post type controlling sentence and celebratory word caps.",
    )
    parser.add_argument(
        "--profile",
        type=Path,
        default=None,
        help="Optional path to references/user_profile.md to enforce user-configured extra banned phrases.",
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        help="Path to a plain-text file containing the 6 numbered comments. Reads from stdin if omitted.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit validation report as JSON.",
    )
    return parser.parse_args(argv)


def main(argv: List[str] | None = None) -> int:
    """CLI entrypoint."""
    args = parse_args(argv)
    if args.input_file:
        path = Path(args.input_file)
        if not path.is_file():
            print(f"Error: file not found: {args.input_file}", file=sys.stderr)
            return 2
        raw_text = path.read_text(encoding="utf-8")
    else:
        raw_text = sys.stdin.read()

    extra_banned = load_extra_banned_phrases(args.profile) if args.profile else []
    report = lint_output(raw_text, args.post_type, extra_banned=extra_banned)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        if report["passed"]:
            print(f"PASS: 6 {args.post_type} comments passed all lint checks.")
        else:
            print(f"FAIL: {len(report['errors'])} issue(s) found for post type '{args.post_type}':")
            for err in report["errors"]:
                print(f"- {err}")

    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

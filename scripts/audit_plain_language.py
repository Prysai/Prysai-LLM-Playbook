"""Inventory governed Reader prose and flag passages for editorial review.

Signals are triage hints, not errors, AI-authorship probabilities, fluency
scores, or evidence that a translation has been reviewed. This command never
rewrites a document. Code, quoted examples, metadata, and link destinations
are excluded from prose signals.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import re


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("en", "zh", "es", "ja", "ko", "de", "zh-tw", "fr")
PREAMBLES = {
    "en": r"\b(?:it is important to|it is worth noting that|in today's (?:world|landscape)|let's delve)\b",
    "zh": r"(?:值得注意的是|需要指出的是|不难发现|在当今.{0,12}时代)",
    "zh-tw": r"(?:值得注意的是|需要指出的是|不難發現|在當今.{0,12}時代)",
    "es": r"\b(?:cabe destacar que|es importante (?:destacar|señalar) que|en el mundo actual)\b",
    "fr": r"\b(?:il (?:est important|convient) de (?:noter|souligner) que|dans le monde actuel)\b",
    "de": r"\b(?:es ist wichtig (?:zu beachten|hervorzuheben)|in der heutigen (?:Welt|Zeit))\b",
    "ja": r"(?:注目すべき点は|言うまでもなく|現代の.{0,12}において)",
    "ko": r"(?:주목할 만한 점은|말할 필요도 없이|오늘날의.{0,12}시대)",
}
ENGLISH_PROSE = re.compile(r"\b(?:This (?:chapter|route|exercise) (?:is|will)|You (?:should|must|do not need to)|The goal of this)\b")


def reader_paths(root: Path) -> dict[str, set[str]]:
    text = (root / "site/locale-manifest.js").read_text(encoding="utf-8")
    marker = "window.CODEX_LOCALE_MANIFEST = "
    data = json.loads(text.split(marker, 1)[1].strip().removesuffix(";"))
    paths = {locale: set() for locale in LOCALES}
    for content in data["contents"].values():
        for locale, record in content["locales"].items():
            if locale not in paths:
                raise ValueError(f"unknown locale: {locale}")
            if not record["exists"]:
                continue
            path = record["path"]
            if (not isinstance(path, str) or not path or PurePosixPath(path).is_absolute()
                    or any(part in {"", ".", ".."} for part in path.split("/"))
                    or any(char in path for char in "\\:?#%")):
                raise ValueError("unsafe Reader path")
            if not (root / path).is_file():
                raise ValueError(f"manifest document missing: {path}")
            paths[locale].add(path)
    if not all(paths.values()):
        raise ValueError("one or more locales have no Reader documents")
    return paths


def prose_blocks(text: str) -> list[tuple[int, str]]:
    """Keep paragraph context and original line numbers, without code/examples."""
    result = []
    paragraph: list[str] = []
    first = 0
    fence = None
    metadata = False
    comment = False
    seen_content = False

    def flush() -> None:
        if paragraph:
            result.append((first, " ".join(paragraph)))
            paragraph.clear()

    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if metadata:
            if stripped in {"---", "..."}:
                metadata = False
            continue
        if comment or "<!--" in line:
            flush()
            comment = "-->" not in line
            continue
        if not seen_content and stripped.startswith("#"):
            continue
        if not seen_content and not stripped:
            continue
        if (not seen_content and stripped == "---" and number < len(lines)
                and re.match(r"^[A-Za-z_][\w-]*:\s", lines[number])):
            metadata = True
            seen_content = True
            continue
        if stripped in {"---", "***", "___"}:
            flush()
            continue
        seen_content = True
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_match:
            flush()
            token = fence_match.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence or not stripped or line.startswith(("    ", "\t")) or stripped.startswith((">", "|", "#", "<")):
            flush()
            continue
        item = re.match(r"^\s{0,3}(?:[-+*]|\d+[.)])\s+(.*)", line)
        if item:
            flush()
        clean = re.sub(r"`+[^`]*`+", "", item.group(1) if item else line)
        clean = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", clean)
        clean = re.sub(r"https?://\S+", "", clean).strip()
        if not paragraph:
            first = number
        paragraph.append(clean)
    flush()
    return result


def audit(root: Path) -> dict:
    paths = reader_paths(root)
    findings = []
    blocks_by_locale = Counter()
    for locale, files in paths.items():
        preamble = re.compile(PREAMBLES[locale], re.IGNORECASE)
        for path in sorted(files):
            blocks = prose_blocks((root / path).read_text(encoding="utf-8"))
            blocks_by_locale[locale] += len(blocks)
            for line, text in blocks:
                signals = []
                if preamble.search(text):
                    signals.append(("stock-preamble", "Check whether the introduction adds information; keep useful emphasis."))
                threshold = 320 if locale in {"zh", "zh-tw", "ja"} else 800
                if len(text) > threshold:
                    signals.append(("dense-paragraph", "Inspect actor, action, and conditions; length alone does not justify a rewrite."))
                if locale != "en" and ENGLISH_PROSE.search(text):
                    signals.append(("possible-english-residue", "Check for an intended quotation, title, or English fallback before changing it."))
                for rule, reason in signals:
                    findings.append({"locale": locale, "path": path, "line": line,
                                     "rule": rule, "excerpt": text[:240], "reason": reason})
    return {
        "schema_version": 1,
        "scope": "all existing Reader Markdown paths declared by the locale manifest, deduplicated per locale",
        "evidence_boundary": "heuristic triage only; not AI detection, factual verification, native-language review, or a quality score",
        "summary": {locale: {"documents": len(paths[locale]), "prose_blocks": blocks_by_locale[locale],
                             "signals": sum(row["locale"] == locale for row in findings)} for locale in LOCALES},
        "unique_documents": len(set().union(*paths.values())),
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit complete findings with source paths and lines")
    args = parser.parse_args()
    try:
        result = audit(ROOT)
    except (OSError, UnicodeError, IndexError, KeyError, TypeError, ValueError) as exc:
        print(f"PLAIN_LANGUAGE_AUDIT_FAILED: {type(exc).__name__}: {exc}")
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"PLAIN_LANGUAGE_AUDIT documents={result['unique_documents']} signals={len(result['findings'])}")
        for locale, summary in result["summary"].items():
            print(f"{locale}: documents={summary['documents']} prose_blocks={summary['prose_blocks']} signals={summary['signals']}")
        print(result["evidence_boundary"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Check that prose triage excludes examples and fails on broken inventories."""

from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from audit_plain_language import LOCALES, audit, prose_blocks, reader_paths


def main() -> int:
    text = """---
note: It is worth noting that metadata is not prose.
---
<!-- It is worth noting that identity comments stay out. -->
# It is worth noting that a heading is not a paragraph.
> It is worth noting that quoted teaching examples stay out.

```text
It is worth noting that code stays out.
```

    It is worth noting that indented examples stay out.

Read `It is worth noting that` and [the page](https://example.test/it-is-important-to).

It is worth noting that this is the only prose signal.
"""
    blocks = prose_blocks(text)
    assert len(blocks) == 2
    assert blocks[-1] == (16, "It is worth noting that this is the only prose signal.")
    assert "https://" not in blocks[0][1] and "worth noting" not in blocks[0][1]
    assert prose_blocks("~~~md\nIt is worth noting that fenced Markdown is an example.\n~~~") == []
    front_matter = "<!-- content_id: fictional -->\n\n---\ntitle: " + "x" * 1000 + "\n---\n\nActual prose."
    assert prose_blocks(front_matter) == [(7, "Actual prose.")], "identity-prefixed front matter leaked into prose"
    after_title = "<!-- content_id: fictional -->\n\n# Lab title\n\n---\nid: fixture\ngoal: " + "x" * 1000 + "\n---\n\nActual prose."
    assert prose_blocks(after_title) == [(10, "Actual prose.")], "lab contract below its title leaked into prose"
    assert prose_blocks("# Title\n\n---\n\nActual prose.") == [(5, "Actual prose.")], "a thematic break hid real prose"
    items = "\n".join("- " + "a" * 300 for _ in range(4))
    assert len(prose_blocks(items)) == 4, "distinct list items were merged into a fake dense paragraph"
    assert prose_blocks("1. First line\n   continuation\n2. Second item") == [(1, "First line continuation"), (3, "Second item")]

    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        (root / "site").mkdir()
        (root / "book").mkdir()
        records = {}
        for locale in LOCALES:
            path = f"book/{locale}.md"
            (root / path).write_text(text if locale == "en" else "Une phrase courte.", encoding="utf-8")
            records[locale] = {"exists": True, "path": path}
        manifest_path = root / "site/locale-manifest.js"

        def write_manifest() -> None:
            data = {"contents": {"fixture": {"locales": records}, "alias": {"locales": records}}}
            manifest_path.write_text("window.CODEX_LOCALE_MANIFEST = " + json.dumps(data) + ";\n", encoding="utf-8")

        write_manifest()
        before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        result = audit(root)
        assert result["unique_documents"] == 8, "aliases must not inflate document coverage"
        assert len(result["findings"]) == 1, "code/metadata/example text produced editorial signals"
        assert result["findings"][0]["line"] == 16
        assert all(p.read_bytes() == value for p, value in before.items()), "audit rewrote source material"
        for bad in ("../outside.md", "/outside.md", "book\\outside.md", "book/a.md?x=1"):
            records["en"]["path"] = bad
            write_manifest()
            try:
                reader_paths(root)
            except ValueError:
                pass
            else:
                raise AssertionError(f"unsafe inventory path accepted: {bad}")
        records["en"]["path"] = "book/missing.md"
        write_manifest()
        try:
            reader_paths(root)
        except ValueError:
            pass
        else:
            raise AssertionError("missing Reader source silently accepted")

    print("PLAIN_LANGUAGE_AUDIT_TESTS_OK code-excluded=1 inventory=guarded aliases=deduplicated read-only=1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

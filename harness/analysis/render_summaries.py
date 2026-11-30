"""Render report tables and catalogue cards without changing reported values."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TBD = "TBD — needs verification"
_SOURCE_ID = r"(?:DA|[BEMPSTUW])"
# Evidence-register tags such as "(E)", "(S, E)" and "per B p.6". The canonical JSON keeps
# them; catalogue cards list them once in a footnote instead of inside every cell.
_SOURCE_TAGS = re.compile(
    rf"\s*\({_SOURCE_ID}(?:,\s*{_SOURCE_ID})*\)"
    rf"|,\s*{_SOURCE_ID}(?=\))"
    rf"|(?:\s*,?\s*(?:per|and|see)\s+|\s+)?\b[BPW] pp?\.\s?\d[\d,–-]*\d?")


def strip_sources(text):
    return re.sub(r"\s+([.,;])", r"\1", _SOURCE_TAGS.sub("", text)).strip()


def cell(value, sources=False):
    if value is None:
        return TBD
    if isinstance(value, list) and all(isinstance(v, str) for v in value):
        value = "<br>".join(strip_sources(v) if sources else v for v in value)
    elif sources and isinstance(value, dict) and all(isinstance(v, str) for v in value.values()):
        value = "; ".join(f"{k}: {strip_sources(v)}" for k, v in value.items())
    elif isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False)
    elif sources:
        value = strip_sources(str(value))
    return str(value).replace("|", r"\|").replace("\n", "<br>")

def evidence_table_body(table):
    note = (table.get("notes") or "").strip()
    columns = table["columns"]
    lines = [note, ""] if note else []
    lines += ["| " + " | ".join(map(cell, columns)) + " |", "|" + "|".join("---" for _ in columns) + "|"]
    for row in table["rows"]:
        if len(row) != len(columns):
            raise ValueError(f"Wrong row width: {table['key']}")
        lines.append("| " + " | ".join(map(cell, row)) + " |")
    return "\n".join(lines)

def outputs():
    for folder, kind in [("models", "model"), ("systems", "system"), ("datasets", "dataset")]:
        for path in sorted((ROOT / folder).glob("*.json")):
            record = json.loads(path.read_text(encoding="utf-8"))
            lines = [f"# {record[kind + '_id']}", ""]
            lines += ["| Field | Recorded value |", "|---|---|"]
            lines += [
                f"| {key.replace('_', ' ')} | {cell(value, sources=True)} |"
                for key, value in record.items()
                if key not in {"reference_ground_truth", "provenance"}
            ]
            provenance = record.get("provenance") or []
            footnote = f"Sources: {'; '.join(map(str, provenance))}. " if provenance else ""
            lines += ["", f"<small>{cell(footnote).strip()} Source IDs are listed in the [evidence register](../docs/sources.md). "
                      "Fields marked TBD are unverified and are not inferred from product names or chemistry.</small>"]
            yield path.with_suffix(".md"), "\n".join(lines) + "\n"
    records = json.loads((ROOT / "results/summaries/report-observations.json").read_text(encoding="utf-8"))
    lines = ["# Historical results — preliminary report transcriptions", "", "Generated from `report-observations.json`; no new benchmark runs or raw telemetry are represented. All numerical precision is retained as reported. [Evidence register](../../docs/sources.md).", ""]
    for table in records["tables"]:
        lines += [f"## {table['title']}", "", evidence_table_body(table), ""]
    yield ROOT / "results/summaries/historical-summary.md", "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated files differ; do not write")
    args = parser.parse_args()
    stale = []
    count = 0
    for path, content in outputs():
        count += 1
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(content, encoding="utf-8")
    if stale:
        raise SystemExit("Stale generated files: " + ", ".join(stale))
    print(f"{'Checked' if args.check else 'Rendered'} {count} files.")

if __name__ == "__main__":
    main()

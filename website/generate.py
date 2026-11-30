"""MkDocs hook: validated, allowlisted publication; never execute scientific workloads."""
import html
import json
import re
import shutil
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / ".site-docs"
sys.path.insert(0, str(ROOT / "harness/analysis"))
sys.path.insert(0, str(ROOT / "website"))
from experiment_reports import compact_table, experiment_page, json_artifact, tx2_pass_rates, tx2_process_artifacts
from validate_metadata import main as validate_metadata
from render_summaries import evidence_table_body, outputs
import charts


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def write(path, content):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def table_markup(table, heading_level=2):
    tag = f"h{heading_level}"
    key = html.escape(table["key"], quote=True)
    title = html.escape(table["title"])
    return f'<{tag} id="{key}">{title}</{tag}>\n\n{evidence_table_body(table)}\n\n'


def socall_milestones(records):
    rows = []
    for eid, label, scope in [
        ("SOCALL-004", "Original TX2 baseline", "D1 preloaded, 4 processes / 8 passes"),
        ("SOCALL-011", "First TX2 D5 baseline", "D5 FAST5 through FASTQ, 1 pass"),
        ("SOCALL-019", "Latest D1 result", "D1 preloaded, 3 processes / 15 passes"),
        ("SOCALL-021", "Latest D5 result", "D5 FAST5 through FASTQ, 1 pass"),
    ]:
        stats = tx2_process_artifacts(records[eid], ROOT, "run-stats_")
        rate = mean(tx2_pass_rates(stats))
        rows.append((f"[{label} ({eid})](../experiments/{eid}.md)", f"{rate:,.0f}",
                     f"{rate / 2_048_000:.2%}", f"{rate / 2_560_000:.2%}" if records[eid]["dataset_id"] == "D1" else "—",
                     scope))
    return compact_table(["Experiment", "Samples/s", "4 kHz target", "5 kHz target", "Timed workload"], rows)


def tx2_rate(record):
    return mean(tx2_pass_rates(tx2_process_artifacts(record, ROOT, "run-stats_")))


def tx2_stages(record):
    stats = tx2_process_artifacts(record, ROOT, "run-stats_")
    return {name: sum(s["stage_seconds"][name] for s in stats) for name in stats[0]["stage_seconds"]}


def d5_comparison(records, tables, scoring):
    """Wick-style D5 comparison: every basecaller on the same reads, speed and accuracy side by side.
    Values come from the evidence tables and recorded run artifacts; nothing is typed in by hand."""
    samples = read("datasets/D5.json")["signal_sample_count"]
    walls = [float(row[1]) for row in tables["blitz007"]["rows"] if row[0].isdigit()]
    blitz_power = next(row for row in tables["blitz-power"]["rows"] if row[0].startswith("BLITZ-008"))
    rows = [dict(name="DeepNano-Blitz net64, beam 5", hardware="Ryzen 7 7800X3D CPU, 8 threads", cls="c2",
                 rate=samples / mean(walls), identity=scoring["BLITZ-010"]["median_identity"],
                 mapped=scoring["BLITZ-010"]["mapped_fraction"],
                 power=f"{blitz_power[4].split(' / ')[0]} W CPU package",
                 links="[BLITZ-007](../experiments/BLITZ-007.md) · [BLITZ-008](../experiments/BLITZ-008.md) · [BLITZ-010](../experiments/BLITZ-010.md)"),
            dict(name="SoCall, beam 5", hardware="Apple M2 laptop (accuracy only)", cls="c4", rate=None,
                 identity=scoring["SOCALL-002"]["median_identity"], mapped=scoring["SOCALL-002"]["mapped_fraction"],
                 power=None, links="[SOCALL-002](../experiments/SOCALL-002.md)")]
    for eid, name in [("SOCALL-011", "SoCall, PyTorch FP32, greedy"), ("SOCALL-021", "SoCall, TensorRT FP16, greedy")]:
        power = tx2_process_artifacts(records[eid], ROOT, "power-summary_")[-1]
        accuracy = json_artifact(records[eid], ROOT, "accuracy.json")
        rows.append(dict(name=name, hardware="Jetson TX2 GPU (MAXN)", cls="c1", rate=tx2_rate(records[eid]),
                         identity=accuracy["median_identity"], mapped=accuracy["mapped_fraction"],
                         power=f"{power['avg_VDD_IN_W']:.2f} W TX2 module input",
                         links=f"[{eid}](../experiments/{eid}.md)"))
    write("assets/d5-comparison.svg", charts.speed_and_identity(rows, 2_048_000))
    return compact_table(
        ["Basecaller and model", "Hardware", "Samples/s", "MinION real-time (4 kHz)", "Median read identity", "Reads mapped", "Average power", "Records"],
        [(r["name"], r["hardware"], f"{r['rate']:,.0f}" if r["rate"] else "—",
          f"{r['rate'] / 2_048_000:.1%}" if r["rate"] else "—", f"{r['identity']:.2%}",
          f"{r['mapped']:.2%}", r["power"] or "—", r["links"]) for r in rows])


SOCALL_STEPS = [  # (label, detail, D1 experiment, D5 experiment)
    ("Original pipeline", "PyTorch FP32, Python greedy decode", "SOCALL-004", None),
    ("Vectorized GPU decode", "Exact output, byte-identical FASTQ", "SOCALL-010", "SOCALL-011"),
    ("BatchNorm folded", "PyTorch FP32", "SOCALL-013", "SOCALL-015"),
    ("TensorRT FP32", "Folded model, ONNX export", "SOCALL-018", "SOCALL-020"),
    ("TensorRT FP16", "FP16-enabled engine", "SOCALL-019", "SOCALL-021"),
]
STAGE_GROUPS = [("Inference", "c1", ["inference"]), ("Greedy decode", "c3", ["decode"]),
                ("Read input and normalize", "c2", ["read_io", "normalize"]),
                ("Other", "c4", ["chunk", "h2d", "d2h", "stitch", "write"])]


def socall_path(records):
    """Charts and tables for the SoCall optimization summary, all from TX2 run artifacts."""
    rate = {eid: tx2_rate(records[eid]) for _, _, d1, d5 in SOCALL_STEPS for eid in (d1, d5) if eid}
    link = lambda eid: f"[{rate[eid]:,.0f}](../experiments/{eid}.md)"
    write("assets/socall-optimization-path.svg", charts.optimization_path(
        [(n, d, rate[d1], rate.get(d5)) for n, d, d1, d5 in SOCALL_STEPS], 2_048_000))
    steps = compact_table(
        ["Step", "D1 samples/s", "D1, % of real-time", "D5 samples/s", "D5, % of real-time"],
        [(n, link(d1), f"{rate[d1] / 2_048_000:.1%}", link(d5) if d5 else "—",
          f"{rate[d5] / 2_048_000:.1%}" if d5 else "—") for n, _, d1, d5 in SOCALL_STEPS])
    runs = [("Original pipeline", "SOCALL-004, D1", "SOCALL-004"), ("Vectorized GPU decode", "SOCALL-010, D1", "SOCALL-010"),
            ("TensorRT FP16", "SOCALL-019, D1", "SOCALL-019"), ("TensorRT FP16", "SOCALL-021, D5", "SOCALL-021")]
    shares = {eid: tx2_stages(records[eid]) for _, _, eid in runs}
    write("assets/socall-stage-shares.svg", charts.stage_shares(
        [(n, d, shares[eid]) for n, d, eid in runs], STAGE_GROUPS))
    stage_rows = []
    for label, _, names in STAGE_GROUPS:
        stage_rows.append([label] + [f"{sum(shares[eid].get(s, 0) for s in names) / sum(shares[eid].values()):.1%}"
                                     for _, _, eid in runs])
    stages = compact_table(["Stage"] + [f"[{eid}](../experiments/{eid}.md)" for _, _, eid in runs], stage_rows)
    cpu, gpu = tx2_rate(records["SOCALL-005"]), rate["SOCALL-004"]
    write("assets/socall-gpu-vs-cpu.svg", charts.log_bars(
        "cpu", "SoCall on the Jetson TX2 GPU versus its CPU",
        "Signal samples per second for the original pipeline on the TX2 GPU and on its CPU only.",
        [("TX2 GPU", "SOCALL-004, all 59 D1 reads", gpu, "c1"), ("TX2 CPU only", "SOCALL-005, 5 D1 reads", cpu, "c4")],
        "Signal samples per second"))
    return steps, stages, f"{gpu / cpu:,.0f}"


def chart(table):
    """Accessible standalone SVG; values come exclusively from the transcription."""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 330" role="img" aria-labelledby="title desc">',
             '<title id="title">BLITZ-005 full-command runtime by caller threads</title>',
             '<desc id="desc">Ryzen 7 7800X3D, D4, network 64. Mean and sample SD of three runs per setting. Values are also in the adjacent table.</desc>',
             '<style>:root{color-scheme:light dark;--paper:#fff;--ink:#1c303d;--grid:#d8e2e5;--bar:#116961;--whisker:#132833}'
             '@media(prefers-color-scheme:dark){:root{--paper:#181818;--ink:#d4d4d4;--grid:#343638;--bar:#79bdb0;--whisker:#e5edf0}}'
             '.paper{fill:var(--paper)}.labels{fill:var(--ink)}.grid{stroke:var(--grid)}.bar{fill:var(--bar)}.whisker{stroke:var(--whisker)}</style>',
             '<rect class="paper" width="800" height="330"/>',
             '<g class="labels" font-family="system-ui,sans-serif" font-size="16">']
    for tick in range(0, 21, 5):
        x = 110 + tick * 27
        parts += [f'<path class="grid" d="M{x} 30V260"/>', f'<text x="{x}" y="285" text-anchor="middle">{tick}</text>']
    for i, row in enumerate(table["rows"]):
        mean, sd = map(float, row[1].split(" ± "))
        y = 50 + i * 55
        end, left, right = 110 + mean * 27, 110 + (mean - sd) * 27, 110 + (mean + sd) * 27
        parts += [f'<text x="90" y="{y+21}" text-anchor="end">{row[0]}</text>',
                  f'<rect class="bar" x="110" y="{y}" width="{mean*27}" height="30"/>',
                  f'<path class="whisker" d="M{left} {y+15}H{right} M{left} {y+8}V{y+22} M{right} {y+8}V{y+22}" stroke-width="2"/>',
                  f'<text x="{end+15}" y="{y+21}">{row[1]} s</text>']
    parts += ['<text x="380" y="320" text-anchor="middle">Full-command runtime (seconds; mean ± sample SD)</text>',
              '<text transform="translate(25 165) rotate(-90)" text-anchor="middle">Caller threads</text>', '</g></svg>']
    write("assets/blitz005-runtime.svg", "\n".join(parts))


def on_config(config):
    config.docs_dir = str(OUT)
    validate_metadata()
    for path, content in outputs():
        if path.read_text(encoding="utf-8") != content:
            raise ValueError(f"Stale canonical rendering: {path.relative_to(ROOT)}")
    # Only this exact generated staging directory may be cleared.
    if OUT.exists():
        if OUT.is_symlink() or OUT.resolve() != ROOT.resolve() / ".site-docs":
            raise ValueError("Unsafe staging directory")
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "website/content", OUT)
    # Explicit public allowlist. PDFs, local evidence, weights and source ports never enter it.
    # Internal material (contribution guide, schemas, port notes, the gaps backlog and the
    # report-transcription summary) stays in the repository but is not published.
    paths = []
    for folder in ["datasets", "models", "systems", "configs/experiments", "configs/scenarios", "results", "results/summaries"]:
        paths += [p for p in (ROOT / folder).iterdir() if p.is_file() and p.suffix in {".md", ".json", ".yaml"}
                  and p.name != "historical-summary.md"]
    paths += [ROOT / "docs" / name for name in ["methodology.md", "mlcommons-alignment.md", "sources.md"]]
    paths += list((ROOT / "docs/platforms").glob("*.md"))
    paths += [ROOT / "docs/results/README.md", ROOT / "harness/README.md"]
    # Explicitly reviewed, non-human D5 scoring artifacts; do not publish raw/ broadly.
    paths += [ROOT / "results/raw/brian-7800x3d/blitz/reference-accuracy/BLITZ-010" / name
              for name in ["accuracy.json", "alignments.csv"]]
    for path in paths:
        if path.name == "README.md" and path.parent.name in {"models", "datasets", "systems"}:
            continue
        target = OUT / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
    tables = {t["key"]: t for t in read("results/summaries/report-observations.json")["tables"]}
    studies = read("website/studies.json")
    d5 = read("results/summaries/d5-accuracy-comparison.json")
    scoring = d5["summaries"]
    columns = ["Metric", "Blitz network 64 / beam 5", "SoCall greedy", "SoCall beam 5"]
    metrics = [("reads", "Reads scored", False), ("mapped_reads", "Mapped reads", False),
               ("mapped_fraction", "Mapped reads (%)", True), ("median_identity", "Median mapped-read identity (%)", True),
               ("mean_identity", "Mean mapped-read identity (%)", True), ("pooled_identity", "Pooled identity (%)", True),
               ("substitution_rate", "Substitution rate (%)", True), ("insertion_rate", "Insertion rate (%)", True),
               ("deletion_rate", "Deletion rate (%)", True), ("aligned_base_fraction", "Aligned predicted bases (%)", True),
               ("total_bases", "Predicted bases", False)]
    lines = ["| " + " | ".join(columns) + " |", "|---|---:|---:|---:|"]
    for key, label, pct in metrics:
        values = [f"{100 * scoring[eid][key]:.2f}" if pct else f"{scoring[eid][key]:,}" for eid in ["BLITZ-010", "SOCALL-001", "SOCALL-002"]]
        lines.append("| " + " | ".join([label] + values) + " |")
    summary_table = "\n".join(lines)
    lines = ["| Paired metric | Blitz vs SoCall greedy | Blitz vs SoCall beam 5 |", "|---|---:|---:|"]
    for key, label in [("both_mapped", "Both mapped"), ("blitz_only_mapped", "Only Blitz mapped"),
                       ("socall_only_mapped", "Only SoCall mapped"), ("neither_mapped", "Neither mapped"),
                       ("blitz_higher", "Blitz higher identity, among both mapped"), ("socall_higher", "SoCall higher identity, among both mapped"),
                       ("ties", "Equal identity, among both mapped"), ("median_identity_difference_pp", "Median paired identity difference (Blitz minus SoCall, pp)"),
                       ("mean_identity_difference_pp", "Mean paired identity difference (pp)")]:
        values = [f"{d5['paired'][eid][key]:.2f}" if key.endswith("_pp") else f"{d5['paired'][eid][key]:,}" for eid in ["SOCALL-001", "SOCALL-002"]]
        lines.append("| " + " | ".join([label] + values) + " |")
    records = [read(p.relative_to(ROOT)) for p in sorted((ROOT / "configs/experiments").glob("*.yaml"))]
    records_by_id = {record["experiment_id"]: record for record in records}
    ids = records_by_id.keys()
    latest_d5 = json_artifact(records_by_id["SOCALL-021"], ROOT, "accuracy.json")
    followup = compact_table(
        ["D5 output", "Median mapped-read identity", "Reads mapped"],
        [("[TX2 TensorRT FP16-enabled greedy (SOCALL-021)](../experiments/SOCALL-021.md)",
          f"{latest_d5['median_identity']:.2%}", f"{latest_d5['mapped_fraction']:.2%}")])
    report_path = OUT / "benchmarking/d5-accuracy.md"
    report = report_path.read_text(encoding="utf-8")
    report_path.write_text(report.replace("<!-- d5-accuracy:summary -->", summary_table)
                           .replace("<!-- d5-accuracy:paired -->", "\n".join(lines))
                           .replace("<!-- d5-accuracy:tx2 -->", followup), encoding="utf-8")
    comparison = OUT / "benchmarking/d5-basecaller-comparison.md"
    comparison.write_text(comparison.read_text(encoding="utf-8").replace(
        "<!-- d5-comparison:table -->", d5_comparison(records_by_id, tables, scoring)), encoding="utf-8")
    steps, stages, gpu_ratio = socall_path(records_by_id)
    path_page = OUT / "socall/optimization-path.md"
    path_page.write_text(path_page.read_text(encoding="utf-8").replace("<!-- socall-path:steps -->", steps)
                         .replace("<!-- socall-path:stages -->", stages).replace("<!-- socall-path:gpu-ratio -->", gpu_ratio),
                         encoding="utf-8")
    landing = OUT / "socall/index.md"
    landing.write_text(landing.read_text(encoding="utf-8").replace(
        "<!-- socall:milestones -->", socall_milestones(records_by_id)), encoding="utf-8")
    for path, study in studies.items():
        if set(study["experiments"]) - ids or set(study["tables"]) - tables.keys():
            raise ValueError(f"Invalid study references: {path}")
        report_path = OUT / path
        if not report_path.is_file():
            raise ValueError(f"Missing study: {path}")
        report = report_path.read_text(encoding="utf-8")
        def evidence(match):
            key = match.group(1)
            if key not in study["tables"]:
                raise ValueError(f"Undeclared evidence table {key} in {path}")
            return table_markup(tables[key], heading_level=3)
        report = re.sub(r"<!-- evidence:([a-z0-9-]+) -->", evidence, report)
        report_path.write_text(report, encoding="utf-8")
    # Shared evidence tables specify the exact first-column label for each experiment.
    associations = read("website/experiment-evidence.json")
    reports = read("website/experiment-reports.json")
    if set(associations) - ids or set(reports) != ids:
        raise ValueError("Experiment report metadata does not match the registry")
    registry = []
    for record in records:
        eid = record["experiment_id"]
        related = [(path, study) for path, study in studies.items() if eid in study["experiments"]]
        selectors = associations.get(eid, {})
        if selectors.keys() - tables.keys():
            raise ValueError(f"Unknown evidence table for {eid}")
        system_id, dataset_id = record["system_id"], record["dataset_id"]
        system = read(f"systems/{system_id}.json") if system_id else None
        dataset = read(f"datasets/{dataset_id}.json") if dataset_id else None
        models = {model_id: read(f"models/{model_id}.json") for model_id in record["model_ids"]}
        content = experiment_page(record, reports[eid], system, dataset, models,
                                  selectors, tables, scoring, related, ROOT)
        write(f"experiments/{eid}.md", content)
        searchable = json.dumps([record, system, reports[eid]["title"], [s['title'] for _, s in related]], ensure_ascii=False).lower()
        raw = [ROOT / item["location"] for item in record["artifacts"] if item["location"].startswith("results/raw/")]
        present = sum(path.is_file() for path in raw)
        artifacts = ("raw artifacts in repository" if raw and present == len(raw)
                     else "some raw artifacts missing" if present else "raw artifacts missing")
        registry.append({"id": eid, "tool": record["tool"]["name"], "system": record["system_id"], "dataset": record["dataset_id"], "search": searchable, "command": bool(record["command"]), "artifacts": artifacts})
    controls = '<div id="registry-controls" hidden><div class="filters"><label>Search experiments<input id="query" type="search" placeholder="ID, hardware, model, research question"></label>'
    controls += ''.join(f'<label>{label}<select id="filter-{key}"><option value="">All {label.lower()}</option></select></label>' for key, label in [("tool", "Basecallers"), ("system", "Systems"), ("dataset", "Datasets")])
    controls += '</div><button id="reset-filters" type="button">Reset filters</button><p id="result-count" role="status" aria-live="polite"></p></div>'
    rows = []
    for r in registry:
        attrs = ' '.join(f'data-{key}="{html.escape(r[key], quote=True)}"' for key in ["tool", "system", "dataset", "search"])
        rows.append(f'<tr {attrs}><td><a href="{r["id"]}/">{r["id"]}</a></td><td>{r["tool"]}</td><td>{r["system"]}</td><td>{r["dataset"]}</td><td>{"Report command available" if r["command"] else "Command missing"}; {r["artifacts"]}</td></tr>')
    write("experiments/index.md", "# Experiment registry\n Browse and search our benchmarking experiments by basecaller, hardware, or experiment ID.\n\n" + controls + '<noscript><p>Search requires JavaScript. All records remain available below.</p></noscript><table id="registry"><thead><tr><th>Experiment</th><th>Basecaller</th><th>System</th><th>Dataset</th><th>Evidence completeness</th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table><p id="empty-state" hidden>No experiments match. Clear a filter or try another term.</p>\n')
    write("assets/experiments.json", json.dumps(registry, indent=2, ensure_ascii=False))
    write("models/index.md", (ROOT / "models/README.md").read_text(encoding="utf-8"))
    for folder, kind in [("datasets", "dataset"), ("systems", "system")]:
        lines = [f"# {folder.capitalize()} catalogue", "", "Generated from canonical JSON. Unknown properties remain explicitly unverified.", ""]
        for path in sorted((ROOT / folder).glob("*.json")):
            record = read(path.relative_to(ROOT))
            key = record[kind + "_id"]
            lines.append(f"- [{key}]({key}.md)")
        write(f"{folder}/index.md", "\n".join(lines))
    for path in OUT.rglob("*.md"):
        content = path.read_text(encoding="utf-8")
        for folder in ["models", "datasets", "systems"]:
            content = content.replace(f"{folder}/README.md", f"{folder}/index.md")
        path.write_text(content, encoding="utf-8")
    chart(tables["blitz005"])
    return config

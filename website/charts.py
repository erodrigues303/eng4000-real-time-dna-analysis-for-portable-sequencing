"""Accessible, theme-aware SVG charts for the site. Callers pass measured values only."""
import html
import math

FONT = "system-ui,sans-serif"
STYLE = (
    "<style>:root{color-scheme:light dark;--paper:#fff;--ink:#1c303d;--muted:#5b6b75;--grid:#d8e2e5;"
    "--c1:#116961;--c2:#4a6fa5;--c3:#c25b2a;--c4:#9aa5ab;--target:#b4532a}"
    "@media(prefers-color-scheme:dark){:root{--paper:#181818;--ink:#d4d4d4;--muted:#9aa5ab;--grid:#343638;"
    "--c1:#79bdb0;--c2:#8fb0e0;--c3:#e0915f;--c4:#5f6a70;--target:#e0915f}}"
    ".paper{fill:var(--paper)}.ink{fill:var(--ink)}.muted{fill:var(--muted)}.grid{stroke:var(--grid)}"
    ".c1{fill:var(--c1)}.c2{fill:var(--c2)}.c3{fill:var(--c3)}.c4{fill:var(--c4)}"
    ".target{stroke:var(--target);stroke-dasharray:5 4}.target-label{fill:var(--target)}</style>")


def _open(key, width, height, title, desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="{key}-t {key}-d">',
            f'<title id="{key}-t">{html.escape(title)}</title>', f'<desc id="{key}-d">{html.escape(desc)}</desc>',
            STYLE, f'<rect class="paper" width="{width}" height="{height}"/>',
            f'<g font-family="{FONT}" font-size="14">']


def _close(parts):
    return "\n".join(parts + ["</g></svg>"])


def _label(parts, x, y, name, sub=None):
    parts.append(f'<text class="ink" x="{x}" y="{y}" text-anchor="end" font-weight="600">{html.escape(name)}</text>')
    if sub:
        parts.append(f'<text class="muted" x="{x}" y="{y + 18}" text-anchor="end" font-size="12">{html.escape(sub)}</text>')


def _clear(x, line, width=56):
    """Move a value label past a dashed target line it would otherwise overlap."""
    return line + 6 if line - width < x <= line + 4 else x


def _legend(parts, x, y, items):
    for cls, text in items:
        parts += [f'<rect class="{cls}" x="{x}" y="{y - 11}" width="14" height="14"/>',
                  f'<text class="ink" x="{x + 20}" y="{y}">{html.escape(text)}</text>']
        x += 30 + 7.5 * len(text)


def speed_and_identity(rows, target):
    """Two panels per row: throughput as % of target, and median identity. rate may be None (not timed)."""
    parts = _open("d5c", 860, 40 + 62 * len(rows) + 56,
                  "Basecallers on the same D5 reads: speed and accuracy",
                  f"Left: throughput as a percentage of MinION real-time ({target:,} samples/s at 4 kHz). "
                  "Right: median mapped-read identity against the reference. Values are also in the adjacent table.")
    ax, aw, amax, bx, bw = 250, 300, 250, 610, 180
    bottom = 40 + 62 * len(rows)
    parts += ['<text class="ink" x="250" y="26" font-weight="600">Throughput, % of MinION real-time</text>',
              '<text class="ink" x="610" y="26" font-weight="600">Median read identity</text>']
    for tick in range(0, amax + 1, 50):
        x = ax + tick * aw / amax
        parts += [f'<path class="grid" d="M{x:.0f} 40V{bottom}"/>', f'<text class="muted" x="{x:.0f}" y="{bottom + 18}" text-anchor="middle">{tick}%</text>']
    for tick in range(0, 101, 25):
        x = bx + tick * bw / 100
        parts += [f'<path class="grid" d="M{x:.0f} 40V{bottom}"/>', f'<text class="muted" x="{x:.0f}" y="{bottom + 18}" text-anchor="middle">{tick}%</text>']
    line = ax + 100 * aw / amax
    parts += [f'<path class="target" d="M{line:.0f} 36V{bottom + 4}" stroke-width="2"/>',
              f'<text class="target-label" x="{line + 4:.0f}" y="{bottom + 38}" font-size="12">real-time = 100%</text>']
    for i, r in enumerate(rows):
        y = 52 + i * 62
        _label(parts, 236, y + 14, r["name"], r["hardware"])
        if r["rate"] is None:
            parts.append(f'<text class="muted" x="{ax + 6}" y="{y + 22}">not timed</text>')
        else:
            pct = 100 * r["rate"] / target
            w = min(pct, amax) * aw / amax
            parts += [f'<rect class="{r["cls"]}" x="{ax}" y="{y}" width="{w:.1f}" height="34"/>',
                      f'<text class="ink" x="{_clear(ax + w + 6, line):.1f}" y="{y + 22}">{pct:.1f}%</text>']
        w = r["identity"] * bw
        parts += [f'<rect class="{r["cls"]}" x="{bx}" y="{y}" width="{w:.1f}" height="34"/>',
                  f'<text class="ink" x="{bx + w + 6:.1f}" y="{y + 22}">{100 * r["identity"]:.1f}%</text>']
    return _close(parts)


def optimization_path(steps, target):
    """steps: (name, detail, d1_rate or None, d5_rate or None). Grouped bars in M samples/s."""
    top, row = 60, 66
    bottom = top + row * len(steps)
    parts = _open("opt", 860, bottom + 64, "SoCall throughput on the Jetson TX2 after each optimization",
                  f"Signal samples per second for each step, on D1 (preloaded) and D5 (read from FAST5), "
                  f"against the {target:,} samples/s real-time rate at 4 kHz. Values are also in the adjacent table.")
    ax, aw, amax = 250, 470, 2.5
    _legend(parts, ax, 30, [("c2", "D1, 59 reads preloaded"), ("c1", "D5, 4,467 reads from FAST5")])
    for tick in (0, 0.5, 1.0, 1.5, 2.0, 2.5):
        x = ax + tick * aw / amax
        parts += [f'<path class="grid" d="M{x:.0f} {top - 8}V{bottom}"/>',
                  f'<text class="muted" x="{x:.0f}" y="{bottom + 18}" text-anchor="middle">{tick:g}</text>']
    parts.append(f'<text class="muted" x="{ax + aw / 2:.0f}" y="{bottom + 38}" text-anchor="middle">Million signal samples per second</text>')
    line = ax + target / 1e6 * aw / amax
    parts += [f'<path class="target" d="M{line:.0f} {top - 12}V{bottom + 4}" stroke-width="2"/>',
              f'<text class="target-label" x="{line - 4:.0f}" y="{bottom + 56}" font-size="12" text-anchor="end">real-time at 4 kHz</text>']
    for i, (name, detail, d1, d5) in enumerate(steps):
        y = top + i * row
        _label(parts, 236, y + 18, name, detail)
        for j, (rate, cls) in enumerate(((d1, "c2"), (d5, "c1"))):
            by = y + j * 26
            if rate is None:
                parts.append(f'<text class="muted" x="{ax + 6}" y="{by + 16}" font-size="12">not run</text>')
                continue
            w = rate / 1e6 * aw / amax
            text = f"{rate / 1e6:.2f} M · {100 * rate / target:.0f}%"
            parts.append(f'<rect class="{cls}" x="{ax}" y="{by}" width="{w:.1f}" height="22"/>')
            if w > 130:  # long bars carry their value inside, clear of the target line
                parts.append(f'<text x="{ax + w - 8:.1f}" y="{by + 16}" font-size="13" text-anchor="end" fill="#fff" font-weight="600">{text}</text>')
            else:
                parts.append(f'<text class="ink" x="{ax + w + 6:.1f}" y="{by + 16}" font-size="13">{text}</text>')
    return _close(parts)


def stage_shares(runs, groups):
    """runs: (name, detail, {stage: seconds}); groups: (label, css class, [stage names]). 100% stacked bars."""
    top, row = 60, 56
    bottom = top + row * len(runs)
    parts = _open("stg", 860, bottom + 40, "Where SoCall's time goes on the Jetson TX2",
                  "Share of timed wall time spent in each pipeline stage, before and after the optimizations. "
                  "Values are also in the adjacent table.")
    ax, aw = 250, 560
    _legend(parts, ax, 30, [(cls, label) for label, cls, _ in groups])
    for i, (name, detail, stages) in enumerate(runs):
        y = top + i * row
        _label(parts, 236, y + 16, name, detail)
        total, x = sum(stages.values()), ax
        for label, cls, names in groups:
            share = sum(stages.get(n, 0) for n in names) / total
            w = share * aw
            parts.append(f'<rect class="{cls}" x="{x:.1f}" y="{y}" width="{w:.1f}" height="34"><title>{html.escape(label)}: {share:.1%}</title></rect>')
            if w > 44:
                parts.append(f'<text x="{x + w / 2:.1f}" y="{y + 22}" text-anchor="middle" fill="#fff" font-weight="600">{share:.0%}</text>')
            x += w
    for tick in range(0, 101, 25):
        parts.append(f'<text class="muted" x="{ax + tick * aw / 100:.0f}" y="{bottom + 10}" text-anchor="middle">{tick}%</text>')
    return _close(parts)


def log_bars(key, title, desc, rows, unit):
    """rows: (name, detail, value, css class). Horizontal bars on a log10 axis."""
    top, row = 40, 62
    bottom = top + row * len(rows)
    lo = 10 ** math.floor(math.log10(min(r[2] for r in rows)))
    hi = 10 ** math.ceil(math.log10(max(r[2] for r in rows)))
    span = math.log10(hi / lo)
    parts = _open(key, 860, bottom + 46, title, desc)
    ax, aw = 250, 470
    exp = int(math.log10(lo))
    while 10 ** exp <= hi:
        x = ax + math.log10(10 ** exp / lo) / span * aw
        parts += [f'<path class="grid" d="M{x:.0f} {top - 8}V{bottom}"/>',
                  f'<text class="muted" x="{x:.0f}" y="{bottom + 18}" text-anchor="middle">{10 ** exp:,}</text>']
        exp += 1
    parts.append(f'<text class="muted" x="{ax + aw / 2:.0f}" y="{bottom + 38}" text-anchor="middle">{html.escape(unit)} (log scale)</text>')
    for i, (name, detail, value, cls) in enumerate(rows):
        y = top + i * row
        _label(parts, 236, y + 16, name, detail)
        w = max(math.log10(value / lo) / span * aw, 2)
        parts += [f'<rect class="{cls}" x="{ax}" y="{y}" width="{w:.1f}" height="34"/>',
                  f'<text class="ink" x="{ax + w + 6:.1f}" y="{y + 22}">{value:,.0f}</text>']
    return _close(parts)

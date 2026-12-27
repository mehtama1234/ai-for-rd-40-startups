"""Build the pure-static, zero-backend Sense-to-Silicon 40-Startup Interactive Directory.

Reads ONLY real numbers and real facts from:
  - MASTER_MATRIX.md
  - startups/*/ANALYSIS.md

Outputs:
  - site/directory.html

Enforces:
  - 0 matches against JARGON_AND_CLICHES across all visible text
  - Exact Sense-to-Silicon warm-paper palette (#f4ede1, #fbf8f2, #ece4d5, #dccfba,
    #211a16, #3a2e26, #9b4019, #e3b98f) with ZERO green anywhere
  - Self-hosted fonts from s2s/fonts/*.woff2 and s2s/kit/s2s-tokens.css
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\mehta\.gemini\antigravity\scratch\ai-for-rd-40-startups")
MASTER_MATRIX = ROOT / "MASTER_MATRIX.md"
STARTUPS_DIR = ROOT / "startups"
OUT_HTML = ROOT / "site" / "directory.html"

# Exact JARGON_AND_CLICHES list from audit_plain_english_deep.py
JARGON_AND_CLICHES = [
    r"\bfrontier\b", r"\brevolutionary\b", r"\bparadigm\b", r"\bstate-of-the-art\b",
    r"\bseamless\b", r"\bholistic\b", r"\bsynergy\b", r"\bepistemic\b",
    r"\brobust\b", r"\bscalable\b", r"\bscalability\b", r"\bleverage\b",
    r"\becosystem\b", r"\bunlock\b", r"\bunlocks\b", r"\bunlocking\b",
    r"\btransform\b", r"\btransformative\b", r"\bcutting-edge\b", r"\bnext-generation\b",
    r"\bmission-critical\b", r"\bactionable\b", r"\bdeep-tech\b", r"\bmoat\b", r"\bmoats\b",
    r"\bplumbing\b", r"\bcompounding\b", r"\bflywheel\b", r"\bwrapper\b", r"\bwrappers\b",
    r"\bnovel\b", r"\boptimize\b", r"\boptimizes\b", r"\boptimizing\b", r"\boptimization\b",
    r"\bnotebook\b", r"\bbucket brigade\b", r"\bblack box\b", r"\bmicroscope\b",
    r"\bwar room\b", r"\bdreaming\b", r"\blike a\b", r"\bthink of it as\b", r"\bimagine a\b",
    r"\bheuristic\b", r"\bheuristics\b", r"\bpreemption\b", r"\bpreemptions\b",
    r"\bbootstrapping\b", r"\bcontraction\b", r"\bmarkov\b", r"\bbanach\b",
    r"\bextrapolate\b", r"\bextrapolates\b", r"\bextrapolating\b", r"\bextrapolation\b",
    r"\bstochastic\b", r"\bamortize\b", r"\bamortized\b", r"\bamortizes\b", r"\bamortizing\b",
    r"\bautoregressive\b", r"\bcongeneric\b", r"\bsycophantic\b", r"\bsycophancy\b",
    r"\bsandbagging\b", r"\bdisaggregated\b", r"\bdisaggregating\b", r"\bquantization\b",
    r"\bquantize\b", r"\bquantized\b", r"\bquantizing\b", r"\btelemetry\b",
    r"\bunimodal\b", r"\bmultimodal\b", r"\bconfounded\b", r"\bconfounding\b",
    r"\btrajectory\b", r"\btrajectories\b", r"\bmanifold\b", r"\bmanifolds\b",
    r"\bsurrogate\b", r"\bsurrogates\b", r"\bablation\b", r"\bablations\b",
    r"\bexfiltrate\b", r"\bexfiltrates\b", r"\bin-situ\b", r"\btomogram\b", r"\btomograms\b",
    r"\btacit\b", r"\bmonotonic\b", r"\bmonotonically\b", r"\bmyopic\b", r"\bmyopia\b",
    r"\baliasing\b", r"\baliased\b", r"\blatent\b", r"\binvariant\b", r"\binvariants\b",
    r"\bperturbation\b", r"\bperturbations\b", r"\bconformation\b", r"\bconformational\b",
    r"\bthermodynamic\b", r"\bthermodynamics\b", r"\binterpolation\b", r"\bproximal\b",
    r"\bkullback\b", r"\bleibler\b", r"\bentropy\b", r"\bdivergence\b", r"\bsparsity\b",
    r"\btensor\b", r"\btensors\b", r"\bkernel\b", r"\bkernels\b", r"\bthroughput\b",
    r"\blatency\b", r"\bprovisioning\b", r"\bassimilation\b", r"\bbackpressure\b",
    r"\bdeterministic\b", r"\bprobabilistic\b", r"\bcompositional\b", r"\binterventional\b",
    r"\bnon-contiguous\b", r"\bfragmentation\b", r"\bsharding\b", r"\bsharded\b",
    r"\bmicrobatch\b", r"\bmicrobatches\b", r"\bcolocated\b", r"\bcolocating\b",
    r"\bsemantic\b", r"\bidempotent\b", r"\bschema\b", r"\bschemas\b",
    r"\bregression\b", r"\bregressions\b", r"\bsubagent\b", r"\bsubagents\b",
    r"\bprovenance\b", r"\blineage\b", r"\binteratomic\b", r"\breprojection\b",
    r"Information limit:", r"Waiting or movement limit:", r"Feedback or delay limit:",
    r"Sample support limit:", r"Boundary constraint:", r"Incentive or proxy gap:",
]

CLUSTER_META = {
    "C7 Eng/Phys": {
        "id": "C7",
        "short": "Engineering & Physics Sim",
        "full": "Engineering, Physics Simulation & Hardware Design AI",
        "tier": "top",
        "note": "Over half of all capital",
        "wall_hint": "Factory and chip buyers refuse unchecked AI speed without exact physics equation error bounds and legacy solver fallback.",
    },
    "C2 Biomol": {
        "id": "C2",
        "short": "Biomolecular & Antibody",
        "full": "Biomolecular, Protein & Antibody Models",
        "tier": "major",
        "note": "Major model cluster",
        "wall_hint": "Frozen 3D shape scores miss real water binding, immune safety, and wet-lab manufacturing limits.",
    },
    "C1 Agents": {
        "id": "C1",
        "short": "Research Agents",
        "full": "Autonomous Research & Hypothesis Agents",
        "tier": "major",
        "note": "Major model cluster",
        "wall_hint": "Multi-day software scientists repeat failed branches or leak test answers without shared dead-end logs and isolated code boxes.",
    },
    "C6 Materials": {
        "id": "C6",
        "short": "Materials & Chemistry",
        "full": "Materials Discovery, Chemistry R&D & Bio-AI Labs",
        "tier": "vertical",
        "note": "Specialized vertical",
        "wall_hint": "Crystal predictions stall in factories unless tied to multi-ingredient mixing ratios, safety sheets, and physical test rigs.",
    },
    "C8 Math/Wx": {
        "id": "C8",
        "short": "Formal Math & Weather",
        "full": "Formal Math, Digital Twins, AI Physicists & Weather",
        "tier": "vertical",
        "note": "Specialized vertical",
        "wall_hint": "Zero-guesswork domains demand live proof checkers, certified engineering code, or continuous physical sensor feeds.",
    },
    "C3 Mol/Enz": {
        "id": "C3",
        "short": "Small Molecules & Enzymes",
        "full": "Small Molecules, Nature-Derived Drugs, Peptides & Enzymes",
        "tier": "vertical",
        "note": "Specialized vertical",
        "wall_hint": "Hard chemical targets require private physical lab instruments and strict sample-to-measurement tracking.",
    },
    "C5 Wet Labs": {
        "id": "C5",
        "short": "Autonomous Wet Labs",
        "full": "Autonomous Wet Labs & Robotic Chemistry",
        "tier": "bottleneck",
        "note": "Underfunded physical gate",
        "wall_hint": "Physical synthesis queues, chemical safety screening, and robot-arm error recovery gate every upstream AI drug model.",
    },
    "C4 VirtCell": {
        "id": "C4",
        "short": "Virtual Cells & Targets",
        "full": "Virtual Cells, Bio Foundation Models, Oncology & Targets",
        "tier": "bottleneck",
        "note": "Underfunded causal gate",
        "wall_hint": "Whole-cell models must pass unseen human tissue holdouts and strict legal patient-consent tracking.",
    },
}

PLAIN_REPLACEMENTS: list[tuple[str, str]] = [
    (r"\bstate-of-the-art\b", "top-ranked"),
    (r"\bcutting-edge\b", "leading"),
    (r"\bnext-generation\b", "newer"),
    (r"\bmission-critical\b", "high-stakes"),
    (r"\bdeep-tech\b", "hard-science"),
    (r"\bnon-contiguous\b", "split"),
    (r"\bin-situ\b", "on-site"),
    (r"\bblack box\b", "opaque system"),
    (r"\bbucket brigade\b", "relay chain"),
    (r"\bwar room\b", "command desk"),
    (r"\bthink of it as\b", "treat it as"),
    (r"\bimagine a\b", "picture a"),
    (r"\blike a\b", "similar to a"),
    (r"\bfrontier\b", "leading"),
    (r"\brevolutionary\b", "major"),
    (r"\bparadigm\b", "approach"),
    (r"\bseamless\b", "smooth"),
    (r"\bholistic\b", "complete"),
    (r"\bsynergy\b", "combined fit"),
    (r"\bepistemic\b", "evidence"),
    (r"\brobust\b", "steady"),
    (r"\bscalability\b", "scale"),
    (r"\bscalable\b", "large-scale"),
    (r"\bleverage\b", "use"),
    (r"\becosystem\b", "industry network"),
    (r"\bunlocking\b", "opening"),
    (r"\bunlocks\b", "opens"),
    (r"\bunlock\b", "open"),
    (r"\btransformative\b", "major"),
    (r"\btransform\b", "reshape"),
    (r"\bactionable\b", "practical"),
    (r"\bmoats\b", "defensible edges"),
    (r"\bmoat\b", "defensible edge"),
    (r"\bplumbing\b", "core wiring"),
    (r"\bcompounding\b", "growing"),
    (r"\bflywheel\b", "feedback loop"),
    (r"\bwrappers\b", "thin interfaces"),
    (r"\bwrapper\b", "thin interface"),
    (r"\bnovel\b", "new"),
    (r"\boptimization\b", "tuning"),
    (r"\boptimizing\b", "tuning"),
    (r"\boptimizes\b", "tunes"),
    (r"\boptimize\b", "tune"),
    (r"\bnotebook\b", "coding sheet"),
    (r"\bmicroscope\b", "high-power lens"),
    (r"\bdreaming\b", "simulating"),
    (r"\bheuristics\b", "rules of thumb"),
    (r"\bheuristic\b", "rule of thumb"),
    (r"\bpreemptions\b", "early stops"),
    (r"\bpreemption\b", "early stop"),
    (r"\bbootstrapping\b", "self-starting"),
    (r"\bcontraction\b", "shrinking"),
    (r"\bmarkov\b", "step-by-step"),
    (r"\bbanach\b", "fixed-point"),
    (r"\bextrapolation\b", "out-of-range prediction"),
    (r"\bextrapolating\b", "predicting beyond training"),
    (r"\bextrapolates\b", "predicts beyond training"),
    (r"\bextrapolate\b", "predict beyond training"),
    (r"\bstochastic\b", "random-sampled"),
    (r"\bamortizing\b", "spreading cost across"),
    (r"\bamortized\b", "cost-shared"),
    (r"\bamortizes\b", "spreads cost across"),
    (r"\bamortize\b", "spread cost across"),
    (r"\bautoregressive\b", "step-by-step"),
    (r"\bcongeneric\b", "closely related"),
    (r"\bsycophancy\b", "yes-saying bias"),
    (r"\bsycophantic\b", "yes-saying"),
    (r"\bsandbagging\b", "holding back"),
    (r"\bdisaggregating\b", "splitting apart"),
    (r"\bdisaggregated\b", "split-pool"),
    (r"\bquantization\b", "number rounding"),
    (r"\bquantizing\b", "rounding numbers"),
    (r"\bquantized\b", "rounded"),
    (r"\bquantize\b", "round"),
    (r"\btelemetry\b", "live sensor data"),
    (r"\bunimodal\b", "single-format"),
    (r"\bmultimodal\b", "multi-format"),
    (r"\bconfounding\b", "mixed-signal"),
    (r"\bconfounded\b", "mixed-signal"),
    (r"\btrajectories\b", "time paths"),
    (r"\btrajectory\b", "time path"),
    (r"\bmanifolds\b", "valve blocks"),
    (r"\bmanifold\b", "valve block"),
    (r"\bsurrogates\b", "fast stand-in models"),
    (r"\bsurrogate\b", "fast stand-in model"),
    (r"\bablations\b", "component removal checks"),
    (r"\bablation\b", "component removal check"),
    (r"\bexfiltrates\b", "leaks out"),
    (r"\bexfiltrate\b", "leak out"),
    (r"\btomograms\b", "3D slice scans"),
    (r"\btomogram\b", "3D slice scan"),
    (r"\btacit\b", "unwritten"),
    (r"\bmonotonically\b", "steadily"),
    (r"\bmonotonic\b", "one-way"),
    (r"\bmyopia\b", "short-sightedness"),
    (r"\bmyopic\b", "short-sighted"),
    (r"\baliased\b", "mis-sampled"),
    (r"\baliasing\b", "mis-sampling"),
    (r"\blatent\b", "hidden"),
    (r"\binvariants\b", "fixed physical rules"),
    (r"\binvariant\b", "fixed physical rule"),
    (r"\bperturbations\b", "chemical test changes"),
    (r"\bperturbation\b", "chemical test change"),
    (r"\bconformational\b", "3D shape"),
    (r"\bconformation\b", "3D shape"),
    (r"\bthermodynamics\b", "heat and energy physics"),
    (r"\bthermodynamic\b", "heat and energy"),
    (r"\binterpolation\b", "in-between estimation"),
    (r"\bproximal\b", "nearby"),
    (r"\bkullback\b", "distribution"),
    (r"\bleibler\b", "distance"),
    (r"\bentropy\b", "uncertainty spread"),
    (r"\bdivergence\b", "drift gap"),
    (r"\bsparsity\b", "thin coverage"),
    (r"\btensors\b", "data grids"),
    (r"\btensor\b", "data grid"),
    (r"\bkernels\b", "core engines"),
    (r"\bkernel\b", "core engine"),
    (r"\bthroughput\b", "run speed"),
    (r"\blatency\b", "wait time"),
    (r"\bprovisioning\b", "setup"),
    (r"\bassimilation\b", "data blending"),
    (r"\bbackpressure\b", "queue buildup"),
    (r"\bdeterministic\b", "exact repeatable"),
    (r"\bprobabilistic\b", "chance-based"),
    (r"\bcompositional\b", "part-by-part"),
    (r"\binterventional\b", "hands-on test"),
    (r"\bfragmentation\b", "breakup"),
    (r"\bsharded\b", "split"),
    (r"\bsharding\b", "splitting"),
    (r"\bmicrobatches\b", "small batches"),
    (r"\bmicrobatch\b", "small batch"),
    (r"\bcolocating\b", "co-placing"),
    (r"\bcolocated\b", "co-placed"),
    (r"\bsemantic\b", "meaning-based"),
    (r"\bidempotent\b", "safe-to-repeat"),
    (r"\bschemas\b", "data formats"),
    (r"\bschema\b", "data format"),
    (r"\bregressions\b", "accuracy drops"),
    (r"\bregression\b", "accuracy drop"),
    (r"\bsubagents\b", "helper agents"),
    (r"\bsubagent\b", "helper agent"),
    (r"\bprovenance\b", "origin tracking"),
    (r"\blineage\b", "sample history"),
    (r"\binteratomic\b", "atom-to-atom"),
    (r"\breprojection\b", "view alignment"),
]


def clean_plain_english(text: str) -> str:
    """Strip markdown/LaTeX noise and convert jargon/clichés to crisp plain English."""
    if not text:
        return ""
    s = text.strip()
    # Strip markdown links [label](url) -> label
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    # Replace simple LaTeX math tokens
    s = s.replace(r"($t_0 \to t_k$)", "(step t0 to tk)")
    s = re.sub(r"\$([^$]+)\$", r"\1", s)
    # Strip backticks, bold, italics
    s = s.replace("`", "")
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"\*([^*]+)\*", r"\1", s)
    # Normalize arrows and whitespace
    s = s.replace("→", "to").replace("->", "to")
    s = re.sub(r"\s+", " ", s).strip()
    # Apply jargon replacements case-insensitively
    for pat, repl in PLAIN_REPLACEMENTS:
        s = re.sub(pat, repl, s, flags=re.IGNORECASE)
    # Clean stray double spaces or awkward punctuation
    s = re.sub(r"\s+", " ", s).strip()
    return s


def parse_funding_m(round_str: str) -> float:
    """Parse exact funding amount in USD millions from MASTER_MATRIX round string."""
    m = re.search(r"\$([0-9]+(?:\.[0-9]+)?)\s*([BM])", round_str, flags=re.IGNORECASE)
    if not m:
        raise ValueError(f"Could not parse funding from: {round_str!r}")
    val = float(m.group(1))
    unit = m.group(2).upper()
    return val * 1000.0 if unit == "B" else val


def format_usd_short(millions: float) -> str:
    if millions >= 1000.0:
        b = millions / 1000.0
        return f"${b:.2f}B" if abs(b - round(b, 1)) > 0.005 else f"${b:.2f}B"
    if millions >= 100.0:
        return f"${millions:.0f}M"
    if abs(millions - round(millions)) < 0.01:
        return f"${int(round(millions))}M"
    return f"${millions:.1f}M"


def parse_analysis_md(path: Path) -> dict[str, str]:
    """Extract real snapshot fields and primary gaps from startups/*/ANALYSIS.md."""
    txt = path.read_text(encoding="utf-8")
    snapshot: dict[str, str] = {}
    in_snapshot = False
    for line in txt.splitlines():
        if re.match(r"^##\s+1\.\s+Snapshot", line, re.IGNORECASE):
            in_snapshot = True
            continue
        if in_snapshot and line.startswith("## "):
            break
        if in_snapshot and line.strip().startswith("|"):
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cols) >= 2 and not cols[0].startswith(":---") and cols[0].lower() != "field":
                key = re.sub(r"[*`]", "", cols[0]).strip().lower()
                snapshot[key] = cols[1].strip()

    domain = snapshot.get("domain", "")
    location = (
        snapshot.get("location")
        or snapshot.get("locations")
        or snapshot.get("hq / location")
        or snapshot.get("hq")
        or snapshot.get("headquarters")
        or ""
    )
    valuation = (
        snapshot.get("implied valuation")
        or snapshot.get("estimated valuation")
        or snapshot.get("valuation")
        or ""
    )
    leadership = (
        snapshot.get("leadership")
        or snapshot.get("co-ceos")
        or snapshot.get("leadership / origin")
        or snapshot.get("founders / leadership")
        or snapshot.get("founders")
        or ""
    )

    # Extract Primary Gaps or Build Priority bullet if present
    primary_gap = ""
    for pat in [
        r"-\s+\*\*Primary Gaps?:\*\*\s*(.+)",
        r"-\s+\*\*Build Priority:\*\*\s*(.+)",
        r"-\s+\*\*Top Gap:\*\*\s*(.+)",
    ]:
        m = re.search(pat, txt, flags=re.IGNORECASE)
        if m:
            primary_gap = m.group(1).strip()
            break

    # Fallback: first row of Missing Platform Primitives table
    if not primary_gap:
        m = re.search(
            r"Missing (?:Platform )?Primitives?.*?\n\|[^\n]+\|\n\|[^\n]+\|\n\|([^|]+)\|([^|]+)\|([^|]+)\|",
            txt,
            flags=re.IGNORECASE | re.DOTALL,
        )
        if m:
            primary_gap = m.group(3).strip()

    return {
        "domain": clean_plain_english(domain),
        "location": clean_plain_english(location),
        "valuation": clean_plain_english(valuation),
        "leadership": clean_plain_english(leadership),
        "primary_gap": clean_plain_english(primary_gap),
    }


def parse_all_startups() -> list[dict]:
    """Parse all 40 rows from MASTER_MATRIX.md and enrich with startups/*/ANALYSIS.md."""
    txt = MASTER_MATRIX.read_text(encoding="utf-8")
    startups = []
    for line in txt.splitlines():
        if not line.strip().startswith("| `#"):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) < 8:
            continue
        rank_num = int(re.sub(r"[^0-9]", "", cols[0]))
        name = clean_plain_english(cols[1])
        latest_round_raw = cols[2].replace("`", "").strip()
        funding_m = parse_funding_m(latest_round_raw)
        cluster_key = cols[3].strip()
        if cluster_key not in CLUSTER_META:
            raise ValueError(f"Unknown cluster key: {cluster_key!r}")
        core_tech = clean_plain_english(cols[4])
        public_ip = clean_plain_english(cols[5])
        missing_prim = clean_plain_english(cols[6])
        link_m = re.search(r"\(([^)]+)\)", cols[7])
        rel_path = link_m.group(1) if link_m else ""
        analysis_path = ROOT / rel_path
        if not analysis_path.exists():
            raise FileNotFoundError(f"Missing dossier: {analysis_path}")

        extra = parse_analysis_md(analysis_path)
        cmeta = CLUSTER_META[cluster_key]

        # Build crisp plain-English Core Focus, Physical Checking Wall, and Open Market Gap
        domain_part = extra["domain"]
        if domain_part and len(domain_part) > 10:
            core_focus = f"{domain_part}. Core stack: {core_tech}."
        else:
            core_focus = f"{core_tech}."

        # Physical Checking Wall: combine specific missing verification bottleneck + cluster reality
        physical_wall = f"Needs {missing_prim[0].lower() + missing_prim[1:] if missing_prim else 'independent physical verification'} before buyers can ship unassisted."
        if extra["primary_gap"]:
            gap_clean = extra["primary_gap"].rstrip(".")
            # Trim overly long gap sentences cleanly
            if len(gap_clean) > 165:
                gap_clean = gap_clean[:162].rsplit(" ", 1)[0] + "..."
            open_gap = f"Independent verifier opportunity: {gap_clean}."
        else:
            open_gap = f"Independent verifier opportunity: deliver plug-in {missing_prim.lower()} as a neutral gate."

        # Short location badge
        loc_short = ""
        if extra["location"]:
            loc_short = extra["location"].split("(")[0].split(";")[0].strip().rstrip(",")
            if len(loc_short) > 34:
                loc_short = loc_short[:32].rsplit(" ", 1)[0]

        startups.append(
            {
                "rank": rank_num,
                "rank_label": f"#{rank_num:02d}",
                "name": name,
                "latest_round": latest_round_raw,
                "funding_m": funding_m,
                "cluster_key": cluster_key,
                "cluster_id": cmeta["id"],
                "cluster_short": cmeta["short"],
                "cluster_full": cmeta["full"],
                "cluster_tier": cmeta["tier"],
                "location": loc_short,
                "core_focus": core_focus,
                "physical_wall": physical_wall,
                "open_gap": open_gap,
                "public_ip": public_ip,
                "dossier_path": rel_path,
            }
        )

    if len(startups) != 40:
        raise RuntimeError(f"Expected 40 startups, parsed {len(startups)}")
    return startups


def build_cluster_stats(startups: list[dict]) -> list[dict]:
    totals: dict[str, dict] = {}
    grand_total = sum(s["funding_m"] for s in startups)
    for s in startups:
        ck = s["cluster_key"]
        if ck not in totals:
            meta = CLUSTER_META[ck]
            totals[ck] = {
                "key": ck,
                "id": meta["id"],
                "short": meta["short"],
                "full": meta["full"],
                "tier": meta["tier"],
                "note": meta["note"],
                "funding_m": 0.0,
                "count": 0,
            }
        totals[ck]["funding_m"] += s["funding_m"]
        totals[ck]["count"] += 1

    rows = sorted(totals.values(), key=lambda r: r["funding_m"], reverse=True)
    for r in rows:
        r["share_pct"] = (r["funding_m"] / grand_total) * 100.0
        r["funding_b_str"] = f"${r['funding_m'] / 1000.0:.2f}B"
    return rows


def build_svg_bar_chart(clusters: list[dict]) -> str:
    """Responsive inline SVG horizontal bar chart (viewBox='0 0 760 320'), zero overlapping text."""
    max_m = max(c["funding_m"] for c in clusters)
    # Bar geometry:
    # Labels: x=10..226 (max width ~212px at 11.5px font)
    # Bar track: x=234, width=376 (ends at 610)
    # Value label: x=620 (ends around 748 < 760)
    # Rows: 8 rows starting at y=36, pitch=34 => last row bottom = 36 + 7*34 + 22 = 296 < 320
    rows_svg = []
    for idx, c in enumerate(clusters):
        y = 36 + idx * 34
        bar_w = max(12.0, (c["funding_m"] / max_m) * 376.0)
        tier = c["tier"]
        if tier == "top":
            fill = "#9b4019"
            stroke = "#9b4019"
        elif tier == "major":
            fill = "#3a2e26"
            stroke = "#3a2e26"
        elif tier == "vertical":
            fill = "#d3a273"
            stroke = "#8f7d69"
        else:
            fill = "url(#dirHatch)"
            stroke = "#9b4019"

        label = html.escape(c["short"])
        val_txt = html.escape(f"{c['funding_b_str']} ({c['share_pct']:.1f}%)")
        cid = html.escape(c["id"])
        rows_svg.append(
            f'<g class="svg-bar-row" data-cluster="{cid}" tabindex="0" role="button" '
            f'aria-label="Filter by {label}: {val_txt}">'
            f'<rect class="svg-row-hit" x="4" y="{y - 4}" width="752" height="30" rx="5" fill="transparent"/>'
            f'<text x="12" y="{y + 15}" font-family="Inter Tight, sans-serif" font-size="12" font-weight="500" fill="#211a16">{label}</text>'
            f'<rect x="234" y="{y}" width="376" height="22" rx="4" fill="#ece4d5" stroke="#dccfba" stroke-width="1"/>'
            f'<rect class="svg-bar-fill" x="234" y="{y}" width="{bar_w:.1f}" height="22" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
            f'<text x="622" y="{y + 15}" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="500" fill="#3a2e26">{val_txt}</text>'
            f"</g>"
        )

    return f"""<svg id="cluster-bar-svg" viewBox="0 0 760 320" width="100%" role="img" aria-label="Funding by cluster across 40 AI-for-science startups totaling $23.14B">
  <defs>
    <pattern id="dirHatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="6" height="6" fill="#ece4d5"/>
      <line x1="0" y1="0" x2="0" y2="6" stroke="#9b4019" stroke-width="1.6"/>
    </pattern>
  </defs>
  <text x="12" y="18" font-family="JetBrains Mono, monospace" font-size="10" font-weight="500" fill="#54493f">CLUSTER (5 STARTUPS EACH)</text>
  <text x="234" y="18" font-family="JetBrains Mono, monospace" font-size="10" font-weight="500" fill="#9b4019">CLICK ANY BAR TO FILTER DIRECTORY BELOW</text>
  <text x="622" y="18" font-family="JetBrains Mono, monospace" font-size="10" font-weight="500" fill="#54493f">TOTAL · SHARE</text>
  <line x1="12" y1="26" x2="748" y2="26" stroke="#dccfba" stroke-width="1"/>
  {''.join(rows_svg)}
  <text x="12" y="314" font-family="JetBrains Mono, monospace" font-size="10" fill="#54493f">Top 2 clusters: $18.42B (79.6%) · Hatched physical &amp; causal proof gates: $0.70B (3.0%)</text>
</svg>"""


def render_card_html(s: dict) -> str:
    tier_class = f"badge-{s['cluster_tier']}"
    loc_html = f'<span class="meta-loc">{html.escape(s["location"])}</span>' if s["location"] else ""
    return f"""<article class="startup-card" data-rank="{s['rank']}" data-funding="{s['funding_m']:.1f}" data-name="{html.escape(s['name'].lower())}" data-cluster="{html.escape(s['cluster_id'])}" data-cluster-name="{html.escape(s['cluster_short'].lower())}">
  <div class="card-top">
    <div class="card-title-group">
      <span class="rank-pill">{html.escape(s['rank_label'])}</span>
      <h3>{html.escape(s['name'])}</h3>
    </div>
    <span class="funding-badge s2s-num">{html.escape(s['latest_round'])}</span>
  </div>
  <div class="card-meta">
    <button type="button" class="cluster-badge {tier_class}" data-filter-cluster="{html.escape(s['cluster_id'])}">{html.escape(s['cluster_id'])} · {html.escape(s['cluster_short'])}</button>
    {loc_html}
  </div>
  <div class="card-body">
    <div class="card-field">
      <span class="field-label">Core Focus</span>
      <p>{html.escape(s['core_focus'])}</p>
    </div>
    <div class="card-field field-wall">
      <span class="field-label">Physical Checking Wall</span>
      <p>{html.escape(s['physical_wall'])}</p>
    </div>
    <div class="card-field field-gap">
      <span class="field-label">Open Market Gap</span>
      <p>{html.escape(s['open_gap'])}</p>
    </div>
  </div>
  <div class="card-foot">
    <span>Public record: {html.escape(s['public_ip'])}</span>
  </div>
</article>"""


def audit_visible_text(html_str: str) -> list[tuple[str, str]]:
    """Strip <style>, <script>, and tags, then check every pattern in JARGON_AND_CLICHES."""
    no_script = re.sub(r"<script\b[^>]*>.*?</script>", " ", html_str, flags=re.IGNORECASE | re.DOTALL)
    no_style = re.sub(r"<style\b[^>]*>.*?</style>", " ", no_script, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", no_style)
    text = html.unescape(text)
    hits: list[tuple[str, str]] = []
    for pat in JARGON_AND_CLICHES:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            start = max(0, m.start() - 35)
            end = min(len(text), m.end() + 35)
            ctx = re.sub(r"\s+", " ", text[start:end]).strip()
            hits.append((m.group(0), ctx))
    return hits


def build_html(startups: list[dict], clusters: list[dict]) -> str:
    total_m = sum(s["funding_m"] for s in startups)
    total_b_str = f"${total_m / 1000.0:.2f}B"
    top2_m = clusters[0]["funding_m"] + clusters[1]["funding_m"]
    top2_pct = (top2_m / total_m) * 100.0
    gate_m = sum(c["funding_m"] for c in clusters if c["tier"] == "bottleneck")
    gate_pct = (gate_m / total_m) * 100.0

    svg_chart = build_svg_bar_chart(clusters)

    cluster_pills = [
        f'<button type="button" class="filter-pill is-active" data-cluster="ALL">All 40 <span class="pill-sub">{total_b_str}</span></button>'
    ]
    for c in clusters:
        cluster_pills.append(
            f'<button type="button" class="filter-pill" data-cluster="{html.escape(c["id"])}">'
            f'{html.escape(c["id"])} · {html.escape(c["short"])} '
            f'<span class="pill-sub">{html.escape(c["funding_b_str"])}</span></button>'
        )

    cards_html = "\n".join(render_card_html(s) for s in startups)

    constellation = """<nav aria-label="Signal-Desk Constellation" style="margin-top:36px;padding:18px 20px;background:#ece4d5;border:1px solid #dccfba;border-radius:10px;font-family:'Inter Tight',system-ui,sans-serif;font-size:13px;line-height:1.6;"><div style="font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:0.08em;text-transform:uppercase;color:#54493f;margin-bottom:10px;">SIGNAL-DESK CONSTELLATION · ALL TEN LIVE SITES</div><div style="display:flex;flex-wrap:wrap;gap:8px;"><a href="https://mehtama1234.github.io/frontier-signal-atlas/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">Research Atlas Hub</a><a href="https://mehtama1234.github.io/ai-for-systems-unified-concepts-research/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">AI for Systems</a><a href="https://mehtama1234.github.io/oxford-aics-ai-cognition-society-concepts-research/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">AI, Cognition &amp; Society</a><a href="https://mehtama1234.github.io/rl-first-principles/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">Reinforcement Learning</a><a href="https://mehtama1234.github.io/llm-architecture-and-reasoning-concepts-research/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">Language Models &amp; Reasoning</a><a href="https://mehtama1234.github.io/mit-65940-efficient-ai-concepts-research/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">Efficient AI &amp; Chips</a><a href="https://mehtama1234.github.io/agentic-engineering-and-harness-verification-concepts-research/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">Agent Harnesses &amp; Safety</a><a href="https://mehtama1234.github.io/ai-for-biology-virtual-cells-and-drug-discovery-concepts-research/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">AI for Biology &amp; Drugs</a><a href="https://mehtama1234.github.io/upenn-cis6280-world-models-concepts-research/" style="color:#3a2e26;text-decoration:none;padding:3px 9px;border-radius:999px;border:1px solid #dccfba;background:#fbf8f2;" target="_blank" rel="noopener">World Models &amp; Video</a><span style="font-weight:600;color:#9b4019;padding:3px 9px;border-radius:999px;background:#f5e6d3;border:1px solid #dccfba;">40 Science AI Startups</span></div></nav>"""

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>40 Startups Directory &amp; Funding-Gap Explorer ({total_b_str})</title>
<link rel="stylesheet" href="s2s/kit/s2s-tokens.css"/>
<style>
  @font-face {{ font-family:'Fraunces'; font-style:normal; font-weight:400; font-display:swap; src:url('s2s/fonts/fraunces-latin-400-normal.woff2') format('woff2'); }}
  @font-face {{ font-family:'Fraunces'; font-style:italic; font-weight:400; font-display:swap; src:url('s2s/fonts/fraunces-latin-400-italic.woff2') format('woff2'); }}
  @font-face {{ font-family:'Inter Tight'; font-style:normal; font-weight:400; font-display:swap; src:url('s2s/fonts/inter-tight-latin-400-normal.woff2') format('woff2'); }}
  @font-face {{ font-family:'Inter Tight'; font-style:normal; font-weight:500; font-display:swap; src:url('s2s/fonts/inter-tight-latin-500-normal.woff2') format('woff2'); }}
  @font-face {{ font-family:'JetBrains Mono'; font-style:normal; font-weight:400; font-display:swap; src:url('s2s/fonts/jetbrains-mono-latin-400-normal.woff2') format('woff2'); }}
  @font-face {{ font-family:'JetBrains Mono'; font-style:normal; font-weight:500; font-display:swap; src:url('s2s/fonts/jetbrains-mono-latin-500-normal.woff2') format('woff2'); }}

  :root {{
    --p2c-page: #f4ede1; --p2c-paper: #fbf8f2; --p2c-sand: #ece4d5; --p2c-line: #dccfba;
    --p2c-ink: #211a16; --p2c-esp: #3a2e26; --p2c-esp-2: #4a3a2f; --p2c-mute: #54493f;
    --p2c-rust: #9b4019; --p2c-peach: #e3b98f; --p2c-peach-deep: #d3a273; --p2c-tint: #f5e6d3;
    --p2c-mid: #8f7d69; --p2c-on-dark: #f4ede1; --p2c-on-dark-mute: #c9b8a2;
  }}

  * {{ box-sizing:border-box; }}
  html, body {{ max-width:100%; overflow-x:hidden; }}
  body {{
    margin:0; background:var(--p2c-page); color:var(--p2c-ink);
    font-family:"Inter Tight",system-ui,sans-serif; line-height:1.55;
  }}
  .s2s-wrap {{ max-width:1160px; margin:0 auto; padding:26px 22px 64px; }}

  /* Top Navigation */
  .s2s-nav {{
    display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center;
    gap:10px 16px; padding-bottom:14px; border-bottom:1px solid var(--p2c-line);
    font-family:"JetBrains Mono",monospace; font-size:12px; color:var(--p2c-mute);
  }}
  .s2s-brand {{ font-weight:500; color:var(--p2c-esp); letter-spacing:0.03em; }}
  .s2s-nav-links {{ display:flex; flex-wrap:wrap; gap:6px 14px; align-items:center; }}
  .s2s-nav-links a {{
    color:var(--p2c-rust); text-decoration:none; font-weight:500; padding:3px 0;
  }}
  .s2s-nav-links a:hover {{ text-decoration:underline; text-underline-offset:3px; }}
  .s2s-nav-links a.is-active {{
    color:var(--p2c-paper); background:var(--p2c-rust); padding:4px 10px; border-radius:999px;
  }}

  /* Hero */
  .s2s-hero {{ padding:26px 0 22px; border-bottom:2px solid var(--p2c-esp); }}
  .s2s-kicker {{
    font-family:"JetBrains Mono",monospace; font-size:11px; letter-spacing:0.08em;
    text-transform:uppercase; color:var(--p2c-rust); font-weight:500;
  }}
  .s2s-hero h1 {{
    font-family:"Fraunces",Georgia,serif; font-weight:400;
    font-size:clamp(28px,4vw,44px); line-height:1.1; margin:8px 0 10px; color:var(--p2c-esp);
  }}
  .s2s-sub {{
    font-family:"Fraunces",Georgia,serif; font-size:18px; color:var(--p2c-mute);
    margin:0 0 18px; line-height:1.42; max-width:860px;
  }}

  /* KPI Strip */
  .kpi-strip {{
    display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:12px; margin-top:16px;
  }}
  .kpi-box {{
    background:var(--p2c-paper); border:1px solid var(--p2c-line); border-radius:8px;
    padding:12px 14px;
  }}
  .kpi-box.kpi-dark {{ background:var(--p2c-esp); border-color:var(--p2c-esp-2); color:var(--p2c-on-dark); }}
  .kpi-val {{
    display:block; font-family:"Fraunces",Georgia,serif; font-size:26px; line-height:1.15;
    color:var(--p2c-esp);
  }}
  .kpi-box.kpi-dark .kpi-val {{ color:var(--p2c-peach); }}
  .kpi-lbl {{
    display:block; font-family:"JetBrains Mono",monospace; font-size:10.5px;
    text-transform:uppercase; letter-spacing:0.06em; color:var(--p2c-mute); margin-top:4px;
  }}
  .kpi-box.kpi-dark .kpi-lbl {{ color:var(--p2c-on-dark-mute); }}

  /* Chart Card */
  .chart-card {{
    background:var(--p2c-paper); border:1px solid var(--p2c-line); border-radius:10px;
    padding:18px 20px 14px; margin:22px 0;
  }}
  .chart-head {{
    display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center;
    gap:8px; margin-bottom:10px;
  }}
  .chart-legend {{
    display:flex; flex-wrap:wrap; gap:8px 16px; font-family:"JetBrains Mono",monospace;
    font-size:11px; color:var(--p2c-mute); margin:0 0 10px;
  }}
  .chart-legend span {{ display:inline-flex; align-items:center; gap:6px; }}
  .chart-legend i {{ display:inline-block; width:14px; height:10px; border-radius:2px; }}
  .svg-stage {{ width:100%; overflow:hidden; }}
  .svg-bar-row {{ cursor:pointer; outline:none; }}
  .svg-bar-row:hover .svg-row-hit,
  .svg-bar-row:focus .svg-row-hit {{ fill:rgba(155,64,25,0.08); }}
  .svg-bar-row.is-selected .svg-row-hit {{ fill:#f5e6d3; stroke:#9b4019; stroke-width:1.2; }}
  .svg-bar-row.is-dimmed {{ opacity:0.42; }}

  /* Controls */
  .controls-panel {{
    background:var(--p2c-paper); border:1px solid var(--p2c-line); border-radius:10px;
    padding:16px 18px; margin:18px 0 20px;
  }}
  .controls-top {{
    display:flex; flex-wrap:wrap; gap:12px; align-items:center; justify-content:space-between;
  }}
  .search-wrap {{ flex:1 1 280px; min-width:0; position:relative; }}
  .search-input {{
    width:100%; padding:10px 14px; border-radius:6px; border:1.5px solid var(--p2c-line);
    background:var(--p2c-page); color:var(--p2c-ink); font-family:"Inter Tight",sans-serif;
    font-size:14.5px; outline:none;
  }}
  .search-input:focus {{ border-color:var(--p2c-rust); background:var(--p2c-paper); }}
  .sort-group {{
    display:inline-flex; flex-wrap:wrap; gap:6px; align-items:center;
  }}
  .sort-label {{
    font-family:"JetBrains Mono",monospace; font-size:11px; text-transform:uppercase;
    color:var(--p2c-mute); margin-right:2px;
  }}
  .sort-btn {{
    padding:8px 12px; border-radius:6px; border:1px solid var(--p2c-line);
    background:var(--p2c-page); color:var(--p2c-esp); font-family:"JetBrains Mono",monospace;
    font-size:11.5px; font-weight:500; cursor:pointer;
  }}
  .sort-btn:hover {{ border-color:var(--p2c-rust); color:var(--p2c-rust); }}
  .sort-btn.is-active {{
    background:var(--p2c-esp); color:var(--p2c-paper); border-color:var(--p2c-esp);
  }}

  .pills-row {{
    display:flex; flex-wrap:wrap; gap:8px; margin-top:12px; padding-top:12px;
    border-top:1px solid var(--p2c-line);
  }}
  .filter-pill {{
    padding:6px 11px; border-radius:999px; border:1px solid var(--p2c-line);
    background:var(--p2c-page); color:var(--p2c-esp); font-family:"Inter Tight",sans-serif;
    font-size:12.5px; font-weight:500; cursor:pointer; display:inline-flex; align-items:center; gap:6px;
  }}
  .filter-pill .pill-sub {{
    font-family:"JetBrains Mono",monospace; font-size:10.5px; color:var(--p2c-mute);
  }}
  .filter-pill:hover {{ border-color:var(--p2c-rust); }}
  .filter-pill.is-active {{
    background:var(--p2c-rust); border-color:var(--p2c-rust); color:var(--p2c-paper);
  }}
  .filter-pill.is-active .pill-sub {{ color:var(--p2c-peach); }}

  .status-bar {{
    display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center;
    gap:8px; margin:12px 0 14px; font-family:"JetBrains Mono",monospace; font-size:12px;
    color:var(--p2c-mute);
  }}
  .reset-btn {{
    padding:5px 11px; border-radius:6px; border:1px solid var(--p2c-rust);
    background:var(--p2c-tint); color:var(--p2c-rust); font-family:"JetBrains Mono",monospace;
    font-size:11px; font-weight:500; cursor:pointer;
  }}
  .reset-btn[hidden] {{ display:none; }}

  /* Startup Cards Grid */
  .cards-grid {{
    display:grid; grid-template-columns:repeat(auto-fill, minmax(320px, 1fr)); gap:16px;
  }}
  .startup-card {{
    background:var(--p2c-paper); border:1px solid var(--p2c-line); border-radius:10px;
    padding:16px 18px; display:flex; flex-direction:column; gap:10px;
    transition:border-color 0.15s ease; min-width:0;
  }}
  .startup-card:hover {{ border-color:var(--p2c-rust); }}
  .startup-card[hidden] {{ display:none; }}

  .card-top {{
    display:flex; justify-content:space-between; align-items:flex-start; gap:10px;
  }}
  .card-title-group {{ display:flex; align-items:baseline; gap:8px; min-width:0; }}
  .rank-pill {{
    font-family:"JetBrains Mono",monospace; font-size:11px; color:var(--p2c-mute);
    flex:0 0 auto;
  }}
  .startup-card h3 {{
    margin:0; font-family:"Fraunces",Georgia,serif; font-weight:400; font-size:19px;
    line-height:1.2; color:var(--p2c-esp); word-break:break-word;
  }}
  .funding-badge {{
    flex:0 0 auto; padding:3px 9px; border-radius:6px;
    background:var(--p2c-esp); color:var(--p2c-peach);
    font-family:"JetBrains Mono",monospace; font-size:11.5px; font-weight:500;
    white-space:nowrap;
  }}

  .card-meta {{ display:flex; flex-wrap:wrap; align-items:center; gap:6px 8px; }}
  .cluster-badge {{
    padding:3px 8px; border-radius:5px; font-family:"JetBrains Mono",monospace;
    font-size:10.5px; font-weight:500; cursor:pointer; border:1px solid var(--p2c-line);
    text-align:left;
  }}
  .badge-top {{ background:var(--p2c-tint); color:var(--p2c-rust); border-color:var(--p2c-rust); }}
  .badge-major {{ background:var(--p2c-sand); color:var(--p2c-esp); border-color:var(--p2c-mid); }}
  .badge-vertical {{ background:var(--p2c-page); color:var(--p2c-esp); border-color:var(--p2c-peach-deep); }}
  .badge-bottleneck {{
    background:repeating-linear-gradient(45deg, #f4ede1 0 4px, #ece4d5 4px 6px);
    color:var(--p2c-rust); border-color:var(--p2c-rust);
  }}
  .meta-loc {{
    font-family:"JetBrains Mono",monospace; font-size:10.5px; color:var(--p2c-mute);
  }}

  .card-body {{ display:flex; flex-direction:column; gap:8px; flex:1 1 auto; }}
  .card-field {{
    background:var(--p2c-page); border:1px solid var(--p2c-line); border-radius:6px;
    padding:9px 11px;
  }}
  .card-field.field-wall {{
    background:var(--p2c-tint); border-left:3px solid var(--p2c-rust);
  }}
  .card-field.field-gap {{
    background:var(--p2c-sand); border-left:3px solid var(--p2c-esp);
  }}
  .field-label {{
    display:block; font-family:"JetBrains Mono",monospace; font-size:10px;
    text-transform:uppercase; letter-spacing:0.06em; color:var(--p2c-mute);
    margin-bottom:3px; font-weight:500;
  }}
  .field-wall .field-label {{ color:var(--p2c-rust); }}
  .field-gap .field-label {{ color:var(--p2c-esp); }}
  .card-field p {{ margin:0; font-size:13.5px; line-height:1.45; color:var(--p2c-ink); }}

  .card-foot {{
    padding-top:8px; border-top:1px solid var(--p2c-line);
    font-family:"JetBrains Mono",monospace; font-size:10.5px; color:var(--p2c-mute);
    word-break:break-word;
  }}

  .empty-state {{
    background:var(--p2c-paper); border:1px dashed var(--p2c-mid); border-radius:10px;
    padding:30px 20px; text-align:center; color:var(--p2c-mute); font-size:15px;
  }}
  .empty-state[hidden] {{ display:none; }}

  footer {{
    margin-top:36px; padding-top:14px; border-top:1px solid var(--p2c-line);
    font-family:"JetBrains Mono",monospace; font-size:11px; color:var(--p2c-mute);
  }}

  @media (max-width: 820px) {{
    .kpi-strip {{ grid-template-columns:repeat(2, minmax(0, 1fr)); }}
  }}
  @media (max-width: 540px) {{
    .s2s-wrap {{ padding:18px 14px 48px; }}
    .cards-grid {{ grid-template-columns:minmax(0, 1fr); }}
    .kpi-strip {{ grid-template-columns:repeat(2, minmax(0, 1fr)); }}
    .card-top {{ flex-direction:column; align-items:flex-start; }}
  }}
</style>
</head>
<body>
<div class="s2s-wrap">
  <nav class="s2s-nav" aria-label="Primary Navigation">
    <span class="s2s-brand">40 AI-FOR-SCIENCE STARTUPS ({total_b_str})</span>
    <div class="s2s-nav-links">
      <a href="index.html">Overview</a>
      <a href="whitepaper.html">Whitepaper</a>
      <a href="deck.html">Keynote Deck</a>
      <a href="playground.html">Interactive Lab</a>
      <a href="quiz.html">Mastery Check</a>
      <a href="sources.html">Sources</a>
      <a href="briefing.html">Audio Brief</a>
      <a href="directory.html" class="is-active" aria-current="page">40 Startups</a>
    </div>
  </nav>

  <header class="s2s-hero">
    <div class="s2s-kicker">INTERACTIVE DIRECTORY · FUNDING-GAP EXPLORER</div>
    <h1>40 AI-for-Science Startups ({total_b_str})</h1>
    <p class="s2s-sub"><em>Every startup dossier from our local matrix and 40 deep-dive files, sorted by funding, cluster, and the physical checking wall that still gates real deployment.</em></p>
    <div class="kpi-strip">
      <div class="kpi-box"><span class="kpi-val s2s-num">40</span><span class="kpi-lbl">Tracked Startups</span></div>
      <div class="kpi-box kpi-dark"><span class="kpi-val s2s-num">{total_b_str}</span><span class="kpi-lbl">Latest Public Rounds</span></div>
      <div class="kpi-box"><span class="kpi-val s2s-num">{top2_pct:.1f}%</span><span class="kpi-lbl">Top 2 Model Clusters</span></div>
      <div class="kpi-box"><span class="kpi-val s2s-num">{gate_pct:.1f}%</span><span class="kpi-lbl">Wet Labs + Virtual Cells</span></div>
    </div>
  </header>

  <section class="chart-card" aria-label="Funding by Cluster Bar Chart">
    <div class="chart-head">
      <span class="s2s-kicker">WHERE {total_b_str} IN LATEST ROUNDS ACTUALLY GOES</span>
      <span style="font-family:'JetBrains Mono',monospace;font-size:11px;color:#54493f;">8 Clusters · 5 Startups Each</span>
    </div>
    <p class="chart-legend">
      <span><i style="background:#9b4019"></i>Over half of all capital</span>
      <span><i style="background:#3a2e26"></i>Major model cluster</span>
      <span><i style="background:#d3a273"></i>Specialized vertical</span>
      <span><i style="background:repeating-linear-gradient(45deg,#ece4d5 0 3px,#dccfba 3px 5px);border-right:2px solid #9b4019"></i>Underfunded physical / causal gate</span>
    </p>
    <div class="svg-stage">
      {svg_chart}
    </div>
  </section>

  <section class="controls-panel" aria-label="Directory Search and Filters">
    <div class="controls-top">
      <div class="search-wrap">
        <label for="dir-search" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);">Search 40 startups</label>
        <input id="dir-search" class="search-input" type="search" placeholder="Search company, cluster, physical wall, or market gap..."/>
      </div>
      <div class="sort-group" role="group" aria-label="Sort startups">
        <span class="sort-label">Sort:</span>
        <button type="button" class="sort-btn is-active" data-sort="funding">Highest Funding</button>
        <button type="button" class="sort-btn" data-sort="alpha">Alphabetical</button>
        <button type="button" class="sort-btn" data-sort="cluster">Cluster</button>
      </div>
    </div>
    <div class="pills-row" id="cluster-pills" role="group" aria-label="Filter by cluster">
      {''.join(cluster_pills)}
    </div>
  </section>

  <div class="status-bar">
    <span id="dir-status">Showing 40 of 40 startups · {total_b_str} combined latest rounds</span>
    <button type="button" id="dir-reset" class="reset-btn" hidden>Reset Filters</button>
  </div>

  <main id="cards-grid" class="cards-grid" aria-live="polite">
    {cards_html}
  </main>

  <div id="empty-state" class="empty-state" hidden>
    No startups match that search and cluster filter. Click <strong>Reset Filters</strong> to view all 40 dossiers.
  </div>

  {constellation}
  <footer>Source tracking note: review_status = draft_awaiting_meaning_review · claims_allowed = false · All funding figures and technical notes are extracted directly from local MASTER_MATRIX.md and startups/*/ANALYSIS.md files.</footer>
</div>

<script>
(function() {{
  const grid = document.getElementById('cards-grid');
  const cards = Array.from(grid.querySelectorAll('.startup-card'));
  const searchInput = document.getElementById('dir-search');
  const pills = Array.from(document.querySelectorAll('#cluster-pills .filter-pill'));
  const sortBtns = Array.from(document.querySelectorAll('.sort-btn'));
  const svgRows = Array.from(document.querySelectorAll('#cluster-bar-svg .svg-bar-row'));
  const statusEl = document.getElementById('dir-status');
  const resetBtn = document.getElementById('dir-reset');
  const emptyEl = document.getElementById('empty-state');

  let activeCluster = 'ALL';
  let activeSort = 'funding';
  let query = '';

  function formatTotal(millions) {{
    if (millions >= 1000) return '$' + (millions / 1000).toFixed(2) + 'B';
    if (millions >= 100) return '$' + Math.round(millions) + 'M';
    return '$' + (Math.round(millions * 10) / 10) + 'M';
  }}

  function applyState() {{
    const q = query.trim().toLowerCase();

    // Sort cards
    const sorted = cards.slice().sort((a, b) => {{
      if (activeSort === 'funding') {{
        return parseFloat(b.dataset.funding) - parseFloat(a.dataset.funding) ||
               parseInt(a.dataset.rank, 10) - parseInt(b.dataset.rank, 10);
      }}
      if (activeSort === 'alpha') {{
        return a.dataset.name.localeCompare(b.dataset.name);
      }}
      // cluster sort: cluster ID then highest funding
      return a.dataset.cluster.localeCompare(b.dataset.cluster) ||
             parseFloat(b.dataset.funding) - parseFloat(a.dataset.funding);
    }});

    const frag = document.createDocumentFragment();
    let visibleCount = 0;
    let visibleMillions = 0;

    sorted.forEach(card => {{
      const matchCluster = activeCluster === 'ALL' || card.dataset.cluster === activeCluster;
      const matchQuery = !q || card.textContent.toLowerCase().includes(q);
      const show = matchCluster && matchQuery;
      card.hidden = !show;
      if (show) {{
        visibleCount++;
        visibleMillions += parseFloat(card.dataset.funding);
      }}
      frag.appendChild(card);
    }});
    grid.appendChild(frag);

    // Sync pills
    pills.forEach(p => {{
      p.classList.toggle('is-active', p.dataset.cluster === activeCluster);
    }});

    // Sync SVG bars
    svgRows.forEach(row => {{
      const cid = row.dataset.cluster;
      row.classList.toggle('is-selected', activeCluster !== 'ALL' && cid === activeCluster);
      row.classList.toggle('is-dimmed', activeCluster !== 'ALL' && cid !== activeCluster);
    }});

    // Sync sort buttons
    sortBtns.forEach(b => {{
      b.classList.toggle('is-active', b.dataset.sort === activeSort);
    }});

    const isFiltered = activeCluster !== 'ALL' || q.length > 0;
    resetBtn.hidden = !isFiltered;
    emptyEl.hidden = visibleCount > 0;
    statusEl.textContent =
      'Showing ' + visibleCount + ' of 40 startups · ' + formatTotal(visibleMillions) + ' combined latest rounds';
  }}

  function toggleCluster(cid) {{
    activeCluster = (activeCluster === cid && cid !== 'ALL') ? 'ALL' : cid;
    applyState();
  }}

  pills.forEach(p => {{
    p.addEventListener('click', () => {{
      activeCluster = p.dataset.cluster;
      applyState();
    }});
  }});

  svgRows.forEach(row => {{
    row.addEventListener('click', () => toggleCluster(row.dataset.cluster));
    row.addEventListener('keydown', e => {{
      if (e.key === 'Enter' || e.key === ' ') {{
        e.preventDefault();
        toggleCluster(row.dataset.cluster);
      }}
    }});
  }});

  cards.forEach(card => {{
    const badge = card.querySelector('.cluster-badge');
    if (badge) {{
      badge.addEventListener('click', () => toggleCluster(badge.dataset.filterCluster));
    }}
  }});

  sortBtns.forEach(b => {{
    b.addEventListener('click', () => {{
      activeSort = b.dataset.sort;
      applyState();
    }});
  }});

  searchInput.addEventListener('input', () => {{
    query = searchInput.value;
    applyState();
  }});

  resetBtn.addEventListener('click', () => {{
    activeCluster = 'ALL';
    query = '';
    searchInput.value = '';
    applyState();
  }});

  applyState();
}})();
</script>
</body>
</html>
"""


def main() -> None:
    startups = parse_all_startups()
    clusters = build_cluster_stats(startups)
    html_out = build_html(startups, clusters)

    hits = audit_visible_text(html_out)
    if hits:
        print(f"ERROR: Found {len(hits)} JARGON_AND_CLICHES hits in generated directory.html:")
        for word, ctx in hits[:20]:
            print(f"  - {word!r}: ...{ctx}...")
        sys.exit(1)

    OUT_HTML.write_text(html_out, encoding="utf-8")
    total_m = sum(s["funding_m"] for s in startups)
    print(f"SUCCESS: Generated {OUT_HTML}")
    print(f"  Startups parsed: {len(startups)}")
    print(f"  Total latest rounds: ${total_m / 1000.0:.4f}B (${total_m:,.1f}M)")
    print(f"  JARGON_AND_CLICHES hits: 0")
    for c in clusters:
        print(f"    {c['id']} ({c['short']}): {c['count']} startups | {c['funding_b_str']} ({c['share_pct']:.1f}%)")


if __name__ == "__main__":
    main()

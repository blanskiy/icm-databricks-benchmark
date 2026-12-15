"""Render the article's charts and tables as PNG images for Medium (Medium has no tables or live charts).

    python article/medium/make_images.py

Each figure is written as a small HTML page and screenshotted with headless Chrome at 2x.
Numbers are the same as in the article doc and results/*.md.
"""

import html
import subprocess
from pathlib import Path

from PIL import Image, ImageOps

OUT = Path(__file__).resolve().parent / "images"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BLUE, MUTED, GRID, AXIS = "#2563eb", "#9ca3af", "#e5e7eb", "#9ca3af"
INK, QUIET, RED = "#111827", "#6b7280", "#dc2626"
FONT = "'Segoe UI', Helvetica, Arial, sans-serif"


def page(body, width):
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
            f"html,body{{margin:0;background:#fff;font-family:{FONT};color:{INK}}}"
            f".wrap{{width:{width}px;padding:16px 20px;box-sizing:border-box}}"
            f"table{{border-collapse:collapse;width:100%;font-size:15px}}"
            f"th{{text-align:left;font-weight:600;border-bottom:2px solid {INK};padding:9px 10px;vertical-align:bottom}}"
            f"td{{border-bottom:1px solid {GRID};padding:9px 10px;vertical-align:top}}"
            f"tr.icm td{{background:#eff6ff}} .cap{{color:{QUIET};font-size:13px;margin-top:10px}}"
            f".title{{font-size:18px;font-weight:600;margin:4px 0 12px}}"
            f"</style></head><body><div class='wrap'>{body}</div></body></html>")


def svg(view_w, view_h, inner, font=12):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {view_w} {view_h}' width='{view_w}' "
            f"height='{view_h}' font-size='{font}' font-family=\"{FONT}\">{inner}</svg>")


def t(x, y, s, fill=INK, anchor="start", size=None, weight=None):
    extra = (f" font-size='{size}'" if size else "") + (f" font-weight='{weight}'" if weight else "")
    return f"<text x='{x}' y='{y}' fill='{fill}' text-anchor='{anchor}'{extra}>{html.escape(s)}</text>"


def accuracy():
    rows = [("Claude, mono prompt", 100, 100, 100, False), ("Claude, RAG", 95, 88.8, 100, False),
            ("Claude, ICM staged", 100, 100, 100, True), ("gpt-oss-120b, mono prompt", 85, 75, 93.8, False),
            ("gpt-oss-120b, ICM staged", 86.2, 77.5, 93.8, True), ("Genie G1, hand-built", 88.8, 78.8, 96.2, False),
            ("Genie G2, built from ICM files", 96.2, 91.2, 100, True),
            ("Genie G3, metric views from ICM", 96.2, 90, 100, True)]
    left, right, y0, step = 260, 690, 100, 34
    x = lambda v: left + (v - 70) / 30 * (right - left)  # noqa: E731
    yb = y0 + (len(rows) - 1) * step
    s = [t(20, 28, "ICM matched the best accuracy with Claude and lifted Genie by 7 points", size=16),
         t(20, 50, "Accuracy on 40 test questions, 2 runs each. Blue = built with ICM. Lines = 95% confidence range.", QUIET)]
    for v in (70, 80, 90, 100):
        s.append(f"<line x1='{x(v)}' x2='{x(v)}' y1='{y0 - 18}' y2='{yb + 14}' stroke='{GRID}'/>")
        s.append(t(x(v), yb + 34, f"{v}%", QUIET, "middle"))
    for i, (arm, acc, lo, hi, icm) in enumerate(rows):
        y, c = y0 + i * step, BLUE if icm else MUTED
        s.append(t(20, y + 4, arm, INK if icm else QUIET))
        s.append(f"<line x1='{x(lo)}' x2='{x(hi)}' y1='{y}' y2='{y}' stroke='{c}' stroke-width='2'/>")
        s.append(f"<circle cx='{x(acc)}' cy='{y}' r='6' fill='{c}'/>")
        s.append(t(x(hi) + 12, y + 4, f"{acc:g}%"))
    return svg(760, 394, "".join(s))


def throughput():
    data = {"Mono (Claude)": ([9.5, 38.0, 62.4], False), "ICM staged (Claude)": ([3.6, 14.8, 22.7], True),
            "Genie G1, hand-built": ([4.1, 14.9, 23.3], False), "Genie G2, ICM-built": ([3.4, 15.5, 27.5], True)}
    users = [1, 5, 10]
    x0, x1, y0, yb = 90, 540, 80, 320
    X = lambda u: x0 + (u - 1) / 9 * (x1 - x0)  # noqa: E731
    Y = lambda v: yb - v / 70 * (yb - y0)  # noqa: E731
    s = [t(20, 28, "At 10 users, mono served 62 correct answers a minute; ICM and Genie about 25", size=16),
         t(20, 50, "Correct answers per minute by concurrent users. Blue = built with ICM. No errors or rate limits in any arm.", QUIET)]
    for v in (0, 20, 40, 60):
        s.append(f"<line x1='{x0}' x2='{x1}' y1='{Y(v)}' y2='{Y(v)}' stroke='{AXIS if v == 0 else GRID}'/>")
        s.append(t(x0 - 10, Y(v) + 4, str(v), QUIET, "end"))
    for u in users:
        s.append(t(X(u), yb + 22, "1 user" if u == 1 else f"{u} users", QUIET, "middle"))
    for arm, (vals, icm) in data.items():
        c = BLUE if icm else MUTED
        pts = " ".join(f"{X(u)},{Y(v)}" for u, v in zip(users, vals))
        s.append(f"<polyline points='{pts}' fill='none' stroke='{c}' stroke-width='2'/>")
        s += [f"<circle cx='{X(u)}' cy='{Y(v)}' r='4' fill='{c}'/>" for u, v in zip(users, vals)]
    last = -100
    for arm, (vals, _) in sorted(data.items(), key=lambda kv: -kv[1][0][-1]):
        ly = max(Y(vals[-1]) + 4, last + 18)
        last = ly
        s.append(t(X(10) + 14, ly, f"{arm}  {vals[-1]}"))
    return svg(760, 360, "".join(s))


def scale_cost():
    rows = [("One big prompt, no caching", 0.2376, 100, False), ("ICM with routing", 0.0484, 100, True),
            ("RAG", 0.0270, 76.2, False), ("One big prompt, cached", 0.0221, 100, False)]
    left, right, y0, step, bh = 230, 600, 96, 44, 22
    peak = max(r[1] for r in rows)
    X = lambda v: left + v / peak * (right - left)  # noqa: E731
    s = [t(20, 28, "At 57k tokens, routing cut cost 4.9x against one big prompt. Caching cut it further.", size=16),
         t(20, 50, "Dollars per correct answer, Claude Sonnet 5.5 list price, 40 questions x 2. Accuracy at right.", QUIET),
         t(740, y0 - 14, "correct", QUIET, "end")]
    for i, (arm, usd, acc, icm) in enumerate(rows):
        y = y0 + i * step
        s.append(t(20, y + bh / 2 + 4, arm, INK if icm else QUIET))
        s.append(f"<rect x='{left}' y='{y}' width='{X(usd) - left}' height='{bh}' fill='{BLUE if icm else MUTED}'/>")
        s.append(t(X(usd) + 8, y + bh / 2 + 4, f"${usd:.3f}"))
        s.append(t(740, y + bh / 2 + 4, f"{acc:g}%", RED if acc < 100 else QUIET, "end"))
    s.append(f"<line x1='{left}' x2='{left}' y1='{y0 - 10}' y2='{y0 + len(rows) * step - 10}' stroke='{AXIS}'/>")
    return svg(760, 300, "".join(s))


def icm_stages():
    W, H, row = 124, 48, 124
    cq, cp, cb, cr, ca = 78, 228, 378, 528, 678

    def box(cx, main):
        return (f"<rect x='{cx - W / 2}' y='{row - H / 2}' width='{W}' height='{H}' rx='8' "
                f"fill='{BLUE if main else 'none'}' fill-opacity='{0.12 if main else 1}' "
                f"stroke='{BLUE if main else AXIS}' stroke-width='{2 if main else 1.25}'/>")
    s = ["<defs><marker id='a' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' "
         f"orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='{AXIS}'/></marker></defs>",
         t(16, 28, "The ICM agent runs three stages, each loading only its own files", size=15, weight=600),
         f"<g fill='none' stroke='{AXIS}' stroke-width='1.25'>"]
    for a, b in ((cq, cp), (cp, cb), (cb, cr), (cr, ca)):
        s.append(f"<path d='M{a + W / 2} {row}H{b - W / 2}' marker-end='url(#a)'/>")
    s.append(f"<path d='M{cr} {row - H / 2}V68H{cb}V{row - H / 2}' marker-end='url(#a)'/></g>")
    s.append(t((cb + cr) / 2, 60, "fails check: rebuild once", QUIET, "middle", 11.5))
    for cx, label, main, sub in ((cq, "Question", False, None),
                                 (cp, "1 Plan", True, ("Reads metrics, rules,", "schema; writes a plan")),
                                 (cb, "2 Build", True, ("Writes SQL, runs it", "on the warehouse")),
                                 (cr, "3 Review", True, ("Checks SQL against", "metrics and rules")),
                                 (ca, "SQL + answer", False, None)):
        s.append(box(cx, main))
        s.append(t(cx, row + 4, label, INK, "middle", weight=600 if main else None))
        if sub:
            s.append(t(cx, row + 46, sub[0], QUIET, "middle", 11))
            s.append(t(cx, row + 62, sub[1], QUIET, "middle", 11))
    return svg(760, 210, "".join(s), font=13)


def table(head, rows, icm_rows=(), widths=None):
    cols = "".join(f"<col style='width:{w}'>" for w in widths) if widths else ""
    th = "".join(f"<th>{html.escape(h)}</th>" for h in head)
    body = "".join(f"<tr class='{'icm' if i in icm_rows else ''}'>" + "".join(f"<td>{html.escape(c)}</td>" for c in r)
                   + "</tr>" for i, r in enumerate(rows))
    return f"<table><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>"


FIGURES = {
    "01_databricks_parts": (760, table(["Part", "What it does"], [
        ["Azure Databricks", "A cloud platform for data and AI, run on Microsoft Azure. It stores tables and runs SQL and Python."],
        ["Unity Catalog", "Governs the data: which tables exist and who may see them."],
        ["SQL warehouse", "The compute that runs the agents' SQL queries."],
        ["Model serving with AI Gateway", "One endpoint to call AI models (here Claude and gpt-oss-120b), with usage logs and rate limits."],
        ["Genie Agents", "Databricks' no-code agents. A business user asks in plain English; Genie writes and runs the SQL. "
                         "You set one up with instructions, example SQL, and named measures and filters."],
        ["Asset bundles", "Deploy all of this as code from Git, so every setup can be rebuilt."]], widths=["30%", "70%"])),
    "02_hypotheses": (900, table(["#", "Hypothesis", "It fails if", "Result"], [
        ["H1", "ICM quality is equal or higher", "Accuracy is below the best baseline", "Holds: 100% vs 100% on Claude"],
        ["H2", "ICM costs less per correct answer", "Cost per correct answer is higher", "Fails: 2.2 times the cost"],
        ["H3", "ICM is slower end to end", "Latency is equal or lower", "Holds: about 3 times slower"],
        ["H4", "ICM scales worse with many users", "Throughput holds up as well as baseline",
         "Holds: 23 vs 62 correct per minute at 10 users"],
        ["H5", "ICM is cheaper to change", "Changes touch more files or cause regressions",
         "Holds in Genie and governance, a tie in code"]], widths=["6%", "28%", "30%", "36%"])),
    "03_arms": (900, table(["Arm", "What it is", "Model"], [
        ["Mono", "One prompt with the whole rulebook", "Claude Sonnet 5.5, gpt-oss-120b"],
        ["RAG", "Retrieve the top rule chunks per question", "Claude Sonnet 5.5"],
        ["ICM staged", "Plan, build, review stages, each with its own contract and files", "Claude Sonnet 5.5, gpt-oss-120b"],
        ["Genie G1", "Genie Agent built by hand: rules pasted as instructions", "Genie"],
        ["Genie G2", "Genie Agent generated from the ICM files: measures, filters, joins", "Genie"],
        ["Genie G3", "Genie Agent on Unity Catalog metric views generated from the ICM files (added after the lock)", "Genie"]],
        icm_rows=(2, 4, 5), widths=["16%", "56%", "28%"])),
    "04_icm_stages": (800, None),
    "05_accuracy": (800, None),
    "06_results_matrix": (1200, table(
        ["Arm", "Accuracy (95% CI)", "Same grade both runs", "Avg s", "p95 s", "Tokens per question (in + out)",
         "Calls per question", "$ per correct answer"], [
            ["Claude, mono prompt", "100% (100-100)", "100%", "5.7", "8.9", "4,965 + 712", "2.0", "$0.0171"],
            ["Claude, RAG", "95.0% (88.8-100)", "95%", "5.6", "8.7", "3,566 + 696", "2.0", "$0.0148"],
            ["Claude, ICM staged", "100% (100-100)", "100%", "16.4", "21.8", "8,435 + 2,126", "4.1", "$0.0381"],
            ["gpt-oss-120b, mono", "85.0% (75.0-93.8)", "85%", "7.7", "12.6", "3,662 + 732", "2.4", "$0.0012"],
            ["gpt-oss-120b, ICM", "86.2% (77.5-93.8)", "78%", "21.5", "42.3", "7,258 + 2,047", "5.6", "$0.0027"],
            ["Genie G1, hand-built", "88.8% (78.8-96.2)", "92%", "16.8", "24.7", "not exposed", "1", "not billed per token"],
            ["Genie G2, from ICM files", "96.2% (91.2-100)", "92%", "16.4", "25.2", "not exposed", "1", "not billed per token"],
            ["Genie G3, metric views from ICM", "96.2% (90.0-100)", "98%", "19.2", "25.6", "not exposed", "1",
             "not billed per token"]], icm_rows=(2, 4, 6, 7)) +
        "<div class='cap'>Claude at Anthropic list price ($2 / $10 per million tokens). gpt-oss-120b estimated from the "
        "Databricks pay-per-token DBU rate. Confidence ranges from 10,000 bootstrap resamples over questions. "
        "Shaded rows are built with ICM.</div>"),
    "07_throughput": (800, None),
    "08_governance": (760, table(["Measure", "ICM tree", "Hand-built"], [
        ["Copies of the 23 rules", "23", "56"],
        ["Files edited to move the fiscal year", "1", "3"],
        ["Rollout steps for that change", "1 command", "3 manual pastes"],
        ["Fiscal-year questions right after the change", "9 of 9", "8 of 9"],
        ["Agents agreeing on shared metrics", "11 of 11", "9 of 11"]], widths=["56%", "22%", "22%"])),
    "09_scale_cost": (800, None),
    "10_conclusions": (900, table(["Use ICM for", "Don't expect ICM to"], [
        ["Holding business rules once, in Git, with owners", "Make a strong model more accurate on a small rulebook"],
        ["Generating Genie Agents (measures, filters, joins) from those rules",
         "Beat a cached single prompt on cost, when everything fits"],
        ["Changing a rule once and rebuilding every agent", "Be fast: 3 stages took 3 times longer"],
        ["Keeping many agents in agreement", "Route live traffic for many concurrent users"],
        ["Making failures visible and fixable in plain text", "Replace Unity Catalog permissions"]], widths=["50%", "50%"])),
}
CHARTS = {"04_icm_stages": icm_stages, "05_accuracy": accuracy, "07_throughput": throughput, "09_scale_cost": scale_cost}


def shoot(name, width, body):
    OUT.mkdir(exist_ok=True)
    src = OUT / f"_{name}.html"
    src.write_text(page(body, width), encoding="utf-8")
    png = OUT / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={width},1400", f"--screenshot={png}", src.as_uri()],
                   check=True, capture_output=True)
    src.unlink()
    img = Image.open(png).convert("RGB")
    box = ImageOps.invert(img).getbbox()  # trim the white space below the figure
    img.crop((0, 0, img.width, min(img.height, box[3] + 32))).save(png)
    return png


if __name__ == "__main__":
    for name, (width, body) in FIGURES.items():
        if name in CHARTS:
            body = CHARTS[name]()
        print(shoot(name, width, body))

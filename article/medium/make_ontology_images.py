"""Tables for the Ontology Manager article, as PNG images for Medium (Medium has no tables).

    python article/medium/make_ontology_images.py

Same style as make_images.py. Numbers come from results/addendum_ontology.md.
"""

from pathlib import Path

import make_images as mi

mi.OUT = Path(__file__).resolve().parent / "images" / "ontology"

FIGURES = {
    "o1_what_is_generated": (820, mi.table(["In Ontology Manager", "What it really is", "Generated from"], [
        ["Domain", "A governed tag plus a domain record", "domains.md"],
        ["Page", "A knowledge page: definition, SQL, synonyms", "metrics.md, dimensions.md, pages/*.md"],
        ["Metric view", "A Unity Catalog metric view, tagged with its domains", "metrics.md, dimensions.md"],
        ["Certified", "The tag system.certification_status = certified", "assets.md"],
        ["Genie Agent", "A Genie space with the metric views and answer rules", "assets.md, instructions.md"]],
        widths=["22%", "44%", "34%"])),
    "o2_results": (820, mi.table(["Measure", "Result"], [
        ["Setup", "39 UI steps replaced by 1 command, 24 seconds"],
        ["Second run", "No Page, domain or tag changes"],
        ["Ontology search finds the right Page", "0 of 15 before, 13 of 15 after, all at rank 1"],
        ["Genie One accuracy", "15 of 15 before and after"],
        ["Edits made outside Git", "3 of 3 found, restored by one apply"],
        ["Changing the fiscal year rule", "1 line in 1 file, 14 seconds to roll out"]],
        widths=["42%", "58%"]) +
        "<div class='cap'>Dev workspace, 17 December 2026. 3 domains, 17 Pages, 3 metric views, 1 Genie Agent.</div>"),
}

if __name__ == "__main__":
    for name, (width, body) in FIGURES.items():
        print(mi.shoot(name, width, body))

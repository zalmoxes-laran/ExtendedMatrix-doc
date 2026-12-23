#!/usr/bin/env python3
"""Bring into the manual what belongs to s3Dgraphy: the node glyphs and the
connection rules.

s3Dgraphy is the single source of truth for the Extended Matrix language
(glyphs, datamodel, which edge may join which nodes). The manual must not say
these things twice in its own words, or the two copies drift apart. This
script copies them in, stamped with the s3Dgraphy version they come from:

* the 2D glyphs of ``JSON_config/src/2D`` -> ``docs/img/2D`` (the SVG as it
  is, plus a PNG rendered from it for the PDF build; a glyph that exists only
  as PNG is copied as PNG);
* for every node type the manual documents, a table "connects to / does not
  connect to" -> ``docs/_generated/connections/<type>.rst``, read from
  ``s3Dgraphy_connections_datamodel.json`` through s3dgraphy itself
  (``mappings.authoring.allowed_edges``) plus the per-type narrowing of
  ``node_type_restrictions``.

Usage (from the root of ExtendedMatrix-doc, with a checkout of s3Dgraphy):

    python3 docs/_tools/sync_from_s3dgraphy.py --s3dgraphy ../s3Dgraphy

Needs ``cairosvg`` (``pip install cairosvg``) for the PNG renderings, and the
s3dgraphy runtime dependencies (pandas, lxml, openpyxl, networkx, dtcstamp).
The generated files are committed: Read the Docs does not need s3dgraphy.
Run it again whenever s3Dgraphy changes a glyph or a connection rule.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]

# MICRO-PT106 (E.D., 23 Dec 2026: «i work sono sotto embargo e il manuale non
# ne parla adesso») · THE ONE LIST of what the manual leaves out while it is
# under embargo: the works (FunctionalUnitNodeGroup) and the relations that
# belong to them only — the membership of a work and the comparison of two
# works. A type listed here is taken out of the ends of every relation (an
# edge left with no end is not written); a relation listed here is never
# written. To publish them, take them out of this list and run the script again.
EMBARGO = {
    "node_types": {"FunctionalUnitNodeGroup"},
    "edges": {"is_in_functional_unit", "is_comparable_to"},
}

# The glyphs the manual shows: name in s3Dgraphy src/2D -> name in docs/img/2D
GLYPHS = {
    "US": "US", "USD": "USD", "USVs": "USVs", "USVn": "USVn",
    "SF": "SF", "VSF": "VSF", "RSF": "RSF", "TSU": "TSU",
    "serSU": "serSU", "serUSD": "serUSD", "serUSVn": "serUSVn",
    "serUSVs": "serUSVs", "SE": "SE", "continuity": "continuity",
    "property": "property", "extractor": "extractor",
    "combiner": "combiner", "document": "document",
    "serVSF": "serVSF", "USN": "USN", "USNt": "USNt", "UL": "UL",
}

# The node types that get a "connects to" table: node_type -> label in the manual
NODES = {
    "US": "Stratigraphic Unit (SU)", "serSU": "series of SU (serSU)",
    "USD": "Documentary Stratigraphic Unit (USD)", "serUSD": "series of USD (serUSD)",
    "USVs": "USV/s", "USVn": "USV/n", "serUSVs": "series of USV/s",
    "serUSVn": "series of USV/n", "SF": "Special Find (SF)",
    "VSF": "Virtual Special Find (VSF)", "serVSF": "series of VSF (serVSF)",
    "RSF": "Repositioned Special Find (RSF)", "TSU": "Transformation Unit (TSU)",
    "USN": "negative unit (US-)", "USNt": "neutral unit (USNt)",
    "BR": "continuity node", "SE": "Stratigraphic Event",
    "property": "Property", "extractor": "Extractor", "combiner": "Combiner",
    "document": "Document",
}

# How the classes named by the datamodel are called in the manual
CLASS_LABELS = {
    "StratigraphicNode": "any stratigraphic unit",
    "StratigraphicUnit": "SU", "DocumentaryStratigraphicUnit": "USD",
    "VirtualSpecialFindUnit": "VSF", "SpecialFindUnit": "SF",
    "ReusedSpecialFind": "RSF", "PropertyNode": "Property",
    "ExtractorNode": "Extractor", "CombinerNode": "Combiner",
    "DocumentNode": "Document", "EpochNode": "Epoch",
    "ParadataNode": "any paradata node", "ActivityNodeGroup": "Activity group",
    "ParadataNodeGroup": "Paradata group", "TimeBranchNodeGroup": "Time branch group",
    "FunctionalUnitNodeGroup": "Functional unit", "LocationNodeGroup": "Location",
    "AuthorNode": "Author", "AnnotationRegionNode": "Annotation region",
    "RepresentationModelNode": "Representation model",
    "SemanticShapeNode": "Semantic shape", "GeoPositionNode": "Geoposition",
    "LicenseNode": "License", "EmbargoNode": "Embargo",
    "LandscapeUnitNode": "Landscape unit", "LinkNode": "Link",
    "TranslationNode": "Translation", "GraphNode": "Graph",
    "RepresentationModelDocNode": "Document representation model",
    "HeritageValuationNode": "Heritage valuation",
    "HeritageDeclarationEventNode": "Heritage declaration",
    # MICRO-PT106 · the series, which s3Dgraphy 1.6.0.dev233 names among the
    # ends of is_part_of: called as the manual calls them, not by class
    "SeriesOfStratigraphicUnit": "serSU", "SeriesOfDocumentaryStratigraphicUnit": "serUSD",
    "SeriesOfStructuralVirtualStratigraphicUnit": "serUSV/s",
    "SeriesOfNonStructuralVirtualStratigraphicUnit": "serUSV/n",
    "SeriesOfVirtualSpecialFindUnit": "serVSF",
}

# Ends shown after "also" so that the first words of a row say what matters
SECONDARY = {
    "AuthorNode", "LandscapeUnitNode", "LocationNodeGroup",
    "FunctionalUnitNodeGroup", "TranslationNode", "GraphNode",
    "RepresentationModelDocNode", "HeritageValuationNode",
    "HeritageDeclarationEventNode", "TimeBranchNodeGroup",
}

# The relations a student meets first, in the order a page shows them.
# Every other relation the datamodel allows goes, by name, in one closing line.
CORE = [
    "is_after", "has_same_time", "changed_from", "overlies", "cuts", "fills",
    "abuts", "bonded_to", "equals", "is_part_of", "has_first_epoch",
    "survive_in_epoch", "is_in_activity", "is_in_functional_unit",
    "has_property", "has_data_provenance", "combines", "extracted_from",
    "is_in_paradata_nodegroup", "has_paradata_nodegroup",
]

# The nodes a "does not connect directly to" line is checked against
COUNTERPARTS = {
    "US": "SU", "document": "Document", "extractor": "Extractor",
    "combiner": "Combiner", "property": "Property",
}


def load_s3dgraphy(root: Path):
    sys.path.insert(0, str(root / "src"))
    import s3dgraphy  # noqa: F401
    from s3dgraphy.mappings.authoring import allowed_edges
    cfg = root / "src" / "s3dgraphy" / "JSON_config"
    conn = json.loads((cfg / "s3Dgraphy_connections_datamodel.json").read_text(encoding="utf-8"))
    version = "unknown"
    for line in (root / "pyproject.toml").read_text(encoding="utf-8").splitlines():
        if line.startswith("version"):
            version = line.split("=", 1)[1].strip().strip('"')
            break
    return allowed_edges, conn, cfg, version


def sync_glyphs(cfg: Path, version: str) -> list[str]:
    import cairosvg
    src = cfg / "src" / "2D"
    out = DOCS / "img" / "2D"
    done = []
    for name, target in GLYPHS.items():
        svg, png = src / f"{name}.svg", src / f"{name}.png"
        if svg.exists():
            shutil.copyfile(svg, out / f"{target}.svg")
            cairosvg.svg2png(url=str(svg), write_to=str(out / f"{target}.png"),
                             output_height=128)
            done.append(f"{target} (svg+png)")
        elif png.exists():
            shutil.copyfile(png, out / f"{target}.png")
            done.append(f"{target} (png)")
        else:
            done.append(f"{target} MISSING in s3Dgraphy")
    return done


def _restrict(node_type: str, edges: list[dict], conn: dict) -> list[dict]:
    r = conn.get("node_type_restrictions", {}).get(node_type, {})
    if "allowed_edges" in r:
        keep = set(r["allowed_edges"])
        edges = [e for e in edges if e["canonical"] in keep]
    if "denied_edges" in r:
        drop = set(r["denied_edges"])
        edges = [e for e in edges if e["canonical"] not in drop]
    return edges


def _ends(classes: list[str], prefer: list[str] | None = None) -> str:
    if prefer and any(c in classes for c in prefer):
        main = [c for c in prefer if c in classes]
        rest = [c for c in classes if c not in main]
    elif "StratigraphicNode" in classes:
        main = ["StratigraphicNode"]
        rest = [c for c in classes if c != "StratigraphicNode"]
    else:
        main = [c for c in classes if c not in SECONDARY] or list(classes)
        rest = [c for c in classes if c not in main]
    def lab(cs):
        out = []
        for c in cs:
            x = CLASS_LABELS.get(c, c)
            if x not in out:
                out.append(x)
        return ", ".join(out)
    text = lab(main)
    if rest:
        text += f" (also: {lab(rest)})"
    return text


def _open_classes(classes: list[str]) -> list[str]:
    """The ends of a relation without the types under embargo (EMBARGO)."""
    return [c for c in classes if c not in EMBARGO["node_types"]]


def _open_edge(e: dict, end: str) -> dict | None:
    """The edge as the manual may show it: None when it is under embargo or
    when nothing is left at its other end once the embargoed types are out."""
    if e["edge_type"] in EMBARGO["edges"]:
        return None
    ends = _open_classes(e[end])
    return {**e, end: ends} if ends else None


def connections(node_type: str, allowed_edges, conn: dict) -> tuple[list, list]:
    et = conn["edge_types"]
    skip = {"generic_connection"} | {k for k, v in et.items()
                                     if v.get("spelling_of") or v.get("deprecated")}
    out_e = [e for e in allowed_edges(node_type) if e["is_canonical"]]
    in_e = [e for e in allowed_edges(None, node_type) if e["is_canonical"]]
    out_e = [e for e in _restrict(node_type, out_e, conn) if e["edge_type"] not in skip]
    in_e = [e for e in _restrict(node_type, in_e, conn) if e["edge_type"] not in skip]
    out_e = [x for x in (_open_edge(e, "target") for e in out_e) if x]
    in_e = [x for x in (_open_edge(e, "source") for e in in_e) if x]
    return out_e, in_e


def write_table(node_type: str, label: str, allowed_edges, conn: dict, version: str) -> None:
    out_e, in_e = connections(node_type, allowed_edges, conn)
    rows, others = [], set()
    for e in out_e:
        name = e["edge_type"]
        if name in CORE:
            rows.append((CORE.index(name), 0, name, e["label"], f"this node → {_ends(e['target'])}"))
        else:
            others.add(name)
    for e in in_e:
        name = e["edge_type"]
        if name in CORE:
            sym = e.get("is_symmetric")
            if sym and any(r[2] == name for r in rows):
                continue
            rows.append((CORE.index(name), 1, name, e["label"], f"{_ends(e['source'])} → this node"))
        else:
            others.add(name)
    rows.sort()
    merged = []
    for r in rows:
        if merged and merged[-1][2] == r[2]:
            prev = merged[-1]
            a = prev[4].replace("this node → ", "")
            b = r[4].replace(" → this node", "")
            if a == b:
                merged[-1] = (prev[0], 0, prev[2], prev[3], f"both ways, with {a}")
                continue
        merged.append(r)
    rows = merged
    # does not connect directly to
    never = []
    for other, lab in COUNTERPARTS.items():
        if other == node_type:
            continue
        a = [x for x in allowed_edges(node_type, other) if x["edge_type"] != "generic_connection"]
        b = [x for x in allowed_edges(other, node_type) if x["edge_type"] != "generic_connection"]
        a = _restrict(node_type, a, conn)
        if not a and not b:
            never.append(lab)
    lines = [
        f".. Generated by docs/_tools/sync_from_s3dgraphy.py from s3Dgraphy {version}.",
        "   Do not edit by hand: change the rule in s3Dgraphy and run the script again.",
        "",
        f"**Connects to** — the relations a {label} can have, as s3Dgraphy {version} allows them.",
        "An arrow reads in the direction it is drawn: *this node → Epoch* means the edge",
        "leaves this node and points to the epoch.",
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "   :widths: 28 72",
        "",
        "   * - Relation",
        "     - Direction",
    ]
    for _, _, name, lab, direction in rows:
        lines += [f"   * - ``{name}`` ({lab})", f"     - {direction}"]
    lines.append("")
    if never:
        lines += [f"**Does not connect directly to:** {', '.join(never)}. "
                  "Between these nodes the graph has no relation: the link goes through "
                  "the nodes in between.", ""]
    if others:
        lines += ["*Other relations allowed by the datamodel* (3D, digital chain, landscape, "
                  "heritage twin): " + ", ".join(f"``{o}``" for o in sorted(others)) + ".", ""]
    dest = DOCS / "_generated" / "connections"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / f"{node_type}.rst").write_text("\n".join(lines), encoding="utf-8")


PREFER = {"extracted_from": ["DocumentNode", "AnnotationRegionNode"]}

EDGE_PAGES = ["is_after", "has_same_time", "changed_from", "contrasts_with",
              "is_part_of", "has_property", "has_data_provenance", "combines",
              "extracted_from"]


def write_edge(name: str, conn: dict, version: str) -> None:
    from s3dgraphy.edges.connections_loader import get_connections_datamodel
    dm = get_connections_datamodel()
    e = conn["edge_types"][name]
    if name in EMBARGO["edges"]:
        return
    src = _open_classes(list(dm.get_allowed_sources(name)))
    tgt = _open_classes(list(dm.get_allowed_targets(name)))
    rev = (e.get("reverse") or {}).get("name")
    lines = [
        f".. Generated by docs/_tools/sync_from_s3dgraphy.py from s3Dgraphy {version}.",
        "   Do not edit by hand: change the rule in s3Dgraphy and run the script again.",
        "",
        f"**Allowed connections** (s3Dgraphy {version}):",
        "",
        f"* from: {_ends(src)}",
        f"* to: {_ends(tgt, PREFER.get(name))}",
    ]
    if rev:
        lines.append(f"* read backwards as ``{rev}``")
    lines.append("")
    dest = DOCS / "_generated" / "connections"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / f"edge_{name}.rst").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--s3dgraphy", required=True, type=Path,
                    help="path of an s3Dgraphy checkout (e.g. ../s3Dgraphy)")
    ap.add_argument("--no-glyphs", action="store_true", help="tables only")
    args = ap.parse_args()
    allowed_edges, conn, cfg, version = load_s3dgraphy(args.s3dgraphy.resolve())
    if not args.no_glyphs:
        for line in sync_glyphs(cfg, version):
            print("glyph", line)
    for node_type, label in NODES.items():
        write_table(node_type, label, allowed_edges, conn, version)
        print("table", node_type)
    for name in EDGE_PAGES:
        write_edge(name, conn, version)
        print("edge", name)
    print(f"done, from s3Dgraphy {version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

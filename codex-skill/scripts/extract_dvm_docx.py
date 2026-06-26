#!/usr/bin/env python
"""Extract DVM DOCX headings, tables, and requirement seeds.

Usage:
    python extract_dvm_docx.py --project PATH --software-design A.docx --requirements B.docx
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def para_text(paragraph: ET.Element) -> str:
    return "".join(node.text or "" for node in paragraph.findall(".//w:t", NS)).strip()


def iter_blocks(root: ET.Element):
    body = root.find("w:body", NS)
    if body is None:
        return
    for child in body:
        tag = child.tag.split("}", 1)[-1]
        if tag == "p":
            text = para_text(child)
            if text:
                yield "p", text
        elif tag == "tbl":
            rows = []
            for tr in child.findall("./w:tr", NS):
                row = []
                for tc in tr.findall("./w:tc", NS):
                    texts = [para_text(p) for p in tc.findall(".//w:p", NS)]
                    row.append(" / ".join([item for item in texts if item]))
                if any(row):
                    rows.append(row)
            if rows:
                yield "tbl", rows


def is_heading(text: str) -> bool:
    return re.match(r"^\s*([0-9]+(\.[0-9]+)*|[一二三四五六七八九十]+)([\.、．])\s+", text) is not None


def mapped_module(requirement_id: str) -> tuple[str, str]:
    if requirement_id.startswith("VEH"):
        return "VehicleDynamics14DOF", "L1 subsystem + L2 integration"
    if requirement_id.startswith("DRV"):
        return "DriverModel", "L1 subsystem + L2 integration"
    if requirement_id.startswith("MS"):
        return "MotionSicknessEvaluation", "L1 subsystem + L2 integration"
    if requirement_id.startswith("SCN"):
        return "ScenarioGeneration", "L1 subsystem"
    if requirement_id.startswith("NFR"):
        return "Platform", "L3 acceptance"
    if requirement_id.startswith("OBJ"):
        return "ProgramObjective", "L3 acceptance"
    if requirement_id.startswith("ACC"):
        return "Acceptance", "L3 acceptance"
    return "TBD", "TBD"


def extract_docx(source_id: str, path: Path) -> tuple[dict, list[dict], list[dict]]:
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))

    paragraphs = []
    headings = []
    tables = []
    requirements = []

    for block_type, value in iter_blocks(root):
        if block_type == "p":
            paragraphs.append(value)
            if is_heading(value):
                headings.append(value)
        else:
            table_index = len(tables) + 1
            tables.append({"source": source_id, "index": table_index, "rows": value})
            for row in value:
                if len(row) >= 3 and re.match(r"^(OBJ|VEH|DRV|MS|SCN|NFR|ACC|VAL|EXT|ASM)-\d+", row[0].strip()):
                    module, verification_level = mapped_module(row[0].strip())
                    requirements.append(
                        {
                            "source": source_id,
                            "id": row[0].strip(),
                            "description": row[1].strip(),
                            "priority_or_metric": row[2].strip(),
                            "mapped_module": module,
                            "verification_level": verification_level,
                            "status": "seeded",
                        }
                    )

    summary = {
        "source": source_id,
        "path": str(path),
        "paragraph_count": len(paragraphs),
        "heading_count": len(headings),
        "table_count": len(tables),
        "char_count": sum(len(item) for item in paragraphs),
        "headings": headings[:160],
    }
    return summary, tables, requirements


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--software-design", required=True, type=Path)
    parser.add_argument("--requirements", required=True, type=Path)
    args = parser.parse_args()

    project = args.project.resolve()
    inputs = project / "inputs"
    references = project / "references"
    requirements_dir = project / "requirements"
    inputs.mkdir(parents=True, exist_ok=True)
    references.mkdir(parents=True, exist_ok=True)
    requirements_dir.mkdir(parents=True, exist_ok=True)

    copied = {
        "software_design": inputs / "DVM_Platform_V3_1_software_design.docx",
        "requirements_theory": inputs / "DVM_Platform_requirements_theory.docx",
    }
    shutil.copy2(args.software_design, copied["software_design"])
    shutil.copy2(args.requirements, copied["requirements_theory"])

    summaries = []
    tables = []
    requirements = []
    for source_id, path in copied.items():
        summary, doc_tables, doc_requirements = extract_docx(source_id, path)
        summaries.append(summary)
        tables.extend(doc_tables)
        requirements.extend(doc_requirements)

    with (references / "source_document_summary.md").open("w", encoding="utf-8", newline="") as file:
        file.write("# Source Document Summary\n\n")
        for item in summaries:
            file.write(f"## {item['source']}\n\n")
            file.write(f"- path: `{item['path']}`\n")
            file.write(f"- paragraphs: {item['paragraph_count']}\n")
            file.write(f"- headings: {item['heading_count']}\n")
            file.write(f"- tables: {item['table_count']}\n")
            file.write(f"- chars: {item['char_count']}\n\n")
            file.write("### Headings\n\n")
            for heading in item["headings"]:
                file.write(f"- {heading}\n")
            file.write("\n")

    with (references / "extracted_tables.json").open("w", encoding="utf-8") as file:
        json.dump(tables, file, ensure_ascii=False, indent=2)

    with (requirements_dir / "requirements_seed.csv").open("w", encoding="utf-8-sig", newline="") as file:
        fieldnames = [
            "source",
            "id",
            "description",
            "priority_or_metric",
            "mapped_module",
            "verification_level",
            "status",
        ]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(requirements)

    print(json.dumps({"summaries": summaries, "tables": len(tables), "requirements": len(requirements)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


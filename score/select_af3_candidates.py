#!/usr/bin/env python3
import argparse
import math
import sys
from pathlib import Path

from table_io import group, number, read_table, write_selection

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from runtime import TARGETS

parser = argparse.ArgumentParser()
parser.add_argument("--scores", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--annotated", required=True)
parser.add_argument("--target", choices=TARGETS, required=True)
args = parser.parse_args()

rows = read_table(args.scores)
flags = []
for row in rows:
    pae = number(row, "pae_interaction")
    flow, mpnn = group(row)
    if not math.isfinite(pae):
        raise ValueError("Non-finite AF2 PAE")
    extended_range = (
        flow == "iggm" or mpnn == "antibmpnn" or (flow, mpnn) == ("ppiflow", "proteinmpnn")
    )
    threshold = 10 if extended_range else 8
    passed = pae < threshold
    flags.append((passed, "pass" if passed else "outside AF3 eligibility"))

rules = {
    "target": args.target,
    "rule": "PAE < 8 OR [PAE < 10 AND (IgGM OR AntiB-MPNN OR PPIFlow × ProteinMPNN)]; no new topK truncation",
    "sequence_deduplication": False,
}
write_selection(args, rows, flags, "AF3 admission", rules)

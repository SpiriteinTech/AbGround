#!/usr/bin/env python3
import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

from table_io import group, number, read_table, value, write_selection

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from runtime import TARGETS


def interaction_pae(row):
    pae = number(row, "pae_interaction")
    if not math.isfinite(pae):
        raise ValueError("Non-finite AF2 PAE")
    return pae


def select_il7ra(rows):
    flags = []
    for row in rows:
        pae = interaction_pae(row)
        flow, mpnn = group(row)
        extended_range = (
            flow == "iggm" or mpnn == "antibmpnn" or (flow, mpnn) == ("ppiflow", "proteinmpnn")
        )
        threshold = 10 if extended_range else 8
        passed = pae < threshold
        flags.append((passed, "pass" if passed else "outside AF3 eligibility"))
    return flags


def select_pdgfrb(rows):
    # Pool frameworks within each method pair and keep the original row order in both outputs.
    by_method = defaultdict(list)
    for index, row in enumerate(rows):
        pae = interaction_pae(row)
        method = group(row)
        if pae < 10:
            by_method[method].append((pae, value(row, "source_id"), index))

    flags = [(False, "outside AF3 eligibility or group top 500")] * len(rows)
    for candidates in by_method.values():
        for _, _, index in sorted(candidates)[:500]:
            flags[index] = (True, "pass")
    return flags


parser = argparse.ArgumentParser()
parser.add_argument("--scores", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--annotated", required=True)
parser.add_argument("--target", choices=TARGETS, required=True)
args = parser.parse_args()

rows = read_table(args.scores)
rules = {"target": args.target, "sequence_deduplication": False}
if args.target == "PDGFRB":
    flags = select_pdgfrb(rows)
    rules["rule"] = (
        "PAE < 10, then up to 500 sources per flow × MPNN across templates "
        "in ascending PAE order"
    )
    rules["tie_break"] = "source ID"
else:
    flags = select_il7ra(rows)
    rules["rule"] = "PAE < 8 OR [PAE < 10 AND (IgGM OR AntiB-MPNN OR PPIFlow × ProteinMPNN)]; no new topK truncation"

write_selection(args, rows, flags, "AF3 admission", rules)

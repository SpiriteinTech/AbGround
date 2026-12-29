# Experimental data and computational design scores

## Experimental data

The [VHH experimental summary](VHH_Literature_Retest_and_Prospective_Design.xlsx) covers literature retests and prospective designs. Raw assay data are available in [BLI](BLI/), [BVP-ELISA](BVP-Elisa/), and [nanoDSF](nanoDSF/).

## PD-L1 design scores

[PDL1_scores.xlsx](PDL1_scores.xlsx) contains computational scores for the 105 PD-L1 VHH candidates selected for experimental testing. Each worksheet contains one row per selected candidate and retains the scores reported by that design method.

| Worksheet | Selected candidates |
| --- | ---: |
| BoltzGen | 40 |
| Germinal | 20 |
| HalluDesign | 20 |
| OpenDDE | 25 |
| **Total** | **105** |

Use `Sample ID` to match candidates to available records in the VHH experimental summary.

## Archived IL7RA and PDGFRB scores

Each archive contains one row per design source for the structure generation × MPNN benchmark. It includes historical Rosetta and AlphaFold 2 scores and all source-level AlphaFold 3 evaluations, including scores below the final thresholds.

| Target | Design sources | Sources with AlphaFold 2 scores | Sources evaluated with AlphaFold 3 | Unique AlphaFold 3 tasks | Sources passing the final computational filter |
| --- | ---: | ---: | ---: | ---: | ---: |
| IL7RA | 960,000 | 326,908 | 1,572 | 1,551 | 105 |
| PDGFRB | 960,000 | 303,729 | 3,039 | 3,035 | 236 |

The last column counts design records that passed all three [computational criteria](../docs/workflow.md#alphafold-3-admission-inference-and-final-scoring). The experimental cohorts included 221 IL-7Rα and 119 PDGFRβ candidates, including 20 from the separate BoltzGen native branch for each target.

## Reassemble the score archive

The repository stores each gzip archive in four binary parts. Clone the repository or download all four parts for your target and [SHA256SUMS](SHA256SUMS) into the same directory. Run the commands for your target from that directory (`data/` in a clone).

**IL7RA** · [Part 01](IL7RA_scores.tsv.gz.part01) · [Part 02](IL7RA_scores.tsv.gz.part02) · [Part 03](IL7RA_scores.tsv.gz.part03) · [Part 04](IL7RA_scores.tsv.gz.part04)

```sh
cat IL7RA_scores.tsv.gz.part01 IL7RA_scores.tsv.gz.part02 \
    IL7RA_scores.tsv.gz.part03 IL7RA_scores.tsv.gz.part04 > IL7RA_scores.tsv.gz
grep -F '  IL7RA_scores.tsv.gz' SHA256SUMS | sha256sum -c -
```

**PDGFRB** · [Part 01](PDGFRB_scores.tsv.gz.part01) · [Part 02](PDGFRB_scores.tsv.gz.part02) · [Part 03](PDGFRB_scores.tsv.gz.part03) · [Part 04](PDGFRB_scores.tsv.gz.part04)

```sh
cat PDGFRB_scores.tsv.gz.part01 PDGFRB_scores.tsv.gz.part02 \
    PDGFRB_scores.tsv.gz.part03 PDGFRB_scores.tsv.gz.part04 > PDGFRB_scores.tsv.gz
grep -F '  PDGFRB_scores.tsv.gz' SHA256SUMS | sha256sum -c -
```

The expected result is `IL7RA_scores.tsv.gz: OK` or `PDGFRB_scores.tsv.gz: OK`. Read the verified archive as a gzip-compressed, tab-separated table.

## Design identifiers

| Column | Meaning |
| --- | --- |
| `design_id` | Archive ID of the design source, with one source per row. |
| `target` | Target code. `IL7RA` denotes IL‑7Rα and `PDGFRB` denotes PDGFRβ. |
| `flow` | Backbone generator, one of `boltzgen`, `ppiflow`, `rfantibody`, or `iggm`. |
| `template` | Identifier of the starting VHH framework. |
| `mpnn` | Sequence design model, one of `proteinmpnn`, `solublempnn`, or `antibmpnn`. |

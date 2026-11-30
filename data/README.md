# Archived IL7RA scores

The IL7RA archive contains one row per design source for the structure generation × MPNN benchmark. It includes historical Rosetta and AlphaFold 2 scores and all source-level AlphaFold 3 evaluations, including scores below the final thresholds.

| Target | Design sources | Sources with AlphaFold 2 scores | Sources evaluated with AlphaFold 3 | Unique AlphaFold 3 tasks | Sources passing the final joint filter |
| --- | ---: | ---: | ---: | ---: | ---: |
| IL7RA | 960,000 | 326,908 | 1,572 | 1,551 | 105 |

## Reassemble the score archive

The repository stores one gzip archive in four binary parts. Clone the repository or download all four parts and the checksum file into the same directory. [Part 01](IL7RA_scores.tsv.gz.part01) · [Part 02](IL7RA_scores.tsv.gz.part02) · [Part 03](IL7RA_scores.tsv.gz.part03) · [Part 04](IL7RA_scores.tsv.gz.part04) · [SHA256SUMS](SHA256SUMS)

Run the following commands from the directory containing the parts (`data/` in a clone).

```sh
cat IL7RA_scores.tsv.gz.part01 IL7RA_scores.tsv.gz.part02 \
    IL7RA_scores.tsv.gz.part03 IL7RA_scores.tsv.gz.part04 > IL7RA_scores.tsv.gz
sha256sum -c SHA256SUMS
```

The expected result is `IL7RA_scores.tsv.gz: OK`. Read the verified archive as a gzip-compressed, tab-separated table.

## Score coverage

The IL7RA AlphaFold 3 evaluations combine the initial 902 source records with a 670-record extension. These records match the manuscript's AlphaFold 3 figure-source IDs, task IDs and native top-model ipTM values. Counts by flow and MPNN match the IL7RA data in Figure 4b.

A blank cell indicates that the corresponding score record is absent. Some historical scores contain nonfinite values. `NaN` and `nan` indicate an undefined value, and `inf` indicates positive infinity. AlphaFold 3 scores are linked by design source, and a single prediction task can correspond to multiple sources.

## Design identifiers

| Column | Meaning |
| --- | --- |
| `design_id` | Archive ID of the design source, with one source per row. |
| `target` | Target code. `IL7RA` denotes IL‑7Rα. |
| `flow` | Backbone generator, one of `boltzgen`, `ppiflow`, `rfantibody`, or `iggm`. |
| `template` | Identifier of the starting VHH framework. |
| `mpnn` | Sequence design model, one of `proteinmpnn`, `solublempnn`, or `antibmpnn`. |

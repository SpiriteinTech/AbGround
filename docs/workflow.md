# IL7RA and PDGFRB VHH benchmark workflow

The IL7RA and PDGFRB benchmarks combine four backbone generators with three MPNN sequence models across four starting VHH frameworks per target. Each design carries its backbone and sequence sample IDs through packing, scoring and the final selection. BoltzGen also has a native inverse-folding branch with its own analysis. [IL7RA inputs and framework definitions](../configs/IL7RA/README.md) · [PDGFRB inputs and framework definitions](../configs/PDGFRB/README.md)

## Released command examples

The examples follow PPIFlow outputs for the 3EAK framework through ProteinMPNN and the scoring stages. Both targets use 3EAK. Set `TARGET` to `IL7RA` or `PDGFRB` and run the examples from the release root with the external tools configured for the stages you use. [Runtime dependencies](dependencies.md)

```bash
TARGET=IL7RA
FLOW=ppiflow
SCAFFOLD=3EAK
MODEL=proteinmpnn
WORK="outputs/$TARGET"
```

## Backbone and sequence design

```bash
python generate/run.py --target "$TARGET" --flow "$FLOW" --scaffold "$SCAFFOLD" \
  --output-dir "$WORK/raw/$FLOW/$SCAFFOLD"
python mpnn/prepare_inputs.py --target "$TARGET" --flow "$FLOW" --scaffold "$SCAFFOLD" \
  --config-dir "configs/$TARGET" --input-dir "$WORK/raw/$FLOW/$SCAFFOLD" \
  --output-dir "$WORK/mpnn-input/$FLOW/$SCAFFOLD"
python mpnn/run.py --model "$MODEL" --inputs "$WORK/mpnn-input/$FLOW/$SCAFFOLD" \
  --output-dir "$WORK/mpnn/$FLOW/$SCAFFOLD/$MODEL"
```

The generation and MPNN runners support `--dry-run` to print the external command. For independently generated shards, repeat `--input-dir` in shard order when preparing MPNN inputs.

| Flow | Directory passed to MPNN input preparation |
| --- | --- |
| BoltzGen | `intermediate_designs/` within the generator output, with paired CIF and NPZ files |
| PPIFlow | The generator output directory, including the PDBs and `input/*_input.csv` metadata |
| RFAntibody | Generator output or independently generated shard directories, with native CDR PDB labels |
| IgGM | Repaired output or repaired shard directories, with the original IgGM structure names |

For IgGM, run `python generate/repair.py --input-dir RAW_SHARD --output-dir REPAIRED_SHARD` with the PDBFixer interpreter configured for that stage. The repair checks the backbone atom set and preserves supplied coordinates. The MPNN adapter normalizes structures to chain A (VHH) and chain B (target), writes the model JSONL files, and records actual CDR positions and source provenance.

## Packing and silent conversion

```bash
GROUP="$FLOW/$TARGET/$SCAFFOLD/$MODEL"
python packing/prepare.py --inputs "$WORK/mpnn-input/$FLOW/$SCAFFOLD" \
  --sequences "$WORK/mpnn/$FLOW/$SCAFFOLD/$MODEL" --model "$MODEL" --output-root "$WORK/backfilled"
python packing/run.py --target "$TARGET" --flow "$FLOW" --scaffold "$SCAFFOLD" --model "$MODEL" \
  --input-root "$WORK/backfilled" --output-root "$WORK/packed"
python packing/archive.py --manifest "$WORK/backfilled/$GROUP/manifest.tsv" \
  --packed-dir "$WORK/packed/$GROUP" --output-dir "$WORK/silent/$GROUP"
```

The backfill manifest includes sampled sequences and their scaffold, flow and model. The archive writes `packed.silent` and `tag_map.tsv`, with a canonical ID of the form `flow__target__scaffold__model__backbone__sample`.

## Rosetta and AlphaFold 2

```bash
SCORE="$WORK/scores/$GROUP"
python score/run.py rosetta "$WORK/silent/$GROUP/packed.silent" "$SCORE/rosetta.sc"
python score/filter_rosetta.py --scores "$SCORE/rosetta.sc" \
  --output "$SCORE/rosetta-passed.tsv" --annotated "$SCORE/rosetta-selection.tsv"
python score/handoff.py af2-input --passed "$SCORE/rosetta-passed.tsv" \
  --silent "$WORK/silent/$GROUP/packed.silent" --output "$SCORE/af2.silent"
python score/run.py af2 "$SCORE/af2.silent" "$SCORE/af2"
python score/filter_af2.py --scores "$SCORE/af2/out.sc" \
  --output "$SCORE/af2-passed.tsv" --annotated "$SCORE/af2-selection.tsv"
```

Rosetta scores the packed structures using the supplied protocol. AlphaFold 2 takes the original packed structures that pass the Rosetta filters as initial guesses. The AlphaFold 3 handoff reads the raw AlphaFold 2 score table and joins it to the original Rosetta scores and structures by source ID. [Rosetta protocol](../score/rosetta/score.xml)

## AlphaFold 3 admission, inference and final scoring

```bash
ALPHAFOLD3_DIR="$WORK/af3"
python score/handoff.py af3-scores --target "$TARGET" \
  --group "$WORK/silent/$GROUP/tag_map.tsv" "$SCORE/rosetta.sc" "$SCORE/af2/out.sc" \
  --output "$ALPHAFOLD3_DIR/source-scores.tsv" &&
python score/select_af3_candidates.py --target "$TARGET" --scores "$ALPHAFOLD3_DIR/source-scores.tsv" \
  --output "$ALPHAFOLD3_DIR/candidates.tsv" --annotated "$ALPHAFOLD3_DIR/admission.tsv" &&
python score/handoff.py af3-input --target "$TARGET" --candidates "$ALPHAFOLD3_DIR/candidates.tsv" \
  --output-dir "$ALPHAFOLD3_DIR/tasks" &&
(
  for task in "$ALPHAFOLD3_DIR/tasks/jobs/"*.json; do
    python score/run.py af3 "$task" "$ALPHAFOLD3_DIR/tasks/predictions" || exit $?
  done
) && python score/score_af3_metrics.py --sources "$ALPHAFOLD3_DIR/tasks/sources.tsv" --output "$ALPHAFOLD3_DIR/all-candidates.tsv" &&
python score/filter_af3.py --scores "$ALPHAFOLD3_DIR/all-candidates.tsv" \
  --output "$ALPHAFOLD3_DIR/passed.tsv" --annotated "$ALPHAFOLD3_DIR/final-selection.tsv"
```

## BoltzGen native branch

Use `boltzgen_native/run.py analyse` with one generator output for each scaffold and a separate output directory. Use `boltzgen_native/run.py select` with four repeated `--source` flags pointing to the four analysed directories. Those results use the native workflow's metrics and are reported separately.

# Zero-Shot VHH Developability Scoring with Fable

AbGround used Claude Fable 5.2 to estimate four experimental properties from VHH amino acid sequences. This directory contains the [original prompts](prompts.json), a [standalone inference script](infer.py) and [archived predictions](examples.jsonl) for two VHHs. You can use these files independently of the [structure-based scoring workflow](../docs/workflow.md).

## Quick start

Run the commands below from the **AbGround repository root** with Python 3.9 or later. The script uses only the standard library.

Preview the first Tm1 prompt for an archived example without an API key.

```bash
python3 fable/infer.py --example VHH_001 --task tm1 --prompt P1
```

By default, the script prints one JSON request body per line and makes no network calls. **The preview includes the full sequence.** Keep previews of private sequences out of shared logs.

To compare all three wordings for a single assay, use `--prompt all`.

```bash
python3 fable/infer.py --example VHH_002 --task bvp --prompt all
```

For your own sequence, set `VHH_SEQUENCE` to the amino acid sequence without a FASTA header. The script removes whitespace, converts letters to uppercase and accepts the 20 standard amino acid letters.

```bash
python3 fable/infer.py --sequence "$VHH_SEQUENCE" --task tonset --prompt P2
```

## Scoring protocol

Each request contains one sequence, one assay definition and one question. The model receives no sample ID, experimental result, worked example or previous answer. The script keeps the system message separate from the user message, which combines the question, assay definition and scoring instructions.

Each assay has three question wordings (`P1`, `P2` and `P3`). The default is `P1`. With `--prompt all`, the script processes the three requests independently in that order and reports each score separately.

| `--task` | Measurement | A higher score predicts |
| --- | --- | --- |
| `tm1` | Midpoint of the first thermal unfolding transition (nanoDSF) | A higher melting temperature |
| `tonset` | Onset of detectable thermal unfolding (nanoDSF) | A higher unfolding onset temperature |
| `tagg` | Onset of detectable aggregation during heating | A higher aggregation onset temperature |
| `bvp` | BVP ELISA signal for nonspecific binding to baculovirus particles | Stronger nonspecific binding |

The model returns an integer from **0 to 100**. The scale represents the expected relative magnitude of the measurement, with 0 for very low, 50 for moderate and 100 for very high. It has no physical units and does not measure confidence. In particular, a high BVP score indicates stronger nonspecific binding, so higher scores do not uniformly imply better developability.

## Archived predictions

Each line in [examples.jsonl](examples.jsonl) contains a `sample_id`, `model`, `sequence` and a `scores` object keyed by task and prompt. The sample IDs `VHH_001` and `VHH_002` are aliases used in this release. Use the sequence to match an example to the [experimental data](../data/VHH_Literature_Retest_and_Prospective_Design.xlsx).

The table shows the archived predictions for `VHH_001`.

| Task | P1 | P2 | P3 |
| --- | ---: | ---: | ---: |
| `tm1` | 62 | 55 | 66 |
| `tonset` | 60 | 63 | 68 |
| `tagg` | 62 | 62 | 62 |
| `bvp` | 32 | 68 | 62 |

The `--example` option reads only the sequence from the selected record. The archived scores never enter the prompt. They are historical model predictions and should be kept separate from experimental measurements.

## Live inference

**Adding `--send` transmits the full sequence to the selected service and may incur charges.** Use only sequences you have permission to share with that service. With `--prompt all`, one assay requires three API calls.

The study used `claude-fable-5-2` through OneFast with the service's default sampling parameters. To use the same route, set `FABLE_API_KEY` in your environment and specify the OneFast API root explicitly.

```bash
python3 fable/infer.py --example VHH_002 --task tagg --prompt P2 \
  --base-url https://api.onefast.ai --model claude-fable-5-2 --send
```

| API root | Environment variable |
| --- | --- |
| `https://api.anthropic.com` (script default) | `ANTHROPIC_API_KEY` |
| `https://api.onefast.ai` (study route) or another custom HTTPS endpoint compatible with the Messages API | `FABLE_API_KEY` |

Check that your endpoint and account support the requested model. Use `--model` to select another available model and record that change when comparing results.

Each successful request prints one JSON object with `model`, `task`, `prompt` and `score`. Live calls generate new predictions, which can differ from the archived scores even with the same model and prompt.

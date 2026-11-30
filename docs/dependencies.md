# Runtime dependencies

The CPU environment specifies Python, NumPy and Biopython for local data preparation and analysis. Generation, packing and scoring use external programs, model weights and databases. Configure the stages you plan to run using the environment variables below. Stage-specific Python interpreters default to the Python that launched the entry point. [CPU environment](../env/cpu.yml) · [Path definitions and defaults](../runtime.py)

Each tool's YAML lists its packages directly under `environment_requirements`, with Python versions and external commands where applicable. The `source` entries identify the upstream manifest or release scripts used for that list. A package value of `null` means no version constraint is specified there. The `runtime` and `additional_runtimes` fields give historical observations, including any versions that varied with the backbone generator. [Environment records](../env/historical/)

| Stage | External software and inputs | Environment variables |
| --- | --- | --- |
| [BoltzGen generation and native analysis](../env/historical/boltzgen.yaml) | BoltzGen CLI and model cache | `BOLTZGEN_EXE`, `BOLTZGEN_CACHE` |
| [PPIFlow](../env/historical/ppiflow.yaml) | PPIFlow checkout, interpreter and nanobody weights | `PPIFLOW_REPO`, `PPIFLOW_PYTHON`, `PPIFLOW_WEIGHTS` |
| [RFAntibody](../env/historical/rfantibody.yaml) | RFAntibody checkout and its `rfdiffusion` executable | `RFANTIBODY_REPO`, `RFANTIBODY_EXE` |
| [IgGM](../env/historical/iggm.yaml) and [backbone repair](../env/historical/pdbfixer.yaml) | IgGM checkout and interpreter. Repair uses an interpreter with PDBFixer and OpenMM. | `IGGM_REPO`, `IGGM_PYTHON`, `PDBFIXER_PYTHON` |
| [ProteinMPNN and SolubleMPNN](../env/historical/proteinmpnn.yaml) | Shared ProteinMPNN checkout and interpreter. The weight directories default to `vanilla_model_weights/` and `soluble_model_weights/` in that checkout. | `PROTEINMPNN_REPO`, `PROTEINMPNN_PYTHON`, `PROTEINMPNN_WEIGHTS`, `SOLUBLEMPNN_WEIGHTS` |
| [AntiB‑MPNN](../env/historical/antibmpnn.yaml) | AntiB‑MPNN checkout with its sequence model and interpreter | `ANTIBMPNN_REPO`, `ANTIBMPNN_PYTHON` |
| [Side-chain packing](../env/historical/ligandmpnn.yaml) | LigandMPNN checkout with the side-chain packing weights and a CUDA-enabled PyTorch interpreter | `LIGANDMPNN_REPO`, `LIGANDMPNN_PYTHON` |
| [Silent archive tools](../env/historical/silent_tools.yaml) | silent_tools commands and an interpreter for the archive utilities | `SILENT_TOOLS_DIR`, `SILENT_PYTHON` |
| [Rosetta](../env/historical/rosetta.yaml) | MPI launcher, RosettaScripts, DAlphaBall and the PSIPRED runner | `MPI_RUN`, `ROSETTA_EXE`, `DALPHABALL_EXE`, `PSIPRED_EXE` |
| [AlphaFold 2 initial guess](../env/historical/af2.yaml) | Initial-guess fork, Multimer v2 model 3 weights, PyRosetta and silent_tools | `AF2_REPO`, `AF2_PYTHON`, `AF2_DATA_DIR`, `SILENT_TOOLS_DIR` |
| [AlphaFold 3](../env/historical/af3.yaml) | AlphaFold 3 checkout and interpreter, model parameters, genetic databases and PDB database file | `AF3_REPO`, `AF3_PYTHON`, `AF3_WEIGHTS`, `AF3_DATABASES`, `AF3_PDB_DATABASE` |

Use `python env/check_env.py --stage STAGE` to check the configured paths and available runtime probes for one stage. Repeat `--stage` to check several stages together or add `--files-only` for path and file checks. [Environment checker](../env/check_env.py)

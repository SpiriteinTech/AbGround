# AbGround — IL7RA VHH Design Benchmark

This release contains the code, inputs, and archived scores for the IL‑7Rα (IL7RA) VHH benchmark. It covers four backbone generators and three sequence design methods across four starting VHH frameworks. The BoltzGen native branch has its own analysis and selection.

1. Target structure, starting frameworks, hotspot and CDR definitions. [IL7RA inputs](configs/IL7RA/README.md)
2. Stage entry points, file formats and selection rules. [Workflow](docs/workflow.md)
3. Software, weights, databases and path configuration by stage. [Dependencies](docs/dependencies.md)
4. Evaluation records, field definitions and the archive checksum. [Archived scores](data/README.md)

| Directory | Contents |
| --- | --- |
| [`configs/`](configs/) | Target and framework structures, hotspot and CDR definitions, and model-specific inputs |
| [`generate/`](generate/), [`mpnn/`](mpnn/) | Backbone generation, IgGM backbone repair, and sequence design |
| [`packing/`](packing/), [`score/`](score/) | Sequence backfill, side-chain packing, silent conversion, scoring, and selection |
| [`boltzgen_native/`](boltzgen_native/) | Native BoltzGen refolding, analysis, merging, and selection |
| [`data/`](data/) | IL7RA score archive and checksum |

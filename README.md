# AbGround

**AbGround** is an experimental benchmark designed to evaluate AI-designed single-domain antibodies (VHHs) under standardized wet-lab assay conditions. By combining **independent retrospective reassessment** of published binders with **prospective *de novo* testing**, AbGround provides ground-truth experimental data across binding kinetics, target specificity, and biophysical developability.

The data supporting the findings of this study are available on the Spiritein website at <https://www.spiritein.com/>.

[![Graphical abstract showing independent VHH retesting, prospective IL-7Rα and PD-L1 screens, and kinetic and biophysical comparisons](fig/GA.png)](fig/GA.pdf)

---

## Key Findings

- **Reassessment of published VHHs.** Of 124 VHHs selected for reassessment, **46** yielded a fitted dissociation constant ($K_D$) under our assay conditions. Of those 46, **21** also showed nonspecific signals in the initial screen.
- **Prospective design campaigns.** For IL-7Rα, **9 of 221** selected candidates yielded fitted affinities of **8.8–37.6 nM**. For PD-L1, **none of 105** candidates yielded a reportable affinity.
- **Binding kinetics.** Across published records pooled for IL-7Rα and PD-L1, AI-designed binders had a lower median association rate and a higher median dissociation rate than patent-derived reference molecules. The distributions overlapped.
- **Biophysical properties.** Even among samples with measurable target binding, VHHs varied substantially in thermal stability, heat-induced aggregation and nonspecific binding.

---

## IL-7Rα Design Workflow

The code covers the IL-7Rα (IL7RA) campaign. Starting from four VHH frameworks, we compared four backbone generators paired with three MPNN sequence design methods. We packed side chains and evaluated the designs with Rosetta, AlphaFold 2 and AlphaFold 3.

| Resource | Contents |
| --- | --- |
| [Inputs](configs/IL7RA/README.md) | IL-7Rα structure, VHH frameworks and method-specific configurations |
| [Workflow](docs/workflow.md) | [Backbone generation](generate/), [sequence design](mpnn/), [packing](packing/) and [scoring](score/), plus [BoltzGen’s native sequence design workflow](boltzgen_native/) |
| [Software environments](docs/dependencies.md) | Programs, packages and model weights used at each stage |

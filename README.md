# AbGround

**AbGround** is an experimental benchmark designed to evaluate AI-designed single-domain antibodies (VHHs) under standardized wet-lab assay conditions. By combining **independent retrospective reassessment** of published binders with **prospective *de novo* testing**, AbGround provides ground-truth experimental data across binding kinetics, target specificity, and biophysical developability.

The data supporting the findings of this study are available on the Spiritein website at <https://www.spiritein.com/>.

[![Graphical abstract showing independent VHH retesting, prospective IL-7Rα, PDGFRβ and PD-L1 screens, and kinetic and biophysical comparisons](fig/graphical_abstract.png)](fig/graphical_abstract.pdf)

---

## Key Findings

- **Reassessment of published VHHs.** Of 124 VHHs selected for reassessment, **46** yielded a fitted dissociation constant ($K_D$) under our assay conditions. Of those 46, **21** also showed nonspecific signals in the initial screen.
- **Prospective design campaigns.** For IL-7Rα, **9 of 221** selected candidates yielded fitted affinities of **8.8–37.6 nM**. For PDGFRβ, **8 of 119** selected candidates yielded fitted affinities of **271–9,000 nM**. For PD-L1, **none of 105** candidates yielded a reportable affinity.
- **Binding kinetics.** Across records pooled for IL-7Rα and PD-L1, AI-designed binders had a lower median association rate and a higher median dissociation rate than patent-derived reference molecules. The distributions overlapped.
- **Biophysical properties.** Even among samples with measurable target binding, VHHs varied substantially in thermal stability, heat-induced aggregation and nonspecific binding.

---

## VHH Design Workflow

The code covers the IL-7Rα (IL7RA) and PDGFRβ (PDGFRB) campaigns. Starting from four VHH frameworks per target, we compared four backbone generators paired with three MPNN sequence design methods. We packed side chains and evaluated the designs with Rosetta, AlphaFold 2 and AlphaFold 3.

| Resource | Contents |
| --- | --- |
| [IL-7Rα inputs](configs/IL7RA/README.md) | IL-7Rα structure, VHH frameworks and method-specific configurations |
| [PDGFRβ inputs](configs/PDGFRB/README.md) | PDGFRβ structure, VHH frameworks and method-specific configurations |
| [Workflow](docs/workflow.md) | [Backbone generation](generate/), [sequence design](mpnn/), [packing](packing/) and [scoring](score/), plus [BoltzGen’s native sequence design workflow](boltzgen_native/) |
| [Software environments](docs/dependencies.md) | Programs, packages and model weights used at each stage |
| [Computational scores](data/README.md) | Archived scores for IL-7Rα and PDGFRβ |

---

## Zero-Shot VHH Developability Scoring

We evaluated how well Claude Fable 5.2 could estimate four experimental properties from a VHH amino acid sequence and an assay description. Each prompt asked about one property and included no labeled examples.

| Property | Description |
| --- | --- |
| Tm1 | Midpoint of the first thermal unfolding transition |
| Tonset | Temperature at which thermal unfolding becomes detectable |
| Tagg | Temperature at which aggregation becomes detectable during heating |
| BVP | Nonspecific binding to baculovirus particles in an ELISA |

The [Fable scoring guide](fable/README.md) explains how to preview the original prompts, run the standalone inference script and interpret the archived predictions for two VHHs.

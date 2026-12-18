# Published reference results (collected 3 Dec 2026; numbers read from the source text in this session)

Status key: V = number read in the primary source in this session; S = only via a secondary source (needs primary check); P = preprint (not peer reviewed).

## Tsetlin machine family
| Dataset | Result | Model / setting | Source | Status |
|---|---|---|---|---|
| Fashion-MNIST | 94.68% | FPTM, 8000 clauses/class, conv booleanization + augmentation, 1000 epochs | Hnilov, arXiv 2508.08350 (2025) | V, P |
| Fashion-MNIST | 93.19% / 92.18% | FPTM, 20 / 2 clauses/class, conv booleanization | same | V, P |
| Fashion-MNIST | 93.0% | TM Composite (4 specialists) | Granmo, arXiv 2309.04801 (2023) | V, P |
| Fashion-MNIST | 92.5% | CTM + Drop Clause | Sharma et al., AAAI 2023 (arXiv 2105.14506) | V |
| Fashion-MNIST | 89.66% | CoTM, 50 clauses/class | Glimsdal & Granmo, arXiv 2108.07594 | V, P |
| CIFAR-10 | 82.8% | TM Composite toolbox | Grønningsæter et al., arXiv 2406.00704 | V, P |
| CIFAR-10 | 75.1% | TM Composite; also CTM + Drop Clause | 2309.04801; AAAI 2023 | V |
| CIFAR-100 | 52.2% | TM Composite (16K clauses/specialist) | arXiv 2309.04801 | V, P |
| CIFAR-100 | 45.2% | CTM + Drop Clause | AAAI 2023 | V |
| IMDb | 90.15% | FPTM, 1 clause/class | arXiv 2508.08350 | V, P |
| IMDb | 90.25 ± 0.16% | Weighted TM, 25,000 clauses/class | Phoulady et al., arXiv 1911.12607 | V (table snippet), P |
| WoS | none found | — | — | — |
| ALeRCE ZTF | none found (published) | — | — | — |
| Viral genomes | "competitive with BiLSTM" (number to read) | GraphTM | Granmo et al., arXiv 2507.14874 | S |

## Reservoir computing family
| Dataset | Result | Model / setting | Source | Status |
|---|---|---|---|---|
| Fashion-MNIST | 89.13 ± 0.09% | Multi-reservoir ESN, 20 x 1000 units, ridge readout | López-Ortiz et al., Sensors 24(11):3640 (2024), Table 4 | V |
| Fashion-MNIST | 88.70 ± 0.10% | Single ESN, 20,000 units | same | V |
| Fashion-MNIST | ~86% | conv layers + ESN | cited inside Kyutech in-material RC paper | S |
| CIFAR-10 | >60% | deep delayed-feedback reservoir | cited inside Kyutech in-material RC paper | S |
| CIFAR-100 | none found | — | — | — |
| IMDb | 88.46 ± 0.08% / 87.78 ± 0.11% | ESN 5000 units, GloVe-840B inputs, lexicon-mean / mean merging | Cabessa et al., IJCNN 2021 | V |
| WoS | none found | — | — | — |
| ALeRCE ZTF | none found (ESN on MACHO light curves exists: Maat et al., arXiv 1903.05071) | — | — | — |
| Genomes | >90% (dengue serotypes, splice junctions) | ESN | Portland State Univ. MSc thesis (2020) | V (abstract), not peer reviewed |

## Domain reference (not TM, not RC)
| ALeRCE ZTF | balanced hierarchical random forest, 15 classes | Sánchez-Sáez et al., AJ 161:141 (2021) | numbers to take from the TreeTM study |

# 📊 Colombia Air Quality Monitoring Dataset (2020–2025)

| | |
| :--- | :--- |
| **Docs** | [![English](https://img.shields.io/badge/English-EN-blue)](README.md) [![Documentation](https://img.shields.io/badge/docs-guide-blue)](docs/README.md) |
| **Open Science** | [![License: CC BY 4.0](https://img.shields.io/badge/License-CC--BY--4.0-lightgrey.svg)](LICENSE) [![FAIR practices](https://img.shields.io/badge/FAIR-practices%20documented-4db8ff)](FAIR.md) |
| **Code** | [![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-orange.svg)](notebooks/) |
| **Metadata** | [![DCAT-TTL](https://img.shields.io/badge/meta-DCAT%20TTL-brightgreen)](metadata/dcat.ttl) [![JSON Schema](https://img.shields.io/badge/metadata-JSON%20Schema-blue)](metadata/metadata_schema.json) [![Schema.org JSON-LD](https://img.shields.io/badge/metadata-JSON%20LD-orange)](metadata/schemaorg.jsonld) [![Data Package](https://img.shields.io/badge/metadata-Data%20Package-green)](datapackage.json) [![ORCID](https://img.shields.io/badge/metadata-ORCID-ffb6c1)](metadata/identifiers/orcid_ids.txt) |
| **Cite** | [![CITATION.cff](https://img.shields.io/badge/citation-CFF-blue)](CITATION.cff) [![DOI pending](https://img.shields.io/badge/DOI-PLACEHOLDER-lightgrey)](metadata/identifiers/doi.txt) |
| **Release** | [![Status: preparation](https://img.shields.io/badge/status-in%20preparation-orange)](docs/release_checklist.md) [![Hugging Face: planned](https://img.shields.io/badge/Hugging%20Face-planned-yellow)](docs/huggingface.md) |

## 🧭 Overview

This dataset concerns Colombia's air-quality and meteorological monitoring records for 2020–2025. Measurements originate from stations operated by regional and municipal environmental authorities, reported through SISAIRE and consolidated by the Instituto de Hidrología, Meteorología y Estudios Ambientales (IDEAM), as described in the associated manuscript draft, *An open dataset of Colombia's national air-quality monitoring records from 2020 to 2025.*

This GitHub repository contains **yearly samples, station and unit descriptors, documentation, and metadata**. The complete yearly measurement files are intended for a separate **Hugging Face dataset repository: PLACEHOLDER**.

---

## 📚 Table of Contents

1. [Overview](#overview)
2. [File and Structture](#-files-and-structure)
3. [Key Files](#-key-files)
4. [FAIR Statement](#fair-statement)
5. [Citation](#-citation)
6. [License](#license)
7. [Contributing](#-contr})
8. [Contact](#contact)

---

## 📁 Files and Structure

``` text
📦 colombia-air-quality-2020-2025/
├── data/
│   ├── processed/           # Processed-data report and Hugging Face link
│   ├── sampled/             # Six yearly illustrative CSV samples
│   ├── stations_master.csv  # Station descriptors
│   └── units_master.csv     # Unit names and symbols
├── docs/                    # Dictionary, quality and provenance
├── notebooks/               # Sample-only exploration and preparation examples
├── metadata/                # Machine-readable metadata (DCAT, JSON-Schema, etc.)
├── scripts/                 # Reproduction and usage scripts
├── LICENSE                  # Dataset licensing and reuse terms
├── CITATION.cff             # Dataset citation, authors and identifiers
└── README.md                # Project overview, structure and getting started
```

---

## 📂 Key Files

- `docs/*.md`: Essential documentation including `data_dictionary.md`, `methodology.md`, and `quality_report.md`.
- `metadata/*.json|ttl|jsonld`: Machine-readable metadata following FAIR principles (DCAT-TTL, JSON-Schema, and Schema.org).

---

## 🧬 FAIR Statement

This dataset follows the [FAIR Data Principles](https://www.go-fair.org/fair-principles/):

- **Findable**: DOI assigned and metadata indexed in open repositories  
- **Accessible**: Openly licensed under CC-BY 4.0 with no access restrictions  
- **Interoperable**: Provided in standard formats with machine-readable metadata  
- **Reusable**: Includes clear licensing, documentation, and citation guidelines

Machine-readable metadata is available in the [`metadata/`](metadata/) folder.

➡️ See the [`FAIR.md`](FAIR.md) file for a complete FAIR compliance breakdown.

---

## 📖 Citation

Please cite both the dataset and the corresponding paper, the suggested BiBtex entry is the following:

```bibtex
@dataset{colombia_air_quality,
  author = {Rincon-Yanez, Diego and Galvis Lozano, Angela Vanesa and Leon Luque, Julio Cesar and Hernández Hernández, Ana María and Moreno Sánchez, Angela Viviana and Quirama Aguilar, Diego Miguel and Rangel-Navia, Heriberto},
  title  = {Colombia Air Quality Monitoring Dataset (2020–2025)},
  year   = {2026},
  url    = {https://github.com/RYFoR/colombia-air-quality-2020-2025}
}
```

---

## 📜 License

This dataset is shared under the **Creative Commons Attribution 4.0 International (CC BY 4.0)** license. You are free to reuse, adapt, and distribute it with proper attribution.

This project is licensed under the [CC BY 4.0 License](LICENSE).

## 🤝 Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on how to contribute to this project.

This project adheres to a [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this standard.

## 📬 Contact

For questions or collaboration inquiries, contact the dataset curators listed in the [`CITATION.cff`](./CITATION.cff).

If there are any troubles or you have any questions, please open an issue stating the encountered problem. Contributing is always welcome. The [Github repository Issues URL](https://github.com/RYFoR/colombia-air-quality-2020-2025/issues).  And contributing is always welcome. The [Github repository URL](https://github.com/RYFoR/colombia-air-quality-2020-2025).

Happy hacking!! 🖖🖖.

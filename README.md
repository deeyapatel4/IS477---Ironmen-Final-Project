
# Artist and Artwork Representation Across Art Institute of Chicago Exhibitions

**IS 477: Data Management, Curation, and Reproducibility**  
**Fall 2026**  
**Team: Ironmen**

## Contributors

- Jodi Domingo
- Deeya Patel
- Rachel Tseng
- Saint Luan

## Writing Responsibilities

| Person | Name | Assigned Sections |
|---|---|---|
| Person 1 | __________ | Summary, Data Cleaning |
| Person 2 | __________ | Data Profile, Reproducing |
| Person 3 | __________ | Data Quality, Data Integration |
| Person 4 | __________ | Findings, Future Work |
| Everyone | All members | Challenges, Individual Contributions |

## Research Question

How has the representation of artists and artwork classifications changed across documented exhibitions at the Art Institute of Chicago over time?

---

## Summary

**Person 1 | Name: __________**

[Insert completed Summary]

---

## Data Profile

**Person 2 | Name: __________**

[Insert completed Data Profile]

---

## Data Quality

**Person 3 | Name: __________**

[Insert completed Data Quality]

---

## Data Cleaning

**Person 1 | Name: __________**

[Insert completed Data Cleaning]

---

## Data Integration

**Person 3 | Name: __________**

[Insert completed Data Integration]

---

## Findings

**Person 4 | Name: __________**

[Insert Findings introduction]

### Artwork Category Representation

![Artwork Category Representation](results/figures/01_artwork_categories.png)

*Figure 1. Artwork category representation across documented exhibitions.*

[Insert completed writing]

### Artwork Representation Across Decades

![Artwork Categories Across Decades](results/figures/02_artwork_categories_by_decade.png)

*Figure 2. Relative representation of artwork categories across exhibition decades.*

[Insert completed writing]

### Artist Representation

![Artist Representation Across Decades](results/figures/03_artists_by_decade.png)

*Figure 3. Artist and agent representation across exhibition decades.*

[Insert completed writing]

### Artist Birth Periods

![Artist Birth Periods](results/figures/04_artist_birth_periods.png)

*Figure 4. Birth periods of individual artists with known birth years.*

[Insert completed writing]

### Exhibition Coverage and Interpretation

![Exhibition Data Coverage](results/figures/05_exhibition_coverage.png)

*Figure 5. Coverage of exhibition-artwork relationships across decades.*

[Insert completed writing]

### Supporting Analysis Files

- [Analysis Summary](results/analysis/analysis_summary.txt)
- [Artwork Category Counts](results/analysis/artwork_category_counts.csv)
- [Artwork Categories by Decade](results/analysis/artwork_categories_by_decade.csv)
- [Artwork Percentages by Decade](results/analysis/artwork_percentages_by_decade.csv)
- [Artists by Decade](results/analysis/artists_by_decade.csv)
- [Artist Birth Periods](results/analysis/artist_birth_periods.csv)
- [Exhibition Coverage by Decade](results/analysis/exhibition_coverage_by_decade.csv)

---

## Future Work

**Person 4 | Name: __________**

[Insert completed Future Work]

---

## Challenges

### Data Cleaning and Classification Challenges

**Person 1 | Name: __________**

[Insert completed writing]

### Data Acquisition and Reproducibility Challenges

**Person 2 | Name: __________**

[Insert completed writing]

### Data Quality and Integration Challenges

**Person 3 | Name: __________**

[Insert completed writing]

### Analytical and Interpretation Challenges

**Person 4 | Name: __________**

[Insert completed writing]

---

## Reproducing

**Person 2 | Name: __________**

[Insert completed Reproducing section]

---

## Individual Contributions

### Person 1

**Name:** __________

**Technical and Project Contributions:**

[Insert individual contributions]

**Final Report Contributions:** Summary, Data Cleaning, Challenges, and final report review.

### Person 2

**Name:** __________

**Technical and Project Contributions:**

[Insert individual contributions]

**Final Report Contributions:** Data Profile, Reproducing, Challenges, and final report review.

### Person 3

**Name:** __________

**Technical and Project Contributions:**

[Insert individual contributions]

**Final Report Contributions:** Data Quality, Data Integration, Challenges, and final report review.

### Person 4

**Name:** __________

**Technical and Project Contributions:**

[Insert individual contributions]

**Final Report Contributions:** Findings, Future Work, Challenges, and final report review.

---

## Repository Organization

| Location | Description |
|---|---|
| `data/` | Original pilot datasets |
| `data/linked/` | Expanded source datasets |
| `data/supplemental/` | Supplemental agent records and integrity documentation |
| `data/cleaned/` | Cleaned and standardized datasets |
| `data/integrated/` | Integrated exhibition, artwork, and agent datasets |
| `results/` | Data quality assessments and processing reports |
| `results/analysis/` | Analytical tables and numerical findings |
| `results/figures/` | Generated visualizations |

## Supporting Documentation

### Project Documentation

- [Project Plan](ProjectPlan.md)
- [Status Report](StatusReport.md)
- [Data Dictionary](data_dictionary.md)
- [Machine-Readable Metadata](metadata.json)
- [Data Licensing and Attribution](DATA_LICENSE.md)
- [Software License](LICENSE)
- [Software Requirements](requirements.txt)

### Data Acquisition

- [Original Data Acquisition Script](download_data.py)
- [Expanded Data Acquisition Script](download_linked_data.py)
- [Supplemental Agent Acquisition Script](download_missing_agents.py)
- [Original Integration Coverage](overlap_results.txt)
- [Expanded Integration Coverage](linked_overlap_results.txt)
- [Supplemental Acquisition Results](results/supplemental_acquisition.txt)

### Data Quality Assessment

- [Initial Data Quality Script](data_quality.py)
- [Initial Data Quality Results](data_quality_results.txt)
- [Expanded Data Quality Script](data_quality_linked.py)
- [Expanded Data Quality Results](data_quality_linked_results.txt)
- [Supplemental Quality Script](supplemental_quality.py)
- [Supplemental Quality Results](results/supplemental_quality.txt)
- [Accuracy Verification Script](verify_accuracy.py)
- [Accuracy Verification Results](results/accuracy_verification.txt)
- [Accuracy Comparisons](results/accuracy_comparisons.csv)
- [Post-Integration Quality Script](post_integration_quality.py)
- [Post-Integration Quality Results](results/post_integration_quality.txt)

### Data Cleaning and Integration

- [Cleaning Inspection Script](inspect_cleaning.py)
- [Cleaning Inspection Results](cleaning_inspection_results.txt)
- [Data Cleaning Script](clean_data.py)
- [Data Cleaning Results](results/cleaning_results.txt)
- [Data Integration Script](integrate_data.py)
- [Data Integration Results](results/integration_results.txt)

### Cleaned Datasets

- [Cleaned Artworks](data/cleaned/artworks.csv)
- [Cleaned Agents](data/cleaned/agents.csv)
- [Cleaned Exhibitions](data/cleaned/exhibitions.csv)

### Integrated Datasets

- [Exhibition-Artwork Relationships](data/integrated/exhibition_artworks.csv)
- [Integrated Exhibition-Artwork-Agent Dataset](data/integrated/integrated_data.csv)

### Reproducibility and Data Integrity

- [Automated Workflow](run_all.py)
- [Data Verification Script](verify_data.py)
- [Data Integrity Verification Results](results/integrity_verification.txt)
- [Expanded Dataset Checksums](data/linked/checksums.sha256)
- [Supplemental Dataset Checksums](data/supplemental/checksums.sha256)

### Analysis

- [Analysis Script](analyze_data.py)
- [Analysis Summary](results/analysis/analysis_summary.txt)
- [Analysis Tables](results/analysis/)
- [Visualizations](results/figures/)

---

## Data and Software Licensing

The source datasets were obtained from the Art Institute of Chicago API. Applicable source data licenses, attribution requirements, and usage considerations are documented in [DATA_LICENSE.md](DATA_LICENSE.md).

The project's original Python software is covered by the [MIT License](LICENSE), subject to contributor agreement. This software license does not replace the licenses applicable to museum data, artwork descriptions, artwork images, or third-party software dependencies.

---

## References

### Data Sources

Art Institute of Chicago. (n.d.). *Art Institute of Chicago API documentation.* https://api.artic.edu/docs/

Art Institute of Chicago. (n.d.). *Artworks dataset* [Data set]. Art Institute of Chicago API. Expanded data retrieved December 7, 2026, from https://api.artic.edu/api/v1/artworks

Art Institute of Chicago. (n.d.). *Agents dataset* [Data set]. Art Institute of Chicago API. Expanded and supplemental data retrieved December 7, 2026, from https://api.artic.edu/api/v1/agents

Art Institute of Chicago. (n.d.). *Exhibitions dataset* [Data set]. Art Institute of Chicago API. Expanded data retrieved December 7, 2026, from https://api.artic.edu/api/v1/exhibitions

Art Institute of Chicago. (n.d.). *Terms and conditions.* https://www.artic.edu/terms

### Software

Python Software Foundation. (n.d.). *Python* (Version 3.14.2) [Computer software]. https://www.python.org/

The pandas development team. (n.d.). *pandas* [Computer software]. https://pandas.pydata.org/

Requests contributors. (n.d.). *Requests: HTTP for humans* [Computer software]. https://requests.readthedocs.io/

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

### Licensing

Creative Commons. (n.d.). *CC0 1.0 Universal.* https://creativecommons.org/publicdomain/zero/1.0/

Creative Commons. (n.d.). *Attribution 4.0 International.* https://creativecommons.org/licenses/by/4.0/

Open Source Initiative. (n.d.). *The MIT License.* https://opensource.org/license/mit

### Metadata and Data Curation

Schema.org. (n.d.). *Dataset.* https://schema.org/Dataset

Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, Article 160018. https://doi.org/10.1038/sdata.2016.18

---

**Project Repository:** https://github.com/deeyapatel4/IS477---Ironmen-Final-Project

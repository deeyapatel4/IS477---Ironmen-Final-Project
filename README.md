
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
| Person 1 | Jodi Domingo | Summary, Data Cleaning |
| Person 2 | __________ | Data Profile, Reproducing |
| Person 3 | Saint Luan | Data Quality, Data Integration |
| Person 4 | __________ | Findings, Future Work |
| Everyone | All members | Challenges, Individual Contributions |

## Research Question

How has the representation of artists and artwork classifications changed across documented exhibitions at the Art Institute of Chicago over time?

---

## Summary

**Person 1 | Name: Jodi Domingo**

Art museums preserve important cultural and historical information through their collections and exhibitions. However, understanding how artwork and artist representation changes over time requires connecting information from multiple datasets. This project examines the representation of artists and artwork categories across documented exhibitions at the Art Institute of Chicago. Our research question focuses on how this representation has changed over time. The project also demonstrates how data acquisition, quality assessment, cleaning, integration, and documentation can transform disconnected records into a usable dataset for analysis.

We obtained three complementary datasets from the Art Institute of Chicago's public Application Programming Interface (API): artworks, agents, and exhibitions. The artworks dataset contains information about artwork titles, creation dates, classifications, styles, and associated artists. The agents dataset provides information about artists and other entities associated with artworks, including names, birth years, death years, and agent types. The exhibitions dataset contains exhibition titles, dates, and associated artwork identifiers. Connecting these datasets allows us to examine artwork and artist representation within documented exhibitions.

Our initial acquisition strategy independently collected 200 records from each dataset. However, the initial quality assessment and integration attempts revealed that the datasets had limited overlap. Of the 200 exhibitions, 157 did not contain artwork identifiers, and only three exhibitions could be successfully connected across all three datasets. This demonstrated that collecting individual datasets was not sufficient without considering the relationships between their records.

To address this problem, we developed a linked acquisition strategy. We first collected 1,000 exhibition records and used their artwork identifiers to retrieve the corresponding artworks. We then retrieved agents associated with those artworks. An additional acquisition step recovered 74 missing secondary artist records. The final collection contained 1,000 exhibitions, 6,152 artworks, and 1,552 agents.

We evaluated the datasets for accuracy, completeness, timeliness, and consistency before and after integration. Cleaning operations included standardizing identifiers, selecting relevant variables, converting identifier lists into consistent formats, standardizing dates, and preserving missing information. Because approximately 65% of artworks lacked style information, we used the museum's existing broad artwork types as the primary analytical categories while retaining the original classification and style fields.

The final integration produced 6,687 relationship rows, of which 6,312 successfully connected exhibition, artwork, and agent information. This represents a fully matched relationship rate of 94.39%. The historical artwork analysis included 6,433 exhibition-artwork relationships across 179 exhibitions with matched artworks. Prints, photographs, and drawings and watercolors collectively accounted for approximately 69.55% of these relationships. Comparisons across decades also revealed a decreasing proportion of prints and an increasing proportion of photographs within the documented records.

Despite these findings, important limitations remain. Approximately 82% of collected exhibitions lacked artwork identifiers, and the availability of exhibition information varied considerably across decades. Therefore, the results describe the documented subset of exhibitions rather than the museum's complete exhibition history.

The project emphasizes transparency and reproducibility through preserved source datasets, SHA-256 checksums, documented Python scripts, machine-readable metadata, a comprehensive data dictionary, and an automated workflow. These resources allow other researchers to understand the decisions made throughout the project and reproduce the results using the same preserved data. Overall, the project demonstrates the importance of evaluating data quality, addressing integration challenges, and communicating limitations when using historical museum records for research.

---

## Data Profile

**Person 2 | Name: __________**

[Insert completed Data Profile]

---

## Data Quality

**Person 3 | Name: Saint Luan**

### Initial Data Quality 

The original data acquisition came from 200 records from each of the three API endpoints. We examined each dataset for duplicate records, missing values, and variables. From the first integration attempt, the datasets did not have sufficient overlap to create visualizations to answer our key question. Out of the 200 exhibitions, 157, or over 75%, exhibitions had empty artwork identifier lists. The remaining 43 exhibitions were not extremely helpful either as only three exhibitions could be connected to artwork records. These findings show that the individual datasets were not sufficient to base our question on. We needed to ensure the datasets that we are using have the required relationships to provide meaningful connections between agents, artworks, and exhibitions. The acquisition process was redesigned to collect records that are related with museum provided identifiers. 

### Accuracy Before Integration 

We evaluated accuracy by checking for chronological integrity rule violations (checking if data fields had semantic errors such as agent birth years coming after agent death years or exhibition end dates starting before start dates) and comparing with the original museum’s API. There were no records that violated chronological integrity rules. Additionally, there was no mismatch between the datasets and the original museum’s API. The chart below confirms this result with mismatched fields having a value of 0. Therefore, the grade for accuracy is a 5/5. 

| Accuracy Verification Measure| Result| 
| --- | --- |
| Records requested| 20| 
| Records retrieved| 20| 
| Fields compared| 110| 
| Matching fields| 110| 
| Mismatched fields| 0| 
| Failed requests| 0| 
| Field agreement rate| 100%| 

This does not, however, establish that the museum’s original data is error-free or that every record is historically accurate. 

### Completeness Before Integration

Looking at completeness, this dimension was assessed by looking at missing values found in key variables. The chart below shows the number of missing values per variable that is important to answering our research question. 

| Quality Issue | Missing Records|  Percentage| 
|---|---|---|
| Artwork artist references | 368| 5.98%| 
| Artwork classifications| 200| 3.25% | 
| Artwork styles| 3,978| 64.66%| 
| Artwork creation start years| 132| 2.15%| 
| Artwork creation end years| 132| 2.15%| 
| Exhibition artwork references| 820| 82.00%| 
| Exhibition start dates| 8| 0.80%| 
| Exhibition end dates| 36| 3.60%| 
| Combined agent birth years| 279| 17.98%| 
| Combined agent death years| 533| 34.34%|

The chart shows some concerns as 82% of exhibitions do not have any artwork references, making it difficult to connect artworks to exhibitions. Additionally, missing 64.66% of artwork styles means that we cannot rely on the artwork style value to categorize each artwork. Therefore, the grade for completeness is a 3/5 due to important variables having high percentages of missing records. 

### Timeliness Before Integration

Looking at timeliness, this dimension was assessed with API timestamp fields, along with record and source updates. The datasets were all collected on December 7, 2026. The source records contain metadata update dates spanning multiple periods, which shows that records have been updated continuously. Looking at the specific ID “3829” in agents.csv shows the updated_at variable as “2026-12-06T23:41:27-06:00,” highlighting how data has been updated within the last few days, and that the delay between real-world and in the database is short. The grade for timeliness is a 5/5 because there is strong indication that updates occur very frequently. 

### Consistency Before Integration 

Regarding the consistency dimension, we identified no violations in regards to schema or semantic rules. For example, dates always capture dates, for every record, in the same way. Birth dates and death dates for agents are all only in YYYY format. Exhibition_year and Exhibition_decade are also all in YYYY format. The grade for consistency would be a 5/5 due to being very consistent. 

### Post-Integration Data Quality 

After integrating the datasets together, we reviewed the datasets with the same four dimensions of data quality (accuracy, completeness, consistency, and timeliness). Accuracy was achieved because there were no missing or unexpected relationship combinations that occurred. Consistency was met because there were no violations of schema or semantic rules in exhibition-artwork combinations nor in exhibition-artwork-artist combinations. Completeness was high, but not perfect. There was a 100% match rate for exhibition-artwork relationships, but only a 94.39% match rate for relationships that matched across all three datasets. Additionally, missing information remained, as shown in the chart below. 

| Remaining Quality Issue | Count| 
|---|---|
| Exhibition-artwork relationships missing classification| 208| 
| Exhibition-artwork relationships missing style| 4,138| 
| Integrated rows missing artist identifiers| 375| 
| Integrated rows missing artist names| 375| 
| Integrated rows missing birth years| 1,596| 
| Integrated rows missing death years| 2,438| 

The most concerning values here are the exhibition-artwork relationships missing classification and the exhibition-artwork relationships missing style because we would need another way to classify these artworks. Timeliness does not change as post-integration data still relies on the original museum’s API for up-to-date information. Therefore the final grades for data quality post integration are as follows: Accuracy (5/5), Completeness (4/5), Consistency (5/5), and Timeliness (5/5). 

Supporting files:
- [Initial Data Quality Script](data_quality.py)
- [Initial Data Quality Results](data_quality_results.txt)
- [Expanded Data Quality Script](data_quality_linked.py)
- [Expanded Data Quality Results](data_quality_linked_results.txt)
- [Supplemental Quality Results](results/supplemental_quality.txt)
- [Accuracy Verification Results](results/accuracy_verification.txt)
- [Accuracy Comparisons](results/accuracy_comparisons.csv)
- [Post-Integration Quality Results](results/post_integration_quality.txt)


---

## Data Cleaning

**Person 1 | Name: Jodi Domingo**

The data cleaning process was designed to address issues identified during the data quality assessments and prepare the three datasets for successful integration. The main objectives were to improve consistency, standardize relevant variables, preserve important source information, and ensure that all cleaning operations could be reproduced. The cleaning process was implemented using Python and the pandas library.

### Variable Selection and Data Organization

The original API responses contained numerous variables, including administrative metadata, descriptive text, image-related information, and other fields that were not directly relevant to our research question.

The expanded artworks dataset contained 108 columns, the original expanded agents dataset contained 24 columns, and the exhibitions dataset contained 27 columns.

We selected variables that were relevant to artwork representation, artist information, exhibition dates, data integration, and source documentation. This reduced the amount of unnecessary information while making the datasets easier to understand and analyze.

The final cleaned datasets had the following dimensions:

| Dataset | Records | Columns |
|---|---:|---:|
| Artworks | 6,152 | 19 |
| Agents | 1,552 | 10 |
| Exhibitions | 1,000 | 17 |

No source records were removed during cleaning. The original datasets were preserved separately so that researchers could access information that was not included in the cleaned datasets.

### Identifier and Data Type Standardization

The datasets were connected using unique identifiers provided by the museum. Therefore, consistent identifier formats were necessary for successful integration.

Relevant identifiers were standardized using nullable integer data types. This allowed identifiers to be compared consistently across datasets while preserving missing values.

Relevant year fields, including artwork creation years and agent birth and death years, were also standardized using nullable integer data types.

Text fields were standardized by removing unnecessary surrounding whitespace where applicable. These operations improved consistency without changing the original meaning of the records.

### Standardization of Identifier Lists

The exhibition and artwork datasets contained fields that stored multiple identifiers within individual records. For example, an exhibition could contain several artwork identifiers, while an artwork could be associated with multiple artists.

These identifier lists were converted into consistent JSON arrays so that they could be interpreted and expanded during integration.

An important issue identified during the quality assessment was that missing relationships were sometimes represented by empty lists rather than ordinary null values. Standard missing-value checks did not always identify these records.

To address this issue, additional variables were created to indicate whether records contained valid artwork or artist references. Variables were also created to record the number of identifiers associated with each record.

The cleaning results showed that 820 exhibitions lacked artwork references, 368 artworks lacked artist references, and 160 artworks contained multiple artist identifiers.

Identifying these relationships before integration helped ensure that missing information and multiple associations were handled appropriately.

### Artwork Classification Standardization

The original artworks dataset contained multiple fields describing artwork classifications and artistic styles. However, these fields differed in their level of detail and completeness.

The classification field contained 235 distinct nonmissing labels, while the style field contained 149 distinct nonmissing labels. Additionally, 3,978 artworks lacked style information, representing approximately 64.66% of the expanded artworks dataset.

Using artistic styles as the primary analytical variable would therefore have excluded a substantial portion of the collected records.

Instead, we used the museum's existing `artwork_type_title` field to create a standardized analytical variable called `artwork_category`.

Examples of these broad categories include:

- Print
- Photograph
- Drawing and Watercolor
- Textile
- Painting
- Sculpture

Only one artwork lacked a broad artwork category. This record was assigned the category Unknown rather than being given an unsupported classification.

The original classification and style fields were retained to preserve the museum's terminology and support future research.

This approach provided a more complete and consistent basis for comparing artwork representation across exhibitions. However, it does not represent a comprehensive standardization of artistic styles.

### Date Standardization

Exhibition dates were standardized into consistent calendar date formats using the museum's local time zone. The original date values were retained to preserve source information.

Additional variables were created to identify exhibition years and decades. These variables supported comparisons of artwork and artist representation across historical periods.

The cleaning process identified eight exhibitions with missing or invalid start dates and seven exhibitions with start dates after December 7, 2026.

Indicators were created to identify these records. They remained in the cleaned dataset but were excluded from the historical analysis when appropriate.

### Supplemental Agent Records

The initial linked acquisition retrieved 1,478 agent records. During integration, additional artist identifiers were identified that did not have corresponding agent records.

A supplemental acquisition recovered 74 additional agents. These records were assessed separately before being combined with the original expanded agents dataset.

The final cleaned agents dataset contained 1,552 records, including 1,419 agents categorized as individuals.

Missing biographical information was preserved. A total of 279 agents lacked birth years, while 533 lacked death years.

An additional indicator was created to distinguish individual agents from other agent types, allowing the biographical analysis to focus on individual artists with known birth years.

### Cleaning Outcomes and Reproducibility

The cleaning process produced standardized datasets suitable for integration while preserving important source information.

All cleaning operations were implemented programmatically rather than through manual spreadsheet modifications. This allows other researchers to repeat the same transformations using the preserved source datasets.

The cleaned datasets are stored in the `data/cleaned/` directory. The cleaning script, inspection results, cleaning report, and data dictionary provide documentation of the transformations and resulting variables.

### Supporting Files

- [Cleaning Inspection Script](inspect_cleaning.py)
- [Cleaning Inspection Results](cleaning_inspection_results.txt)
- [Data Cleaning Script](clean_data.py)
- [Data Cleaning Results](results/cleaning_results.txt)
- [Data Dictionary](data_dictionary.md)
- [Cleaned Artworks Dataset](data/cleaned/artworks.csv)
- [Cleaned Agents Dataset](data/cleaned/agents.csv)
- [Cleaned Exhibitions Dataset](data/cleaned/exhibitions.csv)

---

## Data Integration

**Person 3 | Name: Saint Luan**

Originally, data integration attempts were unsuccessful for most records because of how the datasets were downloaded independently. In order to fix this issue, we connected data from the three datasets with shared identifiers. 

### Artwork and Exhibition Integration 

The first step was to connect the artworks and exhibitions datasets together. We expanded the artwork_ids field, found in the exhibitions dataset, by creating each exhibition-artwork relationship as a single row. We avoided duplicate records by checking for repeated exhibition-artwork combinations. We then joined the expanded exhibitions records with the cleaned artworks dataset by connecting the artwork identifiers. We used a left join to preserve the expanded relationships when artwork information was missing. In the end, we were able to achieve 6,436 unique exhibition-artwork relationships and these relationships were all matched to artwork records. 

This dataset is stored in data/integrated/exhibition_artworks.csv. 

### Agent and Artwork Integration

The second step was connecting artwork records with agent records. Since some artworks had multiple artists, the artist identifier lists were expanded into single relationship rows (each row contained one artist). The expanded records were then joined with the cleaned agents dataset with agent identifiers. We used join validation to ensure each identifier matched one agent record. During integration, 74 missing secondary artists records were found and a supplemental acquisition found 74 additional agent records, solving this issue. Records that didn’t have artist identifiers were preserved. 

### Final Integration Results

| Measure | Result |
|---|---|
| Unique exhibition-artwork relationships | 6,436 | 
| Matched exhibition-artwork relationships | 6,436 | 
| Exhibitions with matched artworks | 180 |
| Total integrated relationship rows | 6,687 | 
| Fully matched relationship rows | 6,312 | 
| Rows without artist references | 375 | 
| Rows with unresolved artist identifiers | 0 | 
| Exhibitions with fully matched relationships | 176 |
| Fully matched unique artworks | 5,784 | 
| Fully matched unique agents | 1,552 | 
| Fully matched relationship rate | 94.39% | 

The final integrated dataset is stored in data/integrated/integrated_data.csv. The 94.39% match rate does not refer to all exhibitions, instead it refers to the integrated relationship rows. Out of the 1,000 exhibitions, and 180 exhibitions containing artwork references, 176 of them have at least one fully matched agent-artwork-exhibition relationship. The integration process has greatly aided in being able to use the datasets to solve our research question. 

Supporting files:
- [Expanded Data Acquisition Script](download_linked_data.py)
- [Supplemental Agent Acquisition Script](download_missing_agents.py)
- [Data Integration Script](integrate_data.py)
- [Data Integration Results](results/integration_results.txt)
- [Exhibition-Artwork Relationships](data/integrated/exhibition_artworks.csv)
- [Integrated Exhibition-Artwork-Agent Dataset](data/integrated/integrated_data.csv)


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

**Person 1 | Name: Jodi Domingo**

One of the main challenges was determining how to standardize artwork information when the original classification and style fields contained numerous distinct labels and substantial missing information. Approximately 65% of artworks lacked style information, making a comprehensive style-based analysis difficult. Rather than assigning unsupported classifications, we used the museum's existing broad artwork types as the primary analytical categories. The original classification and style fields were preserved for transparency and future research. Another challenge involved standardizing identifier lists and distinguishing empty lists from ordinary missing values. These operations were necessary because exhibitions and artworks could contain multiple associated identifiers. Addressing these issues required balancing analytical usability with the preservation of original source information and ensuring that all cleaning decisions could be documented and reproduced.

### Data Acquisition and Reproducibility Challenges

**Person 2 | Name: __________**

[Insert completed writing]

### Data Quality and Integration Challenges

**Person 3 | Name: Saint Luan**

Data quality had minimum issues as accuracy, timeliness, and consistency achieved a 5/5. The only problems were that some important values were missing from fields such as exhibition artwork references and artwork styles. This makes it difficult to compare artwork styles across exhibitions due to so many missing values. We were able to work around this issue by comparing different fields such as artwork category, artists by decade, and the birth period of the artists. 

Data integration created a few challenges. The first one was that the initial integration showed some referenced artists were not found in the collected agents dataset. To fix this issue, we launched a supplemental acquisition to retrieve 74 additional agent records. Other challenges included 375 integrated relationship rows still missing artist references. This challenge could not be overcome as missing information cannot be found if it was not present in the original source. 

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

**Name:** Jodi Domingo

**Project Responsibilities and Contributions:**

- Collected and organized the original and expanded datasets from the Art Institute of Chicago API.
- Developed the linked data acquisition strategy to improve overlap between datasets.
- Implemented data cleaning and standardization procedures for the artworks, agents, and exhibitions datasets.
- Addressed inconsistent identifier formats, missing relationships, and artwork classification challenges.
- Organized the final report template and coordinated the distribution of writing responsibilities.
- Contributed to the project plan, status report, and final project documentation.

**Final Report Contributions:** Summary, Data Cleaning, Data Cleaning and Classification Challenges, and final report review.

### Person 2

**Name:** __________

**Project Responsibilities and Contributions:**

[Insert individual contributions]

**Final Report Contributions:** Data Profile, Reproducing, Challenges, and final report review.

### Person 3

**Name:** Saint Luan

**Project Responsibilities and Contributions:**

- Reviewed data against all four quality dimensions (accuracy, completeness, timeliness, and consistency) 
- Examined duplicate records, missing values, and relationship completeness 
- Revised record linkage strategy from integration challenges 
- Reviewed relationships between agents, artworks, and exhibitions 
- Reviewed integration results, data quality from pre- and post-integration, and documented any limitations remaining 


**Final Report Contributions:** Data Integration, Data Quality, Data Quality and Integration Challenges, and final report review. 

### Person 4

**Name:** __________

**Project Responsibilities and Contributions:**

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

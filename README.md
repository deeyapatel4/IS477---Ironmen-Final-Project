
# Artist and Artwork Representation Across Art Institute of Chicago Exhibitions

**IS 477 Fall 2026**  
**Team: Ironmen**

## Members and Responsibilities
| Name | Assigned Sections |
|---|---|
| Jodi Domingo | Summary, Data Cleaning |
| Deeya Patel | Data Profile, Reproducing |
| Saint Luan | Data Quality, Data Integration |
| Rachel Tseng | Findings, Future Work |
| Everyone | Challenges, Individual Contributions |

## Research Question

How has the representation of artists and artwork classifications changed across documented exhibitions at the Art Institute of Chicago over time?

---

## Summary

**Jodi Domingo**

Art museums preserve valuable cultural and historical information through their collections and exhibitions. However, understanding how the representation of artworks and artists changes over time requires connecting information from different datasets. Our project examines how artists and artwork categories are represented across exhibitions at the Art Institute of Chicago and how this representation has changed over time. Throughout the project, we applied concepts learned in class, including data acquisition, quality assessment, cleaning, integration, documentation, and reproducibility.

We collected three complementary datasets from the Art Institute of Chicago's public Application Programming Interface (API): artworks, agents, and exhibitions. The artworks dataset provides information about artwork titles, creation dates, classifications, styles, and associated artists. The agents dataset contains information such as artist names, birth years, death years, and agent types. The exhibitions dataset provides exhibition titles, dates, and associated artwork identifiers. Integrating these datasets allows us to examine relationships between artworks, artists, and exhibitions that would not be available from any individual dataset.

Initially, we collected 200 records independently from each dataset. During our data quality assessment and integration attempts, we discovered that the datasets had very little overlap. Of the 200 exhibitions, 157 lacked artwork identifiers, and only three exhibitions could be successfully connected across all three datasets. This highlighted the importance of assessing data completeness and integration feasibility before proceeding with analysis.

To address this issue, we revised our data acquisition strategy. We first collected 1,000 exhibition records and used their artwork identifiers to retrieve the corresponding artworks. We then used the artist identifiers associated with those artworks to collect agent records. An additional acquisition step recovered 74 missing secondary artist records. Our final collection contained 1,000 exhibitions, 6,152 artworks, and 1,552 agents. This process demonstrated the iterative nature of the data lifecycle, as findings from our quality assessment required us to revisit the acquisition stage.

We assessed data quality before and after integration using the four dimensions discussed in class: accuracy, completeness, timeliness, and consistency. Our cleaning process included standardizing identifiers and dates, selecting relevant variables, and converting identifier lists into consistent formats. Since approximately 65% of artworks lacked style information, we used the museum's broader artwork types for our analysis while preserving the original classification and style information.

The final integrated dataset contained 6,687 relationship rows, with 6,312 successfully connecting exhibition, artwork, and agent information, resulting in a 94.39% match rate. Our historical artwork analysis included 6,433 exhibition-artwork relationships across 179 exhibitions. Prints, photographs, and drawings and watercolors accounted for approximately 69.55% of these relationships. Comparisons across recent decades showed a decreasing proportion of prints and an increasing proportion of photographs within the collected records.

Despite these findings, approximately 82% of the collected exhibitions lacked artwork identifiers, and data coverage varied considerably across decades. These limitations may introduce bias and prevent us from generalizing our findings to the museum's entire exhibition history.

To support transparency and reproducibility, we preserved the original datasets, generated SHA-256 checksums, documented our Python scripts, and created machine-readable metadata, a data dictionary, and an automated workflow. These resources support the FAIR data principles and allow other researchers to understand, reproduce, and reuse our work. Overall, this project demonstrates how effective data curation can improve the usability of incomplete datasets while recognizing the limitations that remain.

---

## Data Profile

**Deeya Patel**

### Data Sources and Project Motivation

We used three datasets from the Art Institute of Chicago's public API for our project: artworks, agents, and exhibitions. We selected these datasets to examine how the representation of artists and artwork classifications has changed across exhibitions over time.

Each dataset provides a different perspective on the museum's history. Artworks provide information about what was exhibited, agents identify the people and entities associated with those artworks, and exhibitions establish when they were displayed. Connecting these datasets through shared identifiers allows us to explore historical patterns that would be difficult to identify using any one dataset alone.

### Artworks Dataset

**Source:** [Art Institute of Chicago Artworks API](https://api.artic.edu/api/v1/artworks)

The artworks dataset contains descriptive information about individual artworks, including their associated artists, creation dates, classifications, and geographic origins.

Our initial collection contained 200 records. After revising our acquisition strategy, we collected 6,152 records with 108 columns.

The following variables were particularly relevant to our research:

| Variable | Description |
|---|---|
| `id` | Unique artwork identifier |
| `title` | Artwork title |
| `artist_id` | Primary artist identifier |
| `artist_ids` | List of associated artist identifiers |
| `artist_title` | Primary artist name or title |
| `date_start` | Beginning year of artwork creation |
| `date_end` | Ending year of artwork creation |
| `artwork_type_title` | Broad artwork type |
| `classification_title` | Museum-provided artwork classification |
| `style_title` | Museum-provided artistic style |
| `department_title` | Associated museum department |
| `place_of_origin` | Recorded geographic origin |

After cleaning, we retained all 6,152 records and reduced the dataset to 19 columns. We also created derived variables, including `artwork_category`, `artist_count`, and `has_artist_reference`, to support integration and analysis.

This dataset provides the foundation for comparing artwork categories across exhibitions and historical periods.

### Agents Dataset

**Source:** [Art Institute of Chicago Agents API](https://api.artic.edu/api/v1/agents)

The agents dataset contains information about individuals and other entities associated with artworks. An important distinction is that an agent does not always represent an individual artist. Agents can also represent organizations, cultures, schools, and collaborative groups.

We initially collected 200 records. Our expanded acquisition retrieved 1,478 records, followed by an additional 74 agents identified as missing during integration. The final cleaned dataset contains 1,552 records and 10 columns.

| Variable | Description |
|---|---|
| `id` | Unique agent identifier |
| `title` | Agent name or title |
| `is_artist` | Museum-provided artist indicator |
| `agent_type_title` | Type of agent |
| `birth_date` | Recorded birth year |
| `death_date` | Recorded death year |
| `is_individual` | Derived indicator identifying individual agents |

Of the 1,552 agents, 1,419 were categorized as individuals. Distinguishing individuals from other agent types was necessary to avoid misleading conclusions about artist representation.

This dataset also provides biographical information that is not fully available in the artworks dataset. It allows us to examine the representation of distinct agents and explore birth periods among individual artists with known birth years.

Missing birth and death years were preserved rather than estimated. Although this limits the scope of our biographical analysis, it prevents unsupported information from being introduced into the dataset.

### Exhibitions Dataset

**Source:** [Art Institute of Chicago Exhibitions API](https://api.artic.edu/api/v1/exhibitions)

The exhibitions dataset contains information about exhibitions documented by the museum, including their titles, dates, statuses, and associated artworks.

Our initial collection contained 200 records. The expanded dataset contains 1,000 records and 27 columns. After cleaning, all 1,000 records were retained, with 17 columns remaining.

| Variable | Description |
|---|---|
| `id` | Unique exhibition identifier |
| `title` | Exhibition title |
| `aic_start_at` | Exhibition start date |
| `aic_end_at` | Exhibition end date |
| `status` | Museum-provided exhibition status |
| `artwork_ids` | List of associated artwork identifiers |
| `exhibition_year` | Derived exhibition year |
| `exhibition_decade` | Derived exhibition decade |
| `artwork_count` | Number of associated artwork identifiers |
| `has_artwork_reference` | Indicator of whether artwork references exist |

Exhibition dates allow us to place artworks and their associated artists within specific historical periods.

However, 820 of the 1,000 exhibitions do not contain artwork identifiers. We preserved these records to maintain the original data, but they cannot directly contribute to our artwork representation analysis because the necessary relationships are missing.

### Data Acquisition and Dataset Relationships

Our original acquisition strategy involved independently downloading 200 records from each API endpoint. Although each dataset contained useful information, we discovered that there was not enough overlap between their identifiers to support meaningful integration.

This showed us that collecting more data would not necessarily solve the problem. Instead, we needed to collect data based on the relationships between records.

We revised our acquisition process using the following steps:

1. Retrieve 1,000 exhibition records.
2. Extract artwork identifiers from those exhibitions and retrieve the corresponding artworks.
3. Extract artist identifiers from the artworks and retrieve the associated agents.
4. Retrieve an additional 74 missing agents identified during integration.

The expanded and supplemental datasets were collected on December 7, 2026.

The relationship between the datasets can be represented as:

**Exhibitions → Artwork IDs → Artworks → Artist IDs → Agents**

This approach improved the overlap between datasets by collecting related records rather than independent samples. It also established the connections needed to answer our research question.

### Data Structure and Storage

The museum API returns data in JSON format. We used Python to retrieve the records and convert them into CSV files. CSV was selected because it is widely supported and can easily be accessed through Python, spreadsheet software, and other analytical tools.

Some fields contain multiple identifiers within a single record. For example, an exhibition may contain several artworks, and an artwork may be associated with multiple artists. These identifiers were preserved as JSON arrays within the CSV files and expanded into individual relationship rows during integration.

We organized our repository according to the different stages of the data curation process.

| Directory | Purpose |
|---|---|
| `data/` | Original 200-record pilot datasets |
| `data/linked/` | Expanded source datasets |
| `data/supplemental/` | Additional agent records and requested identifiers |
| `data/cleaned/` | Cleaned and standardized datasets |
| `data/integrated/` | Integrated relationship datasets |
| `results/` | Data quality assessments and processing reports |
| `results/analysis/` | Analytical summaries and tables |
| `results/figures/` | Generated visualizations |

Rather than overwriting the original datasets, we preserved each stage separately. This supports data provenance by allowing researchers to trace how the data was acquired, transformed, and used throughout the project.

Our data dictionary documents the cleaned, integrated, and analytical datasets, including variable names, definitions, data types, and derived fields.

### Data Lifecycle

Our project follows the data lifecycle through planning, acquisition, quality assessment, cleaning, integration, analysis, documentation, and preservation.

We began by defining our research question and identifying relevant datasets. After acquiring the initial records, we assessed their quality and discovered missing information, inconsistent formats, and limited overlap between datasets.

These findings required us to return to the acquisition stage and develop a linked collection strategy. Once the necessary records were collected, we standardized the data, integrated the datasets using museum-provided identifiers, and generated analytical summaries and visualizations.

We documented and preserved our work through GitHub, a data dictionary, machine-readable metadata, licensing information, SHA-256 checksums, and an automated workflow.

One of our main takeaways was that the data lifecycle is not always linear. Quality issues identified during later stages can require researchers to revisit earlier decisions. Assessing data quality throughout the project helped us develop a more reliable and reproducible dataset.

### FAIR Data Principles

We incorporated the FAIR data principles to make our project easier for other researchers to discover, access, understand, and reuse.

- **Findability:** Our GitHub repository uses descriptive file names, a data dictionary, and machine-readable metadata to help users locate and understand project resources.
- **Accessibility:** Datasets, scripts, and documentation are available through the repository, subject to applicable licensing and access conditions.
- **Interoperability:** CSV files, standardized identifiers, consistent date formats, JSON arrays, and Schema.org metadata allow the data to be used across different tools and systems.
- **Reusability:** Documented software dependencies, automated workflows, preserved source data, integrity verification, and licensing information support future research and reproduction.

Although these practices do not guarantee complete FAIR compliance, they improve the transparency and usability of our project.

### Legal and Ethical Considerations

According to the Art Institute of Chicago's API documentation, relevant museum metadata is available under the CC0 1.0 license, while artwork descriptions are subject to CC BY 4.0. The data also remains subject to applicable museum terms and conditions.

We acknowledge the Art Institute of Chicago as our data source and document the applicable data licenses in `DATA_LICENSE.md`. Our original Python software is documented separately under the MIT License, subject to contributor agreement.

Our project focuses on museum metadata rather than artwork images. We did not download image files because the availability of an image identifier or URL does not automatically grant permission to reproduce the image.

We also considered the ethical implications of working with incomplete historical records. Missing artist information, exhibition relationships, and artistic styles were not replaced with invented values.

Because our analysis depends on the information available through the museum's API, our findings should be interpreted as patterns within the collected records rather than a complete representation of the museum's exhibition history.

### Supporting Files

- [Project Plan](ProjectPlan.md)
- [Status Report](StatusReport.md)
- [Initial Data Acquisition](download_data.py)
- [Linked Data Acquisition](download_linked_data.py)
- [Supplemental Agent Acquisition](download_missing_agents.py)
- [Data Dictionary](data_dictionary.md)
- [Machine-Readable Metadata](metadata.json)
- [Data License](DATA_LICENSE.md)
- [Software License](LICENSE)


---

## Data Quality

**Saint Luan**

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

Name: Rachel Tseng
Sections: Findings and Future Work
Findings
I analyzed the dataset on the representation of artwork and artists of the Art Institute of Chicago. There were missing start dates and exhibitions found after December 7, 2026. This analysis resulted in 6,433 relationships between exhibitions and artwork throughout the 179 exhibitions. There were specifically 6,309 artist relationships and 1,550 agents matched relationships.
Artwork Category Representation
Prints (24.9%), photographs (23.4%), drawing and watercolor (21.3%), textile (9.7%), and painting (4.3%) were the most represented artwork categories.
Artwork
Relationship Count
Percentage
Print
1,602
24.90%
Photograph
1,501
23.33%
Drawing and Watercolor
1,371
21.31%
Textile
625
9.72%
Painting
278
4.32%
Other
1,056
16.41%

The top three artwork categories (prints, photographs, and drawings and watercolors) made up 69.55% of the analyzed artwork relationships.
Figure 1: Artwork Category Representation
results/figures/01_artwork_categories.png
Artwork Representation Across Decades
When analyzing between the different decades, there were comparisons and differences revealed. Prints were about 43.3% of the artworks relationships in the 2000s, but this decreased to about 27.1% in the 2010s. This decreased even more to about 15.5% in the 2020s. Photographs increased from 0.9% (2000s) to 26.1% (2010s) to 27.2% (2020s). Drawings and watercolors was more variant with 24.3% (2000s) to 15.8% (2010s) to 33.9% (2020s).
This shows the representation across decades that there are certain trends with specific artwork categories like decreases in prints and increases of photographs representation throughout the decades. But this doesn’t exactly establish that intentionally changed its exhibition priorities.
Figure 2: Artwork Categories Across Decades
results/figures/02_artwork_categories_by_decade.png
Artist Representation
The 2010s was the decade that had the most unique matched agents with 962. The 2020s had 608 and the 2000s had 239. Through analysis, we noticed that earlier decades had less matched agents than the later decades. We decided, however, that agent records represents individuals and organizations so the counts shouldn’t be interpreted as numbers of individuals artists.
Figure 3: Artist Representation Across Decades
results/figures/03_artists_by_decade.png
Artist Birth Periods
The analysis on the birth periods had 1,266 unique individual artists with birth years available in the data set. Out of the 1,266, 36.9% or 468 artists were born between 1900 and 1949. 20.3% or 257 artists were born between 1850 and 1899. Integrating the agents dataset allows results of biographical information separate from information that could be found from the exhibition and artwork records.
Figure 4: Artist Birth Periods
results/figures/04_artist_birth_periods.png
Exhibition Coverage and Interpretation
Out of 985 exhibitions collected, only 18.17% or 179 exhibitions had matched artworks. This was different across decades. It seemed to have increased through time with 9.36% (2000s), 31.75% (2010s), and 39.56% (2020s). These influence the number and types of artworks and artists that can be used for analysis. These findings show the difference in representation across the exhibitions but because the data coverage is incomplete, this cannot be said for certain.
Figure 5: Exhibition Data Coverage
results/figures/05_exhibition_coverage.png
Supporting files:
results/analysis/analysis_summary.txt
results/analysis/artwork_category_counts.csv
results/analysis/artwork_categories_by_decade.csv
results/analysis/artwork_percentages_by_decade.csv
results/analysis/artists_by_decade.csv
results/analysis/artist_birth_periods.csv
results/analysis/exhibition_coverage_by_decade.csv
Future Work
Expanding Exhibition Coverage
A big limitation and challenge was that there were many artwork identifiers missing. We only had 180 out of the 1,000 collected exhibitions available, which limited the analysis we could perform. Future research we would like to do is collect exhibition records to analyze through exhibition catalogs, archives, or other museum documentations and records. This, however, doesn’t eliminate coverage bias so we would want to investigate why some exhibitions in the dataset don’t have artwork references and how to eliminate that factor.
Incorporating More Data Sources
The different datasets that we used came from the same museum API. This was helpful because they all had information that connected well and were complementary, because they share the same institutional source. Despite this, there could be external artists bias or information that is missing. Incorporating different data sources will ensure that data covers all aspects. An addition of sources could provide more information that we are currently missing from the dataset like biographical information, classifications, and more context to the data. 
Improving Artwork Classification
We used a lot of different broad artwork types because most of the artworks (about 65%) didn’t have much information. This helped us categorize the types but forced us to lose information and details of the artist and historical styles. For the future, we would like to develop a better and more documented classification mapping that connects the classifications to the artistic categories. This would be based on information like already established terminology, rules, and subject expertise. 
Improving Artist Biographical Information

The dataset contains a lot of missing birth and death years. Like mentioned in the suggestion for future work of incorporating more data sources, with more datasets would lead to more information to fill the missing gaps. More information should be accompanied by source attribution and appropriate quality checks. There should also be a distinction between the original data information and the new information so there isn’t confusion for users on where data is coming more. With more information in a biographical dataset would give a better analysis of the artist generations and historical characteristics.
Addressing Bias
Throughout our project, we found a few differences in the exhibition coverage across decades. Earlier decades had less matched exhibition-artwork relationships than the later decades. These differences had variations in factors like documentation and acquisition practices. We didn’t address the bias and causes of these differences throughout our project. Another section we could add in future work could be investigations of these differences. We would see the relationship between exhibitions dates and completeness of metadata. Another option could also be sensitive analysis to see if there are patterns that are different for periods with more similar coverage. This would help distinguish patterns from the records from patterns that may be influenced by missing information.
Expanding Accuracy Assessment
We compared 20 records and 110 fields in this project against the museum API. We found that all of the sampled fields matched. Some future work that we could do is increasing sample size, looking at different fields, and comparing records with other sources. This would allow us to analyze the accuracy of the acquisition process and reliability of the metadata.

---

## Data Cleaning

**Jodi Domingo**

The data cleaning process addressed issues identified during our data quality assessments and prepared the three datasets for integration. Our main goals were to improve consistency, standardize relevant variables, preserve original information, and ensure that the cleaning process was reproducible. All cleaning operations were performed using Python and the pandas library.

### Variable Selection and Data Organization

The original API responses contained many variables, including administrative metadata, descriptive text, and image-related information that were not directly relevant to our research question.

The expanded artworks dataset contained 108 columns, the original expanded agents dataset contained 24 columns, and the exhibitions dataset contained 27 columns.

We selected variables related to artwork representation, artist information, exhibition dates, data integration, and source documentation. Removing unnecessary columns made the datasets easier to understand, manage, and analyze.

The final cleaned datasets had the following dimensions:

| Dataset | Records | Columns |
|---|---:|---:|
| Artworks | 6,152 | 19 |
| Agents | 1,552 | 10 |
| Exhibitions | 1,000 | 17 |

No source records were removed during cleaning. We preserved the original datasets separately to maintain access to information that was not included in the cleaned versions.

### Identifier and Data Type Standardization

Since the datasets were connected using unique identifiers provided by the museum, consistent data types were important for successful integration.

We converted relevant identifiers and year fields into nullable integers. This allowed numerical values to be stored consistently while preserving missing information. These fields included artwork identifiers, artist identifiers, artwork creation years, and agent birth and death years.

We also removed unnecessary whitespace from text fields where applicable. These operations improved data consistency without changing the meaning of the original records.

### Standardization of Identifier Lists

The exhibitions and artworks datasets contained fields with multiple identifiers. For example, an exhibition could contain several artworks, and an artwork could be associated with multiple artists.

We converted these lists into consistent JSON arrays so they could be processed and expanded during integration.

One issue identified during our quality assessment was that missing relationships were sometimes represented by empty lists rather than null values. As a result, standard missing-value checks did not always detect them.

To address this issue, we created variables that identified whether a record contained artwork or artist references and counted the number of associated identifiers.

Our results showed that:

- 820 exhibitions lacked artwork references.
- 368 artworks lacked artist references.
- 160 artworks contained multiple artist identifiers.

Identifying these relationships before integration helped us properly handle missing information and records with multiple associations.

### Artwork Classification Standardization

The artworks dataset contained several fields describing artwork types, classifications, and artistic styles. However, these fields varied in their level of detail and completeness.

The classification field contained 235 distinct nonmissing labels, while the style field contained 149. Additionally, 3,978 artworks lacked style information, representing approximately 64.66% of the expanded artworks dataset.

Using artistic styles as our main analytical variable would have excluded a large portion of the collected records. Instead, we used the museum's existing `artwork_type_title` field to create a standardized variable called `artwork_category`.

Examples of these broader categories include:

- Print
- Photograph
- Drawing and Watercolor
- Textile
- Painting
- Sculpture

Only one artwork lacked a broad artwork type. We labeled this record as Unknown rather than assigning a category without supporting information.

We also retained the original classification and style fields for transparency and future research. Using broader artwork categories provided a more consistent and complete basis for comparing exhibitions, although it did not fully standardize artistic styles.

### Date Standardization

We converted exhibition dates into a consistent calendar date format using the museum's local time zone. The original date values were also preserved.

We created additional variables for exhibition year and decade, allowing us to compare artwork and artist representation across different historical periods.

The cleaning process identified eight exhibitions with missing or invalid start dates and seven exhibitions scheduled to begin after December 7, 2026.

We created indicators to identify these records. Rather than removing them from the cleaned dataset, we excluded them from the historical analysis when appropriate.

### Supplemental Agent Records

The initial linked acquisition collected 1,478 agent records. During integration, we discovered that some artworks referenced artists who were not included in the agents dataset.

To address this issue, we retrieved 74 additional agent records. These records were assessed separately before being combined with the expanded agents dataset.

The final cleaned agents dataset contained 1,552 records, including 1,419 agents categorized as individuals.

Missing biographical information remained unchanged, with 279 agents lacking birth years and 533 lacking death years. We also created an indicator to distinguish individual artists from other agent types. This allowed our birth period analysis to focus on individual artists with known birth years.

### Cleaning Outcomes and Reproducibility

The cleaning process improved data consistency and prepared the three datasets for integration while preserving important source information.

All transformations were performed through Python scripts rather than manual edits. This supports reproducibility by allowing other researchers to repeat the same cleaning operations using the preserved source datasets.

The cleaned datasets are stored in the `data/cleaned/` directory. Our cleaning scripts, results, and data dictionary document the transformations and explain the resulting variables.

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

**Saint Luan**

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

**Rachel Tseng**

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

**Rachel Tseng**

### Expanding Exhibition Coverage
A big limitation and challenge was that there were many artwork identifiers missing. We only had 180 out of the 1,000 collected exhibitions available, which limited the analysis we could perform. Future research we would like to do is collect exhibition records to analyze through exhibition catalogs, archives, or other museum documentations and records. This, however, doesn’t eliminate coverage bias so we would want to investigate why some exhibitions in the dataset don’t have artwork references and how to eliminate that factor.
### Incorporating More Data Sources
The different datasets that we used came from the same museum API. This was helpful because they all had information that connected well and were complementary, because they share the same institutional source. Despite this, there could be external artists bias or information that is missing. Incorporating different data sources will ensure that data covers all aspects. An addition of sources could provide more information that we are currently missing from the dataset like biographical information, classifications, and more context to the data. 
### Improving Artwork Classification
We used a lot of different broad artwork types because most of the artworks (about 65%) didn’t have much information. This helped us categorize the types but forced us to lose information and details of the artist and historical styles. For the future, we would like to develop a better and more documented classification mapping that connects the classifications to the artistic categories. This would be based on information like already established terminology, rules, and subject expertise. 
### Improving Artist Biographical Information
The dataset contains a lot of missing birth and death years. Like mentioned in the suggestion for future work of incorporating more data sources, with more datasets would lead to more information to fill the missing gaps. More information should be accompanied by source attribution and appropriate quality checks. There should also be a distinction between the original data information and the new information so there isn’t confusion for users on where data is coming more. With more information in a biographical dataset would give a better analysis of the artist generations and historical characteristics.
### Addressing Bias
Throughout our project, we found a few differences in the exhibition coverage across decades. Earlier decades had less matched exhibition-artwork relationships than the later decades. These differences had variations in factors like documentation and acquisition practices. We didn’t address the bias and causes of these differences throughout our project. Another section we could add in future work could be investigations of these differences. We would see the relationship between exhibitions dates and completeness of metadata. Another option could also be sensitive analysis to see if there are patterns that are different for periods with more similar coverage. This would help distinguish patterns from the records from patterns that may be influenced by missing information.
### Expanding Accuracy Assessment
We compared 20 records and 110 fields in this project against the museum API. We found that all of the sampled fields matched. Some future work that we could do is increasing sample size, looking at different fields, and comparing records with other sources. This would allow us to analyze the accuracy of the acquisition process and reliability of the metadata.

---

## Challenges

### Data Cleaning and Classification Challenges

**Jodi Domingo**

One of our main challenges was standardizing artwork classifications because the original classification and style fields contained many different labels and missing values. Approximately 65% of artworks lacked style information, making it difficult to compare artistic styles across exhibitions. Instead of assigning classifications without enough information, we used the museum's broader artwork types while preserving the original classification and style fields for future research. Another challenge was distinguishing empty identifier lists from null values, since standard missing-value checks did not always detect empty lists. We also needed to standardize these lists because exhibitions could contain multiple artworks, and artworks could be associated with multiple artists. These challenges highlighted the importance of improving data consistency and usability while preserving source information and documenting cleaning decisions to support reproducibility.

### Data Acquisition and Reproducibility Challenges

**Deeya Patel**

One of our biggest challenges was collecting data that could be meaningfully integrated. We initially collected 200 records from each API endpoint independently, but there was not enough overlap between the datasets to support our research question. To address this, we redesigned our acquisition process around existing relationships between exhibitions, artworks, and agents. This taught us that the relationships between records were more important than simply collecting a larger amount of data.

Another challenge was ensuring that our results could be reproduced even if the museum's API changed. We addressed this by preserving the original and expanded datasets, documenting software dependencies, and using SHA-256 checksums to verify data integrity. Our automated workflow uses preserved data snapshots rather than making new API requests. Although this required additional organization and testing, it made our project more transparent, consistent, and reproducible.


### Data Quality and Integration Challenges

**Saint Luan**

Data quality had minimum issues as accuracy, timeliness, and consistency achieved a 5/5. The only problems were that some important values were missing from fields such as exhibition artwork references and artwork styles. This makes it difficult to compare artwork styles across exhibitions due to so many missing values. We were able to work around this issue by comparing different fields such as artwork category, artists by decade, and the birth period of the artists. 

Data integration created a few challenges. The first one was that the initial integration showed some referenced artists were not found in the collected agents dataset. To fix this issue, we launched a supplemental acquisition to retrieve 74 additional agent records. Other challenges included 375 integrated relationship rows still missing artist references. This challenge could not be overcome as missing information cannot be found if it was not present in the original source. 

### Analytical and Interpretation Challenges

**Rachel Tseng**

I think that the biggest challenge I faced through the analytics and interpretation of the dataset was understanding the difference between historical periods when coverage was very different and varied a lot. Out of the 985 exhibitions available, there were only 179 exhibitions that matched artworks. A few of the earlier decades had few documented relationships, different from the more recent decades that had more coverage. Another issue was that the 2020s decade was incomplete. Because of these limitations, this meant that I had to interpret the artworks accordingly like the category percentages and the representation counts. There were organizations cultures that were in the agent records but not the actual artists themselves. This meant that it was hard to distinguish what was an artist or an agent that created the artwork.

---

## Reproducing

**Deeya Patel**

We designed our project so that other researchers can reproduce our data curation process and analytical findings without manually modifying the datasets or Python scripts.

The repository contains the preserved source data, software dependencies, processing scripts, documentation, and generated results needed to repeat our workflow.

### Software Requirements

The project was developed and tested using Python 3.14.2 in GitHub Codespaces.

The primary Python libraries used were:

- **pandas:** Data processing, cleaning, integration, and analysis.
- **Requests:** Retrieving records from the museum API.
- **Matplotlib:** Generating visualizations.

The exact package versions are documented in [requirements.txt](requirements.txt). We recommend using a Python virtual environment to prevent conflicts with other installed packages.

### Reproduction Instructions

After the final project release has been created, follow the steps below to reproduce our results.

#### Step 1: Clone the repository

```bash
git clone https://github.com/deeyapatel4/IS477---Ironmen-Final-Project.git
```

#### Step 2: Enter the project directory

```bash
cd IS477---Ironmen-Final-Project
```

#### Step 3: Check out the final project release

```bash
git checkout final-project
```

#### Step 4: Create a Python virtual environment

```bash
python -m venv .venv
```

#### Step 5: Activate the virtual environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

#### Step 6: Install the required dependencies

```bash
python -m pip install -r requirements.txt
```

#### Step 7: Run the automated workflow

```bash
python run_all.py
```

All commands related to the workflow should be executed from the root directory of the repository.

### Data Integrity Verification

To ensure that researchers reproduce our results using the same source data, we use SHA-256 checksums to verify that the preserved input files have not changed.

The checksum manifests are stored in:

- [Linked Data Checksums](data/linked/checksums.sha256)
- [Supplemental Data Checksums](data/supplemental/checksums.sha256)

The verification process is implemented in [verify_data.py](verify_data.py).

Before cleaning and integration begin, the workflow compares the source files against their expected checksums. This helps identify unintended changes to the input data.

It is important to distinguish data integrity from data accuracy. While checksums confirm that files have not changed, they do not establish whether the original museum records are historically accurate.

### Automated Workflow

We divided our workflow into separate Python scripts, with each script responsible for a specific stage of the data curation process.

The `run_all.py` script coordinates these stages in the correct order.

| Stage | Script | Purpose |
|---|---|---|
| 1 | `verify_data.py` | Verify preserved source data |
| 2 | `data_quality_linked.py` | Assess expanded source data quality |
| 3 | `supplemental_quality.py` | Assess supplemental agent data |
| 4 | `inspect_cleaning.py` | Identify cleaning requirements |
| 5 | `clean_data.py` | Clean and standardize datasets |
| 6 | `integrate_data.py` | Integrate exhibition, artwork, and agent records |
| 7 | `post_integration_quality.py` | Assess integrated data quality |
| 8 | `analyze_data.py` | Generate analytical results and visualizations |

Separating the workflow into individual scripts makes it easier to understand, troubleshoot, and reuse specific stages without combining the entire process into one script.

The default workflow uses preserved data snapshots instead of downloading new records from the museum API. We made this decision because the API may change over time, and newly acquired records could produce different results.

Our original acquisition procedures are available in:

- [Initial Data Acquisition](download_data.py)
- [Linked Data Acquisition](download_linked_data.py)
- [Supplemental Agent Acquisition](download_missing_agents.py)

Live data acquisition and live source accuracy verification are separate from the default reproduction workflow.

Researchers interested in collecting updated museum records can use these scripts. However, newly acquired data should be treated as a new dataset version rather than an exact reproduction of our original results.

### Reproducibility Testing

To evaluate reproducibility, we tested the workflow using a fresh clone of the GitHub repository and a newly created Python virtual environment in GitHub Codespaces.

After installing the required dependencies, we executed the automated workflow. All eight stages completed successfully, and rerunning the workflow did not produce unexpected changes to tracked repository files.

This test was important because a workflow that runs in its original development environment may not necessarily work in a new environment. Testing a fresh clone provided evidence that our results could be reproduced using the documented dependencies and preserved input data.

### Expected Outputs

A successful workflow execution produces or regenerates the cleaned datasets, integrated datasets, data quality reports, analytical summaries, and five visualizations.

The principal integrated datasets are:

- [Exhibition-Artwork Relationships](data/integrated/exhibition_artworks.csv)
- [Integrated Dataset](data/integrated/integrated_data.csv)

Analytical summaries and visualizations are stored in:

- [Analysis Results](results/analysis/)
- [Visualizations](results/figures/)

Researchers can use the following values to confirm that their reproduced results are consistent with ours.

| Metric | Expected Result |
|---|---:|
| Total integrated relationship rows | 6,687 |
| Fully matched relationships | 6,312 |
| Historical exhibition-artwork relationships | 6,433 |
| Historical exhibitions with matched artworks | 179 |
| Generated visualizations | 5 |

These values provide reference points for identifying potential differences in reproduced results.

### Supporting Files

- [Software Dependencies](requirements.txt)
- [Automated Workflow](run_all.py)
- [Data Integrity Verification](verify_data.py)
- [Integrity Verification Results](results/integrity_verification.txt)
- [Data Dictionary](data_dictionary.md)
- [Machine-Readable Metadata](metadata.json)


---

## Individual Contributions

### Jodi Domingo

**Project Responsibilities and Contributions:**

- Collected and organized the original and expanded datasets from the Art Institute of Chicago API.
- Developed the linked data acquisition strategy to improve overlap between datasets.
- Implemented data cleaning and standardization procedures for the artworks, agents, and exhibitions datasets.
- Addressed inconsistent identifier formats, missing relationships, and artwork classification challenges.
- Organized the final report template and coordinated the distribution of writing responsibilities.
- Contributed to the project plan, status report, and final project documentation.

**Final Report Contributions:** Summary, Data Cleaning, Data Cleaning and Classification Challenges

### Deeya Patel

**Project Responsibilities and Contributions:**

- Documented the three datasets, including their structure, key variables, limitations, and relationships.
- Reviewed the data dictionary and machine-readable metadata to ensure the datasets were clearly and accurately documented.
- Reviewed data preservation practices and documented how SHA-256 checksums support data integrity.
- Examined data licensing, attribution requirements, and ethical considerations to support responsible data use.
- Documented the automated workflow, software requirements, and step-by-step instructions so other researchers can reproduce our results.
- Explained how our project followed the data lifecycle and applied FAIR data principles to improve accessibility, transparency, and reusability.


**Final Report Contributions:** Data Profile, Reproducing, Challenges

### Saint Luan

**Project Responsibilities and Contributions:**

- Reviewed data against all four quality dimensions (accuracy, completeness, timeliness, and consistency) 
- Examined duplicate records, missing values, and relationship completeness 
- Revised record linkage strategy from integration challenges 
- Reviewed relationships between agents, artworks, and exhibitions 
- Reviewed integration results, data quality from pre- and post-integration, and documented any limitations remaining 


**Final Report Contributions:** Data Integration, Data Quality, Data Quality and Integration Challenges 

### Rachel Tseng

**Project Responsibilities and Contributions:**

- I reviewed the datasets and made sure the artwork’s categories represented the exhibition accurately across the decades.
- Interpreted artist representation and artist birth period results and created visualizations for these results.
- Assessed the historical exhibition coverage and limitations that could affect the interpretation of results.
- Identified different and new opportunities for data collection, ways to improve classification, and future research.

**Final Report Contributions:** Findings and Associated Challenges, Future Work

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

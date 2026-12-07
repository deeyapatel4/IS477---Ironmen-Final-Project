
# Data Licensing and Attribution

## 1. Original Data Source

The datasets used in this project were obtained from the Art Institute of Chicago API.

Data provider: Art Institute of Chicago

Final data collection date: December 7, 2026

API documentation: https://api.artic.edu/docs/

## 2. Source Data Licenses

According to the official API documentation, the following licenses apply:

| Dataset | License |
|---|---|
| Exhibitions | Creative Commons Zero 1.0 (CC0 1.0) |
| Agents | Creative Commons Zero 1.0 (CC0 1.0) |
| Artworks, excluding the description field | Creative Commons Zero 1.0 (CC0 1.0) |
| Artwork description field | Creative Commons Attribution 4.0 (CC BY 4.0) |

The API data is also subject to the applicable terms and conditions of the Art Institute of Chicago.

License and terms links:

- CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Museum terms and conditions: https://www.artic.edu/terms

## 3. Attribution

The original museum records are attributed to the Art Institute of Chicago.

Source datasets:

- Artworks: https://api.artic.edu/api/v1/artworks
- Agents: https://api.artic.edu/api/v1/agents
- Exhibitions: https://api.artic.edu/api/v1/exhibitions

Artwork descriptions retained in the original CSV snapshots are attributed to the Art Institute of Chicago and remain subject to CC BY 4.0 and applicable museum terms.

The original API records have been converted to CSV format. The project also produces modified datasets through cleaning, standardization, integration, and analysis.

## 4. Cleaned and Integrated Data

The cleaned and integrated datasets are derived from the original museum records.

The project team performed the following transformations:

- Selection of relevant variables.
- Standardization of identifiers and data types.
- Standardization of exhibition dates.
- Conversion of identifier lists into JSON arrays.
- Creation of derived artwork categories.
- Integration using museum-provided identifiers.
- Supplemental acquisition of missing agent records.
- Creation of analytical summaries and visualizations.

Artwork descriptions are not retained in the cleaned or integrated datasets.

The project team does not claim ownership of the original museum data or impose additional restrictions on its underlying CC0 material.

## 5. Artwork Images and Third-Party Rights

This project analyzes tabular museum metadata rather than artwork image files.

Image identifiers and URLs appearing in the original metadata do not establish permission to reproduce the associated images.

Users should review applicable copyright information and museum terms before downloading or redistributing artwork images or other protected materials.

## 6. Ethical Considerations

The project uses publicly available museum records for educational and research purposes.

Missing information is preserved rather than replaced with invented values.

The analysis acknowledges incomplete exhibition-artwork relationships, missing artwork styles, and missing artist biographical information.

The results describe the documented subset of exhibitions and should not be interpreted as a complete representation of the museum's exhibition history.

## 7. Software Licensing

Software licensing is separate from source data licensing.

Any license adopted for the project team's original Python scripts does not replace the licenses applicable to third-party data or software dependencies.


The project team's original Python software is distributed under the MIT License. See [LICENSE](LICENSE) for the full license text. This software license does not apply to the original museum datasets, artwork descriptions, artwork images, or third-party software dependencies.

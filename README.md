# LA Crime Data Analysis (2020-2024)

 Analysis of crime patterns in Los Angeles from 2020 to 2024, visualizing geographic distribution, temporal trends, and crime type frequencies using Python data analysis tools.

## Project Overview

This project analyzes over 900,000 crime records from the Los Angeles Police Department's public dataset. Through data visualization and statistical analysis, it reveals insights about:

- **Geographic Crime Distribution**: Mapping crime hotspots across LA using latitude/longitude coordinates
- **Temporal Crime Trends**: Tracking how Part 1 (serious) and Part 2 (less serious) crimes changed year-over-year
- **Crime Code Analysis**: Identifying the most frequent crime types and their trends over the 5-year period

## Features

- **Geospatial Visualization**: Scatter plot showing the geographic concentration of crimes across Los Angeles
- **Crime Type Analysis**: Bar charts comparing Part 1 vs Part 2 crimes by year for both REPORTED and OCCURRED dates
- **Trend Analysis**: Line graphs tracking the top 5 most frequent crime codes from 2020-2024
- **Data Processing/Cleaning**: CSV parsing with error handling for large datasets

## Dataset

This project uses the [Crime Data from 2020 to Present](https://data.lacity.org/Public-Safety/Crime-Data-from-2020-to-Present/2nrs-mtv8) dataset from kaggle


## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/la-crime-analysis.git
cd la-crime-analysis
```

2. Ensure Python 3.x is installed on your system

3. Install required dependencies:
```bash
pip install matplotlib
```

4. Download the dataset from the LA Open Data portal and place it in the project directory


## Insights

The analysis reveals several key patterns in LA crime data:
- Geographic clustering of crime incidents in specific areas
- Year-over-year trends in serious (Part 1) vs less serious (Part 2) crimes
- Evolution of the most common crime types over the 5-year period

## Authors

- Colin Hui
- Tanav Appapogu


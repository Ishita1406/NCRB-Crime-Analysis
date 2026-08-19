# NCRB Crime Against Women — Trend Explorer

An interactive data visualization dashboard for exploring reported crime against women across Indian States and Union Territories using National Crime Records Bureau (NCRB) data.

Built with **Python, Pandas, NumPy, Plotly, and Streamlit**, the dashboard allows users to explore crime trends across years, states, and crime categories through interactive filters and visualizations.

---

## Overview

Crime statistics are often published as large datasets and tables, making it difficult to identify trends, compare regions, and understand changes over time.

The **NCRB Crime Against Women — Trend Explorer** transforms NCRB crime statistics into an interactive dashboard that makes the data easier to explore and interpret.

Users can:

* Explore crime trends across multiple years
* Compare States and Union Territories
* Filter by crime category
* Compare total reported cases
* Examine year-over-year changes
* Inspect the filtered dataset
* Download filtered data as a CSV file

The dashboard dynamically updates its KPIs and visualizations based on the selected filters.

---

## Problem Statement

Crime against women is an important social issue, but the underlying statistics can be difficult to analyze when presented as raw tables.

The goal of this project is to provide an accessible interactive interface for exploring NCRB crime statistics and identifying patterns across:

* Time
* Geography
* Crime categories
* Reported case counts
* Population-normalized crime rates

The project is intended for exploratory data analysis and visualization, rather than for drawing causal conclusions about crime.

---

## Objectives

The main objectives of the project are to:

* Clean and preprocess NCRB crime data
* Standardize important data fields
* Handle missing and invalid values
* Normalize state and crime-category names
* Remove aggregate categories from category-level analysis
* Build an interactive Streamlit dashboard
* Provide year-wise crime trend analysis
* Compare crime statistics across States and UTs
* Analyze crime-category distributions
* Provide population-normalized crime rates where available
* Allow users to inspect and download filtered data

---

## Dataset

The dashboard uses a cleaned and processed version of an NCRB crime
dataset obtained from **Kaggle**.

The underlying crime statistics are sourced from the
**National Crime Records Bureau (NCRB), Government of India**.

The processed dataset contains records spanning **2001–2014**.

The dataset was further cleaned and prepared for analysis as part of
this project, including data type conversion, missing-value handling,
text normalization, and removal of aggregate categories.

The dataset contains 10 fields:

| Column                    | Description                                               |
| ------------------------- | --------------------------------------------------------- |
| `year`                    | Year of the recorded data                                 |
| `state`                   | Standardized State / Union Territory name                 |
| `state_raw`               | Original state name from the source data                  |
| `row_type`                | Type of row in the source dataset                         |
| `crime_head`              | Standardized crime category                               |
| `crime_head_raw`          | Original crime category from the source                   |
| `is_detailed_subcategory` | Indicates whether a row represents a detailed subcategory |
| `cases`                   | Number of reported cases                                  |
| `population`              | Population associated with the record, where available    |
| `crime_rate_per_100k`     | Crime rate per 100,000 population, where available        |

---

## Data Cleaning & Preprocessing

The raw dataset is processed before being passed to the dashboard.

### 1. Numeric Conversion

The `year` and `cases` columns are converted to numeric values.

Invalid values are converted to missing values using numeric coercion.

### 2. Missing-Value Handling

Rows without valid values for the core dashboard fields are removed.

The required fields are:

* `year`
* `state`
* `crime_head`
* `cases`

### 3. Year Normalization

The `year` field is converted to an integer after validation.

### 4. Case Count Normalization

The `cases` field is converted to numeric values and rounded to integer values.

### 5. State Name Cleaning

State names are converted to strings and leading/trailing whitespace is removed.

### 6. Crime Category Cleaning

Crime category names are converted to strings and leading/trailing whitespace is removed.

---

## Dashboard Features

### Interactive Filters

The dashboard provides four main filtering options.

#### Year Range

Users can select a range of years between the minimum and maximum available years in the filtered dataset.

The default selection covers the complete available range.

#### States / UTs

Users can select one or more Indian States or Union Territories.

Leaving this filter empty includes all available States and UTs.

#### Crime Categories

Users can select one or more crime categories.

---

# Dashboard Visualizations

## 1. Crime Trend Over Time

A line chart displays crime trends across the selected years.

Each crime category is represented as a separate series, allowing users to observe how reported cases change over time.

The visualization responds dynamically to the selected:

* Year range
* States / UTs
* Crime categories
---

## 2. State Comparison

A horizontal bar chart displays the top 15 States / UTs based on the selected metric for the latest year within the current filter selection.

This allows users to compare regions based on:

* Total reported cases
* Crime rate per 100,000 population

---

## 3. Crime Category Breakdown

A donut chart displays the distribution of crime categories for the latest year in the filtered dataset.

This provides a quick overview of which crime categories account for the largest share of reported cases.

---

## 4. State-wise Trend

When one or more States / UTs are selected, the dashboard displays a separate line for each selected state.

This makes it possible to compare how crime statistics change across selected states over time.

If no states are selected, the dashboard prompts the user to select states to view individual state trends.

---

## 5. Top Crime Categories

A bar chart displays the top 10 crime categories based on reported cases for the latest year in the current filtered dataset.

This provides a quick way to identify the categories with the highest number of reported cases.

---

## 6. Filtered Data Table

The dashboard includes an expandable table containing the records remaining after all filters have been applied.

Users can inspect:

* Year
* State
* Crime category
* Cases
* Population
* Crime rate
* Other available dataset fields

The filtered dataset can also be downloaded as a CSV file.

---

# Key Performance Indicators

The dashboard displays four summary metrics:

### Total Cases

The total number of reported cases for the latest year in the filtered dataset.

### Year-over-Year Change

The percentage change between the latest year and the previous year.

### States / UTs

The number of unique States / UTs represented in the filtered data.

### Crime Categories

The number of unique crime categories represented in the filtered data.

---

# Dashboard Workflow

```text
             NCRB Dataset
                  │
                  ▼
            Load CSV Data
                  │
                  ▼
          Data Validation
                  │
                  ▼
       Numeric Conversion
                  │
                  ▼
        Missing Value Handling
                  │
                  ▼
       Text Normalization
                  │
                  ▼
      Aggregate Category Removal
                  │
                  ▼
        Interactive Filters
                  │
                  ▼
          Filtered Dataset
                  │
        ┌─────────┼─────────┐
        ▼         ▼         ▼
       KPIs   Visualizations  Data Table
        │         │             │
        └─────────┼─────────────┘
                  ▼
          CSV Data Download
```

---

# Tech Stack

### Programming Language

* Python 3.10+

### Data Processing

* Pandas
* NumPy

### Data Visualization

* Plotly Express

### Dashboard

* Streamlit


---

# Project Structure

```text
ncrb-crime-dashboard/
│
├── dashboard.py
├── clean_crime_data.csv
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    └── dashboard.png
```

If additional data-processing scripts are included in the repository, they can be added to the structure accordingly.

---

# Installation

## Prerequisites

Make sure you have the following installed:

* Python 3.10 or later
* pip
* Git

---

## Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_REPOSITORY_NAME>
```

---

## Create a Virtual Environment

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```powershell
python -m venv venv
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

A typical `requirements.txt` for the dashboard contains:

```text
pandas
numpy
plotly
streamlit
```

---

# Running the Dashboard

Start the Streamlit application using:

```bash
streamlit run dashboard.py
```

After starting the application, Streamlit will provide a local URL, typically:

```text
http://localhost:8501
```

The dashboard requires `clean_crime_data.csv` to be available at the expected data path.

---

---

# Data Coverage

The processed dataset contains records spanning:

**2001–2014**

However, the availability of individual crime categories can vary across years.

---

# Data Considerations

The dashboard presents **reported/recorded crime cases**.

These figures should not be interpreted as a direct measurement of the actual incidence of crime.

Reported crime statistics can be influenced by factors such as:

* Reporting behavior
* Registration of cases
* Administrative practices
* Differences between States and UTs
* Population differences
* Availability and completeness of source data

Therefore, comparisons across regions and years should be interpreted carefully.

---

## Aggregate Categories

The source dataset contains aggregate categories such as:

```text
Total Crimes against Women
```

These rows are excluded from crime-category analysis because the value represents an overall total rather than an individual crime category.

Including both aggregate totals and individual categories in the same analysis could result in misleading visualizations or double-counting.

---

# Limitations

The project has several limitations:

* The dashboard depends on the available NCRB dataset.
* Individual crime categories may not be available for every year.
* Reported cases do not necessarily represent actual crime incidence.
* Population data may not be available for every record.
* Crime definitions and classifications may change across reporting periods.
* Historical comparisons should therefore be interpreted with appropriate context.
* The dashboard is intended for exploratory analysis rather than causal inference or prediction.

---

# Example Use Cases

The dashboard can be used to:

* Explore long-term crime trends
* Compare States and Union Territories
* Examine changes in reported cases
* Identify frequently reported crime categories
* Compare absolute case counts
* Analyze population-normalized crime rates
* Investigate state-level trends
* Export filtered datasets for further analysis

---

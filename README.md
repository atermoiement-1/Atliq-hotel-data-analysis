# AtliQ Hotel Data Analysis

<p align="center">
  <img src="https://img.shields.io/badge/Python-2563eb?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/Jupyter-ef4444?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
  <img src="https://img.shields.io/badge/EDA-Data%20Analysis-16a34a?style=for-the-badge" alt="EDA" />
</p>

A data analysis and preparation project using AtliQ Hotels booking data. The project converts raw multi-table booking data into a cleaned analytical dataset and explores hotel performance, room demand, booking behavior, and revenue patterns.

## Business Problem

Hotel booking data is often spread across multiple operational tables such as bookings, hotels, rooms, dates, and aggregate bookings. This project prepares and analyzes that data so business teams can understand demand patterns, occupancy behavior, and revenue performance.

## Key Questions

- Which hotels and cities receive the highest booking demand?
- Which room categories are booked most frequently?
- How does occupancy vary across cities and time periods?
- Which booking platforms contribute to revenue?
- What data quality issues appear in the raw operational data?

## Dataset

| Layer | Files |
| --- | --- |
| Raw Data | `dim_hotels.csv`, `dim_rooms.csv`, `dim_date.csv`, `fact_bookings.csv`, `fact_aggregated_bookings.csv`, `new_data_august.csv` |
| Processed Data | `hotel_booking_cleaned.csv` |
| Analysis | `Hotel_analysis.ipynb` |
| Outputs | Occupancy charts, city counts, revenue by booking platform |

## Workflow

1. Load raw CSV files into Pandas dataframes.
2. Inspect schema, missing values, duplicates, and distributions.
3. Clean and standardize the data.
4. Join fact and dimension tables into an analysis-ready dataset.
5. Generate summary outputs and visualizations.
6. Store the cleaned dataset in the processed data layer.

## Tech Stack

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Matplotlib
- Data Cleaning
- Exploratory Data Analysis

## Repository Structure

```text
Atliq-hotel-data-analysis/
|-- Data/
|   |-- Raw/
|   |-- Processed/
|-- Notebooks/
|   |-- Hotel_analysis.ipynb
|-- Outputs/
|-- Scripts/
|-- README.md
```

## Outputs

This repository includes generated visual summaries such as:

- City booking distribution
- City occupancy comparison
- July occupancy trends
- Revenue realized by booking platform

## Interview Talking Points

- How fact and dimension tables were joined for analysis
- How raw operational data was converted into a cleaned analytical dataset
- How Pandas was used for data cleaning, merging, and aggregation
- How visual outputs can support hotel management decisions
- How the pipeline can be extended into a dashboard or ML forecasting project

# COVID-19 Analysis and Visualization

This repository contains the Python implementation of the `COVID-19 Analysis and Visualization using Plotly Express` approach.

## Setup Instructions

1. Ensure you have python installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Place your datasets in the working directory:
   - `covid.csv`
   - `covid_grouped.csv`
   
   *(You can find these datasets on Kaggle by searching for COVID-19 complete dataset).*

4. Run the analysis script:
   ```bash
   python covid_analysis.py
   ```

## Features Executed
- **Bar Graphs**: `TotalCases` representation per Country/Region.
- **Bubble Charts**: `TotalCases` vs `TotalDeaths` mapped to population size.
- **Line Graphs**: Time Series Trends across Confirmed, Deaths, Recovered and Active Cases.
- **Choropleth Maps**: Spread of active cases plotted on an interactive world map.
- **Word Clouds**: Occurrences matching `TotalCases` across countries.

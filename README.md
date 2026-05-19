# Azerbaijan Economic Analysis

A data-driven analysis of Azerbaijan's GDP growth vs. human capital investment (2000-2024) using World Bank API, Pandas, and Matplotlib.

## Project Overview
This repository provides a macro-economic visualization tracking two critical indicators for Azerbaijan over a 24-year timeline:
1. **Gross Domestic Product (GDP)** measured in current Billion USD to track overall economic scale and growth trends.
2. **Government Expenditure on Education** measured as a percentage of total GDP to evaluate national investment in human capital.

## Project Visualizations
Below is the dual-axes visualization generated dynamically from the World Bank database:

![Azerbaijan Economic Analysis](azerbaijan_analysis_clear.png)

## Key Findings & Insights
* **Economic Scale:** Azerbaijan's GDP experienced a massive expansion during the mid-2000s and early 2010s, largely driven by energy sector dynamics, followed by global market stabilization cycles.
* **Human Capital Investment:** Government spending on education as a percentage of GDP exhibits structural fluctuations, reflecting how fiscal policies adapt to shifting macroeconomic conditions.

## Data Source
All data is programmatically fetched in real-time from the official **World Bank Data API** via the `wbgapi` Python library.
* **GDP Indicator Code:** `NY.GDP.MKTP.CD`
* **Education Expenditure Indicator Code:** `SE.XPD.TOTL.GD.ZS`

## Requirements & Setup
To run the analysis script (`Project_1.py`) locally, ensure you have Python installed along with the required analytical dependencies:

```bash
pip install wbgapi pandas matplotlib

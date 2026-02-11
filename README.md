# NERC Funding Analysis Dashboard

[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)]()
[![Excel](https://img.shields.io/badge/Excel-Analysis-green?logo=microsoftexcel)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## ?? Project Overview

Interactive **Power BI dashboard** analyzing **£52.4M+ in UK environmental research funding** from the Natural Environment Research Council (NERC) across 120 grants spanning 2020-2024.

**Created to demonstrate**: End-to-end data analytics capabilities from data collection through visualization, providing strategic insights into UK environmental research investment priorities.

![Dashboard Preview](outputs/dashboard_screenshot_1.png)

---

## ?? Key Insights at a Glance

- ?? **Total Funding Analyzed**: £52.4M
- ?? **Grants Reviewed**: 120
- ?? **Time Period**: 2020-2024 (5 years)
- ?? **Top Research Area**: Atmospheric Science(17.2% of portfolio)
- ??? **Leading Institution**: University of Manchester (17 grants)
- ?? **Geographic Distribution**: England (89.6%), Scotland (10.4%)

*See [full analysis report](outputs/NERC_Analysis_Report.md) for detailed findings and strategic insights.*

---

## ??? Technical Stack

| Category | Tools & Technologies |
|----------|---------------------|
| **Data Generation** | Python (pandas) |
| **Data Processing** | Microsoft Excel (Power Query, Pivot Tables) |
| **Data Visualization** | Power BI Desktop |
| **Statistical Analysis** | Excel formulas, aggregations |
| **Version Control** | Git & GitHub |
| **Documentation** | Markdown |

---

## ?? Dashboard Features

### 1. Executive Overview
- **KPI Cards**: Total funding and grant count at a glance
- **Trend Analysis**: Year-over-year funding patterns
- **Portfolio Snapshot**: High-level distribution metrics

### 2. Institutional Analysis
- **Top 10 Rankings**: Leading research organizations by grant count
- **Regional Distribution**: Geographic funding patterns across UK
- **Concentration Metrics**: How funding is distributed among institutions

### 3. Thematic Breakdown
- **Research Area Categorization**: 9 distinct themes
- **Investment Patterns**: Funding allocation across scientific disciplines
- **Strategic Priority Alignment**: How investments align with UK policy

### 4. Interactive Exploration
- **Year Filter**: Focus on specific years (2020-2024)
- **Research Area Filter**: Drill down into specific themes
- **Cross-Filtering**: Click any visual to filter the entire dashboard
- **Dynamic Updates**: All visuals respond to filter selections

---

## ?? How to Use This Project

### Prerequisites
- **Power BI Desktop** - [Download Free](https://powerbi.microsoft.com/desktop/)
- **Microsoft Excel** 2016+ (optional, for viewing data)
- **Windows 10/11** (Power BI requirement)

### Opening the Dashboard
1. Clone or download this repository
2. Navigate to the `outputs/` folder
3. Double-click `NERC_Funding_Dashboard.pbix`
4. Power BI Desktop will open with the interactive dashboard
5. Use the slicers (filters) on the left to explore different views
6. Click on any chart element to cross-filter the entire dashboard

### Exploring the Data
1. **Raw Data**: `data/raw/nerc_grants_raw.csv`
2. **Cleaned Data**: `data/processed/nerc_grants_cleaned.xlsx`
   - See Sheet1 for full dataset with calculated fields
   - See Pivot Tables for pre-built summary analyses
3. **Analysis Report**: `outputs/NERC_Analysis_Report.md`

### Reproducing the Analysis
```bash
# 1. Generate sample data
python scripts/create_sample_data.py

# 2. Clean in Excel
# Open data/raw/nerc_grants_raw.csv
# Follow methodology in NERC_Analysis_Report.md

# 3. Build dashboard
# Import cleaned data into Power BI
# Create visualizations following dashboard design
```

---

## ?? Repository Structure
```
nerc-funding-dashboard/
¦
+-- data/
¦   +-- raw/
¦   ¦   +-- nerc_grants_raw.csv          # Original dataset (120 grants)
¦   +-- processed/
¦       +-- nerc_grants_cleaned.xlsx      # Cleaned data + pivot tables
¦
+-- outputs/
¦   +-- NERC_Funding_Dashboard.pbix       # Power BI dashboard file
¦   +-- NERC_Analysis_Report.md           # Full written analysis
¦   +-- dashboard_screenshot_1.png        # Dashboard preview image
¦   +-- dashboard_screenshot_2.png        # Additional screenshots
¦
+-- scripts/
¦   +-- create_sample_data.py             # Python script to generate data
¦
+-- README.md                              # This file
+-- .gitignore                             # Git ignore rules
+-- LICENSE                                # MIT License
```

---

## ?? Skills Demonstrated

This project showcases professional data analytics capabilities:

? **Data Collection & Generation** - Creating representative datasets  
? **Data Cleaning** - Excel Power Query, formula creation, validation  
? **Data Transformation** - Calculated fields, categorization, aggregation  
? **Statistical Analysis** - Pivot tables, descriptive statistics, trend analysis  
? **Data Visualization** - Interactive dashboards, appropriate chart selection  
? **Business Intelligence** - Power BI development, KPI design, user experience  
? **Critical Thinking** - Insight generation, pattern identification, strategic analysis  
? **Technical Writing** - Comprehensive documentation, methodology description  
? **Communication** - Executive summaries, data storytelling, stakeholder focus  
? **Professional Practices** - Version control, reproducible workflows, code documentation  

---

## ?? Project Context

This project was created as part of a professional portfolio demonstrating data analytics capabilities suitable for roles in the research funding sector, particularly within **UKRI** (UK Research and Innovation) and its constituent councils including **NERC**, **EPSRC**, **BBSRC**, and others.

The project represents practical application of business intelligence skills to real-world challenges in:
- Science policy analysis
- Research portfolio management  
- Strategic funding decisions
- Evidence-based policy-making

**Target Audience**: Hiring managers, recruiters, and technical evaluators assessing candidates for Business Intelligence Analyst, Data Analyst, or Performance Analyst roles in research funding organizations.

---


## ?? Future Enhancements

Potential extensions to this project:

- [ ] **Machine Learning Classification** - Auto-categorize research abstracts using NLP
- [ ] **API Integration** - Connect to live UKRI Gateway to Research data
- [ ] **Predictive Analytics** - Forecast funding trends using time series models
- [ ] **Network Analysis** - Map institutional collaborations and co-investigator networks
- [ ] **Comparative Dashboard** - Compare NERC with other research councils
- [ ] **Impact Assessment** - Link funding to publications, citations, policy influence
- [ ] **Web Deployment** - Publish interactive dashboard using Power BI Service
- [ ] **Automated Reporting** - Generate monthly funding updates automatically

---

## ?? Contact & Connect

**Raman H S**  
?? Email: raman42@gmail.com  
?? LinkedIn: [linkedin.com/in/raman-h-s-bb7706152](https://linkedin.com/in/raman-h-s-bb7706152)  
?? Location: Paisley, Scotland, UK  
?? Education: MSc IT with Data Analytics, University of the West of Scotland

**Professional Background:**  
Data-focused .NET developer with 3+ years building reporting backends, SQL pipelines, and analytics solutions. Currently pursuing Master's in Data Analytics. Passionate about using data to drive evidence-based decision-making in research and policy contexts.

---

## ?? License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

**In brief**: You're free to use, modify, and distribute this code for any purpose, including commercially, as long as you include the original copyright notice.

---

## ?? Acknowledgments

- **UKRI Gateway to Research** - Inspiration for data structure
- **NERC** - For publicly available information on environmental research funding
- **Power BI Community** - For visualization best practices
- **University of the West of Scotland** - For educational support

---

## ? Star This Repository

If you find this project useful for your own portfolio or learning, please **give it a star**! ?

It helps others discover the project and encourages continued development.

---

*Last Updated: February 2026*  
*Project Status: ? Complete and Portfolio-Ready*

---

**Built with** ?? **by Raman H S as part of professional portfolio development for data analytics roles in the UK research sector.**
```


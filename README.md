# IBM Telco Customer Churn Analysis

## Project Overview

An end-to-end customer churn analysis project using Python, SQL, SQLite and Power BI to identify customer churn patterns, understand key churn drivers, and uncover high-risk customer segments.

The project focuses on transforming raw customer data into meaningful business insights that can help a telecommunications company improve customer retention.

## Business Objectives

- Measure overall customer churn.
- Identify customer segments with the highest churn rates.
- Analyse the relationship between contract types and customer churn.
- Investigate the impact of payment methods, internet services and support services on churn.
- Identify high-risk customer segments and provide actionable business recommendations.

## Tools & Technologies

- **Python:** Data cleaning, exploratory data analysis and visualization.
- **SQL:** Data querying and business analysis.
- **SQLite:** Database management.
- **Power BI:** Interactive dashboard development and data visualization.

## Project Workflow

1. Data cleaning and preparation using Python.
2. Exploratory data analysis to identify churn patterns.
3. SQL analysis using nine queries.
4. Python visualizations to understand customer churn trends.
5. Development of a two-page interactive Power BI dashboard.
6. Identification of high-risk customer segments and business insights.

## Key Findings

- Overall customer churn rate: **26.54%**.
- Month-to-month customers have a churn rate of **42.71%**, compared with 11.27% for one-year contracts and 2.83% for two-year contracts.
- Customers using electronic checks have a churn rate of **45.29%**.
- Fiber optic customers have a churn rate of **41.89%**.
- Customers without TechSupport have a churn rate of **41.64%**.
- Customers without OnlineSecurity have a churn rate of **41.77%**.

### High-Risk Customer Segment

The combined New + Month-to-month customer segment shows particularly high churn:

- Total customers: **1,994**
- Churned customers: **1,024**
- Segment churn rate: **51.35%**
- Share of all churned customers: **54.79%**

This indicates that early-stage customers on flexible monthly contracts represent an important retention priority.

## Power BI Dashboard

The interactive dashboard contains two pages:

**Page 1 — Customer Churn Overview**
- Total customers
- Churned customers
- Overall churn rate
- New + Month-to-month customers
- High-risk segment churned customers
- High-risk segment churn rate
- Churn analysis by contract type and tenure group

**Page 2 — Churn Drivers & High-Risk Segments**
- Churn by payment method
- Churn by internet service type
- Churn by TechSupport
- Churn by OnlineSecurity

## Repository Structure

- `Dashboard/` — Power BI report and PDF export.
- `Python/` — Python analysis script.
- `SQL/` — Nine SQL analysis queries.
- `Data/` — Local datasets and SQLite database (not included in the public repository).
- `Visualizations/Python_Charts/` — Seven Python-generated visualizations.

## Business Recommendations

Based on the analysis:

1. Prioritize retention campaigns for new customers on month-to-month contracts.
2. Encourage longer-term contracts through suitable retention offers.
3. Investigate customer dissatisfaction among electronic check users.
4. Evaluate service quality and customer experience for fiber optic users.
5. Improve awareness and adoption of TechSupport and OnlineSecurity services.

## Project Outcome

This project demonstrates an end-to-end analytical workflow, combining data preparation, SQL querying, exploratory analysis, visualization and interactive business intelligence reporting.

### Dashboard Preview

#### Page 1 — Customer Churn Overview

![Customer Churn Overview](Dashboard/dashboard_page1_overview.png)

#### Page 2 — Churn Drivers & High-Risk Segments

![Churn Drivers and High-Risk Segments](Dashboard/dashboard_page2_churn_drivers.png)

[View the complete dashboard PDF](Dashboard/IBM_Telco_Customer_Churn_Dashboard.pdf)

It highlights how data analytics can help identify customer churn risks and support data-driven customer retention strategies.

---

**Project:** IBM Telco Customer Churn Analysis  
**Tools:** Python | SQL | SQLite | Power BI

\# Pittsburgh Housing \& Home Improvement Market Explorer



An end-to-end data engineering and business intelligence solution that analyzes residential housing characteristics and potential home improvement market opportunities across Allegheny County, Pennsylvania.



Built using Python, SQL Server, Power BI, REST APIs, and Windows Task Scheduler.



\## Project Highlights



| Metric | Result |

|---|---:|

| Residential properties analyzed | 427,084 |

| Distinct municipality codes | 175 |

| Identified housing development IDs | 64,348 |

| Properties with identified developments | 87.4% |

| Power BI refresh time | 30.13 seconds |

| Power BI refresh time reduction | 84.9% |

| Housing development aggregation speedup | 138x |

| Automated database refresh frequency | Semiannual |



\## Business Objectives



This project was designed to answer several business questions:



\- Where is the oldest residential housing stock concentrated?

\- Which communities may present opportunities for home improvement services?

\- How do housing characteristics vary geographically?

\- Which neighborhoods and housing developments may benefit from targeted marketing?

\- How can public property data support business planning and market research?



\## Dashboard Preview



\### 1. Housing Market Overview



Provides a comprehensive overview of residential housing age, construction trends, geographic distribution, and property market values.



!\[Housing Market Overview](screenshots/01\_housing\_market\_overview.png)



\### 2. Home Improvement Market Opportunities



Identifies potential service opportunities using housing characteristics, property age, and assumed replacement windows.



Interactive filters allow users to explore different home improvement categories and property characteristics.



!\[Home Improvement Market Opportunities](screenshots/02\_home\_improvement\_opportunities.png)



\### 3. Neighborhood Opportunity Explorer



Provides detailed neighborhood and housing development analysis to support geographic market segmentation and targeted business planning.



!\[Neighborhood Opportunity Explorer](screenshots/03\_neighborhood\_opportunity\_explorer.png)



\### Interactive Geographic Analysis



Custom Power BI report page tooltips provide additional geographic and market opportunity insights.



!\[Interactive Map Tooltip](screenshots/04\_interactive\_map\_tooltip.png)



\## Technical Architecture



```mermaid

flowchart TD

&#x20;   A\["WPRDC REST API"] --> C\["Python ETL Pipeline"]

&#x20;   B\["Windows Task Scheduler"] --> C

&#x20;   C --> D\["SQL Server Staging"]

&#x20;   D --> E{"Data Validation"}

&#x20;   E -->|Passed| F\["SQL Transaction"]

&#x20;   E -->|Failed| G\["Existing Data Preserved"]

&#x20;   F --> H\["Prepared SQL Tables and Views"]

&#x20;   H --> I\["Power BI Semantic Model"]

&#x20;   I --> J\["Interactive Dashboards"]

&#x20;   F -.->|Failure| K\["Transaction Rollback"]

&#x20;   C -.-> L\["Execution Logs"]

```



The architecture separates data extraction, transformation, storage, and reporting to improve performance, maintainability, and reliability.



For additional technical details, see the \[Architecture Documentation](docs/architecture.md).



\## Technology Stack



| Technology | Application |

|---|---|

| Python | Automated ETL pipeline |

| REST API | Public data extraction |

| SQL Server Express | Database storage and transformation |

| T-SQL | Functions, views, joins, and validation |

| Power BI Desktop | Interactive business intelligence |

| DAX | Analytical measures and dynamic calculations |

| Power Query | Data connectivity and configuration |

| Windows Task Scheduler | Automated database refresh |

| GitHub | Source code and technical documentation |



\## Data Engineering Features



\- REST API pagination and batch processing

\- Residential property filtering

\- SQL Server staging architecture

\- Automated data quality validation

\- Primary key constraints

\- Custom SQL string manipulation function

\- Precomputed housing development classifications

\- Reusable SQL reporting views

\- Transaction-based database updates

\- Rollback protection

\- Timestamped execution logs

\- Semiannual refresh automation



\## Performance Optimization



The original Power BI solution retrieved property data directly from the public API.



The redesigned architecture uses Python to extract data, SQL Server to prepare and store it, and Power BI to consume the reporting dataset.



\### Power BI Refresh Performance



| Architecture | Refresh Time |

|---|---:|

| Original direct API connection | 199 seconds |

| Optimized SQL Server connection | 30.13 seconds |



\*\*84.9% reduction in reporting refresh time.\*\*



\### SQL Transformation Performance



Housing development names are extracted from property legal descriptions using a custom SQL function.



Precomputing and storing these results eliminated repeated function execution during the tested aggregation.



| Approach | Execution Time |

|---|---:|

| On-demand scalar function aggregation | 94.210 seconds |

| Precomputed development table aggregation | 0.681 seconds |



\*\*Approximately 138x faster aggregation.\*\*



Benchmarks were recorded on a personal Windows laptop with 8 GB of RAM using SQL Server Express.



These are observed execution results, not guaranteed performance levels. Reporting benchmarks exclude upstream data ingestion and preparation.

### Power BI Semantic Model Optimization

The public-facing Power BI workbook was further optimized
by removing five unnecessary property-level columns and
two obsolete Power Query queries.

| Metric | Before | After |
|---|---:|---:|
| Workbook file size | 47.3 MB | 23.3 MB |
| Residential property records | 427,084 | 427,084 |

**50.7% reduction in workbook file size.**

All three dashboard pages and the interactive map tooltip
were successfully validated following the optimization.

This reduced unnecessary property-level data exposure
while preserving tested analytical functionality.
The workbook retains public parcel identifiers and is
not fully anonymized.



\## Automated Data Refresh



The SQL database is configured to refresh automatically on January 1 and July 1 each year.



The automated pipeline:



1\. Retrieves the latest property assessment records.

2\. Loads incoming records into a staging table.

3\. Performs automated data quality checks.

4\. Updates the working database within a transaction.

5\. Rebuilds housing development classifications.

6\. Validates the reporting dataset.

7\. Commits successful changes or rolls back failed changes.

8\. Generates a timestamped execution log.



The scheduled pipeline was successfully tested with 427,084 records in approximately five minutes.



Power BI refreshes separately from the database update.



\## Data Quality and Reliability



Validation procedures include:



\- API and SQL record count reconciliation

\- Duplicate record detection

\- Unique parcel identifier validation

\- Missing parcel identifier detection

\- Unexpected record count variance detection

\- Final reporting record count reconciliation



Transaction rollback protection was successfully tested using an intentional validation failure.



Sampled dashboard results were also compared before and after the SQL migration to verify reporting consistency.



\## Repository Structure



```text

pittsburgh-housing-market-sql/

|

|-- sql/

|   Database creation, functions, views,

|   transformations, and validation scripts

|

|-- python/

|   Initial data load and automated refresh scripts

|

|-- powerbi/

|   Completed Power BI workbook

|

|-- screenshots/

|   Dashboard previews

|

|-- docs/

|   Architecture and installation documentation

|

|-- requirements.txt

|-- .gitignore

|-- README.md

```



\## Getting Started



See the \[Installation and Setup Guide](docs/setup.md) for instructions on configuring SQL Server, installing Python dependencies, loading the property data, and connecting Power BI.



The Power BI workbook uses Import mode. Visitors can explore the saved dashboard data without an active SQL Server connection.



Refreshing the workbook requires a configured SQL Server environment.



\## Data Source



\*\*Provider:\*\* Western Pennsylvania Regional Data Center (WPRDC)



\*\*Publisher:\*\* Allegheny County Office of Property Assessments



\*\*Dataset:\*\* Allegheny County Property Assessments



\*\*License:\*\* Creative Commons CC0 1.0 Universal



\*\*Dataset URL:\*\* https://data.wprdc.org/dataset/property-assessments



\*\*API Resource ID:\*\* 65855e14-549e-4992-b5be-d629afc676fa



The December 2026 dataset contains 427,084 residential property records after applying project-specific filters.



Property assessment information is subject to change.



Published property values are assessment-system values and should not be interpreted as verified current market prices.



The original source data remains subject to its published CC0 designation. This independent portfolio project is not affiliated with or endorsed by Allegheny County or WPRDC.



\## Analytical Limitations



\- Home improvement opportunities are estimates based on housing characteristics and assumed replacement windows, not confirmed customer demand.

\- Housing development names are inferred from property legal descriptions.

\- Distinct municipality codes may include Pittsburgh ward-level classifications.

\- Record counts and performance may change over time.

\- Validation includes structural and aggregate checks rather than exhaustive record-level verification.

\- Installation on a separate computer has not yet been independently tested.



\## Author



\*\*Robert Davidson\*\*



Business Intelligence and Data Analytics Professional



This independent portfolio project demonstrates practical skills in:



\- Business intelligence

\- Data engineering

\- SQL development

\- Python automation

\- Data modeling

\- Performance optimization

\- Geographic analytics

\- Business decision support



GitHub: https://github.com/robertdavidson3




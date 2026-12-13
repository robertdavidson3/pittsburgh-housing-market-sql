\# Technical Architecture



\## Project Overview



The Pittsburgh Housing \& Home Improvement Market Explorer is an end-to-end data analytics solution designed to analyze residential housing characteristics and identify potential home improvement market opportunities across Allegheny County, Pennsylvania.



The solution integrates public REST API data, Python, SQL Server, Power BI, and Windows Task Scheduler into a locally hosted analytics environment.



\## Architecture Diagram



```mermaid

flowchart TD

&#x20;   A\["WPRDC REST API"] --> C\["Python ETL Pipeline"]

&#x20;   B\["Windows Task Scheduler"] --> C

&#x20;   C --> D\["SQL Server Staging Table"]

&#x20;   D --> E{"Data Quality Validation"}

&#x20;   E -->|Passed| F\["SQL Transaction"]

&#x20;   E -->|Failed| G\["Existing Data Preserved"]

&#x20;   F --> H\["Raw Property Table"]

&#x20;   F --> I\["Housing Development Table"]

&#x20;   H --> J\["SQL Reporting Views"]

&#x20;   I --> J

&#x20;   J --> K\["Power BI Semantic Model"]

&#x20;   K --> L\["Housing Market Overview"]

&#x20;   K --> M\["Home Improvement Opportunities"]

&#x20;   K --> N\["Neighborhood Opportunity Explorer"]

&#x20;   F -.->|Failure| O\["Transaction Rollback"]

&#x20;   C -.-> P\["Timestamped Execution Logs"]



&#x20;   style E fill:#EAB54F,color:#000

&#x20;   style G fill:#B94A48,color:#fff

&#x20;   style O fill:#B94A48,color:#fff

&#x20;   style L fill:#173B4D,color:#fff

&#x20;   style M fill:#173B4D,color:#fff

&#x20;   style N fill:#173B4D,color:#fff

```



\## Technology Stack



| Technology | Purpose |

|---|---|

| WPRDC REST API | Public property assessment data |

| Python | Data extraction and ETL orchestration |

| Requests | REST API communication |

| PyODBC | Python-to-SQL Server connectivity |

| SQL Server Express | Local database storage and transformation |

| SQL Server Management Studio | Database development and administration |

| Power BI Desktop | Semantic modeling and interactive visualization |

| DAX | Analytical measures and business calculations |

| Power Query | SQL connectivity and data type configuration |

| Windows Task Scheduler | Semiannual database refresh automation |

| GitHub | Project documentation and source code distribution |



\## Data Extraction



Python retrieves residential property assessment records from the Western Pennsylvania Regional Data Center (WPRDC).



The extraction process includes:



\- Residential property filtering

\- Selection of 38 required source fields

\- API pagination in batches of up to 5,000 records

\- Date and null-value handling

\- Progress monitoring

\- Timestamped execution logging



The December 2026 dataset contains 427,084 residential property records.



\## Database Architecture



\### Physical Tables



| Table | Purpose |

|---|---|

| dbo.Properties\_Raw | Stores the current residential property dataset |

| dbo.Properties\_Staging | Holds incoming data before validation |

| dbo.Properties\_Development | Stores precomputed housing development names and identifiers |



\### SQL Views



| View | Purpose |

|---|---|

| dbo.vw\_Properties\_HousingAge | Calculates housing age |

| dbo.vw\_Properties\_HousingClassification | Creates housing age bands and construction decades |

| dbo.vw\_Properties\_PowerBI | Combines prepared property and development data for reporting |



\### User-Defined Function



`dbo.fnExtractDevelopmentName`



This custom scalar-valued SQL function extracts potential housing development names from property legal descriptions using text normalization, prefix removal, delimiter detection, and conditional logic.



Development names are precomputed and stored in a physical table to improve reporting performance.



\## Data Quality and Validation



Incoming records are validated before replacing the working dataset.



Validation checks include:



\- Nonempty staging dataset

\- API and SQL record count reconciliation

\- Unique record identifiers

\- Unique parcel identifiers

\- Missing parcel identifier detection

\- Record count variance threshold of 10 percent

\- Final reporting record count reconciliation



Unexpected record count changes require manual review.



These checks provide aggregate and structural validation but do not guarantee the accuracy of every individual source record.



\## Transaction Management



Working tables are updated within a SQL Server transaction.



If any required transformation or final validation fails, the transaction is rolled back to preserve the previous working dataset.



Rollback protection was successfully tested using an intentionally incorrect expected record count.



Following the simulated failure, the original reporting totals were independently verified.



\## Automated Refresh Process



Windows Task Scheduler executes the Python refresh script twice annually:



\- January 1 at 8:00 AM

\- July 1 at 8:00 AM



The refresh process performs the following operations:



1\. Establish a SQL Server connection.

2\. Clear the staging table.

3\. Download the latest API records.

4\. Validate the staging dataset.

5\. Replace the working property records.

6\. Rebuild housing development information.

7\. Recalculate development identifiers.

8\. Validate the final reporting dataset.

9\. Commit successful changes or roll back failed changes.

10\. Record execution results in a timestamped log file.



The scheduled task supports missed execution recovery, automatic retries, and prevention of overlapping scheduled executions.



Manual script execution should not occur while the scheduled task is running.



The laptop must be available with the required network and power conditions.



\## Performance Optimization



Performance benchmarks were recorded in December 2026 using a personal laptop with 8 GB of RAM and a local SQL Server Express installation.



| Benchmark | Before | After | Improvement |

|---|---:|---:|---:|

| Housing development aggregation | 94.210 seconds | 0.681 seconds | 138.3x faster |

| Power BI data refresh | 199 seconds | 30.13 seconds | 84.9% reduction |



The housing development optimization was achieved by replacing repeated scalar function calculations during aggregation with precomputed results stored in a physical SQL table.



Power BI refresh performance improved by replacing direct API retrieval and associated transformations with a prepared SQL reporting view.



These are observed execution benchmarks rather than guaranteed performance results.



The reporting refresh benchmarks exclude upstream database ingestion and preparation time.



\## Automated Execution Results



The scheduled refresh was successfully tested on December 13, 2026.



| Metric | Result |

|---|---:|

| Residential property records | 427,084 |

| Unique parcel identifiers | 427,084 |

| Distinct source municipality codes | 175 |

| Missing parcel identifiers | 0 |

| Properties with identified developments | 373,282 |

| Unique development identifiers | 64,348 |

| Scheduled ETL execution time | 4.99 minutes |

| Final Power BI refresh time | 30.13 seconds |



\## Power BI Reporting Layer



Power BI connects to the prepared SQL reporting view using Import mode.



The reporting solution includes three interactive dashboard pages:



1\. Housing Market Overview

2\. Home Improvement Market Opportunities

3\. Neighborhood Opportunity Explorer



Additional features include:



\- Interactive slicers

\- Dynamic DAX measures

\- Geographic analysis

\- Custom report page tooltips

\- Conditional formatting

\- Housing development identification

\- Service-specific market opportunity estimates



The database refresh and Power BI refresh are separate processes. Power BI must be refreshed to retrieve the latest prepared SQL data.



\## Design Considerations



\- Separation of data extraction, transformation, and visualization

\- Protection of existing data during failed refreshes

\- Reduced reporting refresh times

\- Reusable SQL reporting views

\- Reproducible database setup

\- Minimal infrastructure costs

\- Local hosting without paid cloud services



\## Limitations



Housing development names are inferred from property legal descriptions and may contain incomplete or inconsistent classifications.



Home improvement opportunities are estimates based on housing age and assumed replacement windows, not verified equipment age, property condition, or confirmed customer demand.



Municipality counts reflect distinct source municipality codes, which may include Pittsburgh ward-level classifications.



The local SQL Server environment must be configured before another user can refresh the Power BI workbook.



A clean installation on a separate computer has not yet been independently tested.



\## Data Source



Western Pennsylvania Regional Data Center (WPRDC)



Allegheny County Property Assessments



https://data.wprdc.org/



\## Author



Robert Davidson




USE PittsburghHousing;
GO

CREATE OR ALTER VIEW dbo.vw_Properties_HousingClassification AS

SELECT
    *,

    CASE
        WHEN [Housing Age] IS NULL THEN 'Unknown'
        WHEN [Housing Age] < 10 THEN '0-9 Years'
        WHEN [Housing Age] < 20 THEN '10-19 Years'
        WHEN [Housing Age] < 30 THEN '20-29 Years'
        WHEN [Housing Age] < 40 THEN '30-39 Years'
        WHEN [Housing Age] < 50 THEN '40-49 Years'
        WHEN [Housing Age] < 75 THEN '50-74 Years'
        WHEN [Housing Age] < 100 THEN '75-99 Years'
        ELSE '100+ Years'
    END AS [Housing Age Band],

    CASE
        WHEN [Housing Age] IS NULL THEN 9
        WHEN [Housing Age] < 10 THEN 1
        WHEN [Housing Age] < 20 THEN 2
        WHEN [Housing Age] < 30 THEN 3
        WHEN [Housing Age] < 40 THEN 4
        WHEN [Housing Age] < 50 THEN 5
        WHEN [Housing Age] < 75 THEN 6
        WHEN [Housing Age] < 100 THEN 7
        ELSE 8
    END AS [Housing Age Band Sort],

    CASE
        WHEN [Housing Age] IS NULL THEN 'Unknown'
        ELSE CONCAT((YEARBLT / 10) * 10, 's')
    END AS [Construction Decade]

FROM dbo.vw_Properties_HousingAge;
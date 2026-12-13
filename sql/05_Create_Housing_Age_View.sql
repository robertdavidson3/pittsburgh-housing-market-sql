USE PittsburghHousing;
GO
CREATE OR ALTER VIEW dbo.vw_Properties_HousingAge AS

SELECT
    *,
    CASE
        WHEN YEARBLT IS NULL
            OR YEARBLT < 1700
            OR YEARBLT > YEAR(GETDATE())
        THEN NULL
        ELSE YEAR(GETDATE()) - YEARBLT
    END AS [Housing Age]
FROM dbo.Properties_Raw;
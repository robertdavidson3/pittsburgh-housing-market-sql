USE PittsburghHousing;
GO
SELECT TOP (20)
    PARID,
    MUNIDESC,
    YEARBLT,
    CASE
        WHEN YEARBLT IS NULL
            OR YEARBLT < 1700
            OR YEARBLT > YEAR(GETDATE())
        THEN NULL
        ELSE YEAR(GETDATE()) - YEARBLT
    END AS [Housing Age]
FROM dbo.Properties_Raw
ORDER BY [_id];
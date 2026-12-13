USE PittsburghHousing;
GO

SET STATISTICS TIME ON;

INSERT INTO dbo.Properties_Development
(
    PARID,
    [Housing Development]
)
SELECT
    PARID,
    dbo.fnExtractDevelopmentName(LEGAL1)
FROM dbo.Properties_Raw;

SET STATISTICS TIME OFF;
USE PittsburghHousing;
GO

SELECT
    COUNT(*) AS TotalRecords,
    COUNT(DISTINCT [_id]) AS UniqueRecordIDs,
    COUNT(DISTINCT PARID) AS UniqueParcels,
    COUNT(DISTINCT MUNICODE) AS UniqueMunicipalities,
    COUNT(*) - COUNT(PARID) AS MissingParcelIDs
FROM dbo.Properties_Staging;
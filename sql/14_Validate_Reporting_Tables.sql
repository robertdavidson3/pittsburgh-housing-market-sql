USE PittsburghHousing;
GO

SELECT
    (SELECT COUNT(*)
     FROM dbo.Properties_Raw) AS RawRecords,

    (SELECT COUNT(*)
     FROM dbo.Properties_Staging) AS StagingRecords,

    (SELECT COUNT(*)
     FROM dbo.Properties_Development) AS DevelopmentRecords,

    (SELECT COUNT(*)
     FROM dbo.vw_Properties_PowerBI) AS ReportingRecords,

    (SELECT COUNT([Housing Development])
     FROM dbo.Properties_Development) AS IdentifiedProperties,

    (SELECT COUNT(DISTINCT [Development ID])
     FROM dbo.Properties_Development) AS UniqueDevelopmentIDs;
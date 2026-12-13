USE PittsburghHousing;
GO

SELECT TOP (0) *
INTO dbo.Properties_Staging
FROM dbo.Properties_Raw;
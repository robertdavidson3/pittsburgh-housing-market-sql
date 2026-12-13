USE PittsburghHousing;
GO

ALTER TABLE dbo.Properties_Staging
ADD CONSTRAINT PK_Properties_Staging
PRIMARY KEY ([_id]);
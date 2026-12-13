USE PittsburghHousing;
GO

CREATE TABLE dbo.Properties_Development
(
    PARID NVARCHAR(50) NOT NULL PRIMARY KEY,
    [Housing Development] NVARCHAR(500) NULL,
    [Development ID] NVARCHAR(523) NULL
);
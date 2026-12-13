USE PittsburghHousing;
GO

CREATE OR ALTER VIEW dbo.vw_Properties_PowerBI AS

SELECT
    H.*,
    D.[Housing Development],
    D.[Development ID]

FROM dbo.vw_Properties_HousingClassification AS H

LEFT JOIN dbo.Properties_Development AS D
    ON H.PARID = D.PARID;
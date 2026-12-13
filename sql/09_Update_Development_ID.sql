USE PittsburghHousing;
GO

SET STATISTICS TIME ON;

UPDATE D
SET [Development ID] =
    CASE
        WHEN D.[Housing Development] IS NULL
            OR R.MUNICODE IS NULL
        THEN NULL
        ELSE CONCAT(
            R.MUNICODE,
            ' | ',
            D.[Housing Development]
        )
    END
FROM dbo.Properties_Development AS D
INNER JOIN dbo.Properties_Raw AS R
    ON D.PARID = R.PARID;

SET STATISTICS TIME OFF;
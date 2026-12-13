USE [PittsburghHousing]
GO

/****** Object:  UserDefinedFunction [dbo].[fnExtractDevelopmentName]    Script Date: 12/13/2026 5:45:39 PM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE   FUNCTION [dbo].[fnExtractDevelopmentName]
(
    @LegalDescription NVARCHAR(500)
)
RETURNS NVARCHAR(500)
AS
BEGIN

    DECLARE @CleanText NVARCHAR(500);
    DECLARE @RemovedPrefixes NVARCHAR(500);

    SET @CleanText = UPPER(
        TRIM(COALESCE(@LegalDescription, ''))
    );

    SET @CleanText = REPLACE(@CleanText, 'P.R.D.', 'PRD');

    SET @CleanText = REPLACE(@CleanText, CHAR(9), ' ');
    SET @CleanText = REPLACE(@CleanText, CHAR(13), ' ');
    SET @CleanText = REPLACE(@CleanText, CHAR(10), ' ');

    WHILE CHARINDEX('  ', @CleanText) > 0
    BEGIN
        SET @CleanText = REPLACE(@CleanText, '  ', ' ');
    END;

    SET @CleanText = TRIM(@CleanText);

    SET @RemovedPrefixes = @CleanText;

    IF @RemovedPrefixes LIKE 'REVISED PLAN OF SUBDIVISION %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('REVISED PLAN OF SUBDIVISION') + 2, 500));

    IF @RemovedPrefixes LIKE 'REVISED PLAN OF %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('REVISED PLAN OF') + 2, 500));

    IF @RemovedPrefixes LIKE 'FIFTH SUPPLEMENTAL PLAN %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('FIFTH SUPPLEMENTAL PLAN') + 2, 500));

    IF @RemovedPrefixes LIKE 'FOURTH SUPPLEMENTAL PLAN %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('FOURTH SUPPLEMENTAL PLAN') + 2, 500));

    IF @RemovedPrefixes LIKE 'THIRD SUPPLEMENTAL PLAN %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('THIRD SUPPLEMENTAL PLAN') + 2, 500));

    IF @RemovedPrefixes LIKE 'SECOND SUPPLEMENTAL PLAN %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('SECOND SUPPLEMENTAL PLAN') + 2, 500));

    IF @RemovedPrefixes LIKE 'FIRST SUPPLEMENTAL PLAN %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('FIRST SUPPLEMENTAL PLAN') + 2, 500));

    IF @RemovedPrefixes LIKE 'SUPPLEMENTAL PLAN %'
        SET @RemovedPrefixes = TRIM(SUBSTRING(
            @RemovedPrefixes,
            LEN('SUPPLEMENTAL PLAN') + 2, 500));

    DECLARE @DelimiterPosition INT;

SELECT @DelimiterPosition = MIN(
    NULLIF(CHARINDEX(Delimiter, @RemovedPrefixes), 0)
)
FROM (VALUES
    (' RESIDENTIAL LAND DEVELOPMENT PLAN'),
    (' - A PLANNED COMMUNITY'),
    (' SUBDIVISION'),
    (' CONDOMINIUM'),
    (' CONDO'),
    (' PRD'),
    (' PLAN'),
    (' PLN'),
    (' PHASE'),
    (' 1ST '),
    (' 2ND '),
    (' 3RD '),
    (' 4TH '),
    (' 5TH '),
    (' LOT'),
    (' IRREG'),
    (' AMEND'),
    (' REVISED'),
    (' BLDG'),
    (' - '),
    (' #'),
    (' (')
) AS Delimiters(Delimiter);

DECLARE @ExtractedName NVARCHAR(500);
DECLARE @TrimmedName NVARCHAR(500);
DECLARE @HasDevelopmentPattern BIT;

SET @HasDevelopmentPattern =
    CASE
        WHEN @DelimiterPosition IS NOT NULL
            OR @RemovedPrefixes <> @CleanText
        THEN 1
        ELSE 0
    END;

SET @ExtractedName =
    CASE
        WHEN @DelimiterPosition IS NULL
        THEN @RemovedPrefixes
        ELSE LEFT(@RemovedPrefixes, @DelimiterPosition - 1)
    END;

SET @TrimmedName = TRIM(' -.,#' FROM @ExtractedName);

IF @HasDevelopmentPattern = 0
    OR LEN(@TrimmedName) < 3
    OR @TrimmedName COLLATE Latin1_General_100_BIN2
        NOT LIKE '%[A-Z]%'
BEGIN
    RETURN NULL;
END;

RETURN @TrimmedName;

END;

GO



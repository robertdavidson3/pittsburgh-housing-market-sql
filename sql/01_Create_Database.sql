-- ==========================================
-- Pittsburgh Housing Market Explorer
-- Create project database
-- ==========================================

USE master;
GO

IF DB_ID(N'PittsburghHousing') IS NULL
BEGIN
    CREATE DATABASE PittsburghHousing;
END;
GO

USE PittsburghHousing;
GO
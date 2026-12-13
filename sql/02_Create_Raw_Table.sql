USE [PittsburghHousing]
GO

/****** Object:  Table [dbo].[Properties_Raw]    Script Date: 12/13/2026 5:36:39 PM ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[Properties_Raw](
	[_id] [bigint] NOT NULL,
	[PARID] [nvarchar](50) NULL,
	[CARDNUMBER] [nvarchar](20) NULL,
	[PROPERTYHOUSENUM] [nvarchar](30) NULL,
	[PROPERTYADDRESS] [nvarchar](255) NULL,
	[PROPERTYCITY] [nvarchar](100) NULL,
	[PROPERTYSTATE] [nvarchar](10) NULL,
	[PROPERTYZIP] [nvarchar](20) NULL,
	[MUNICODE] [nvarchar](20) NULL,
	[MUNIDESC] [nvarchar](150) NULL,
	[NEIGHCODE] [nvarchar](30) NULL,
	[NEIGHDESC] [nvarchar](150) NULL,
	[CLASSDESC] [nvarchar](100) NULL,
	[USECODE] [nvarchar](20) NULL,
	[USEDESC] [nvarchar](255) NULL,
	[YEARBLT] [int] NULL,
	[STYLEDESC] [nvarchar](150) NULL,
	[STORIES] [decimal](10, 2) NULL,
	[BEDROOMS] [int] NULL,
	[FULLBATHS] [int] NULL,
	[HALFBATHS] [int] NULL,
	[FINISHEDLIVINGAREA] [decimal](18, 2) NULL,
	[LOTAREA] [decimal](18, 2) NULL,
	[ROOFDESC] [nvarchar](150) NULL,
	[EXTFINISH_DESC] [nvarchar](150) NULL,
	[HEATINGCOOLINGDESC] [nvarchar](150) NULL,
	[CONDITIONDESC] [nvarchar](150) NULL,
	[CDUDESC] [nvarchar](150) NULL,
	[GRADEDESC] [nvarchar](150) NULL,
	[BASEMENTDESC] [nvarchar](150) NULL,
	[FAIRMARKETTOTAL] [decimal](19, 4) NULL,
	[COUNTYTOTAL] [decimal](19, 4) NULL,
	[HOMESTEADFLAG] [nvarchar](20) NULL,
	[SALEDATE] [date] NULL,
	[SALEPRICE] [decimal](19, 4) NULL,
	[LEGAL1] [nvarchar](500) NULL,
	[LEGAL2] [nvarchar](500) NULL,
	[LEGAL3] [nvarchar](500) NULL,
PRIMARY KEY CLUSTERED 
(
	[_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON, OPTIMIZE_FOR_SEQUENTIAL_KEY = OFF) ON [PRIMARY]
) ON [PRIMARY]
GO



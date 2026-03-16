import sqlalchemy
from sqlalchemy import create_engine
import pandas as pd
import urllib.parse
import os

# Load from .env if available
from dotenv import load_dotenv
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_SERVER = os.getenv("DB_SERVER")
DB_NAME = os.getenv("DB_NAME")
DB_DRIVER = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")

def get_engine():
    params = urllib.parse.quote_plus(
        f"Driver={{{DB_DRIVER}}};"
        f"Server={DB_SERVER};"
        f"Database={DB_NAME};"
        f"UID={DB_USER};"
        f"PWD={DB_PASSWORD};"
        f"TrustServerCertificate=yes;"
        f"Encrypt=no;"
        f"LongAsMax=Yes;"
        f"MaxLongVarcharSize=0;"
    )
    conn_str = f"mssql+pyodbc:///?odbc_connect={params}"
    return create_engine(conn_str, pool_size=5, max_overflow=10, pool_pre_ping=True)

engine = get_engine()

def fetch_month_data(year, month):
    query = f"""
    DECLARE @StartDate DATE = DATEFROMPARTS({year}, {month}, 1);
    DECLARE @EndDate DATE = DATEADD(MONTH, 1, @StartDate);

    SELECT
        [User],
        [Timestamp],
        JSON_VALUE(Properties, '$.Cohort.Count') AS CohortCount,
        (
            SELECT STRING_AGG(J.value, CHAR(10))
            FROM OPENJSON(JSON_QUERY(Properties, '$.Cohort.SqlStatements')) AS J
        ) AS SqlStatements
    FROM dbo.UsageLog
    WHERE MessageTemplate LIKE '%FullCount cohort retrieved%'
    AND [Timestamp] >= @StartDate
    AND [Timestamp] < @EndDate
    ORDER BY [Timestamp] DESC;
    """

    try:
        df = pd.read_sql(query, engine)
        return df
    except Exception as e:
        print("Database error:", e)
        return pd.DataFrame()

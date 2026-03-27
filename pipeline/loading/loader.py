import duckdb
import polars as pl
from loguru import logger
import re

class DuckDBLoader:
    def __init__(self, db_path="sentinel_store.db"):
        self.conn = duckdb.connect(db_path)
        logger.info(f"Connected to DuckDB at {db_path}")

    def load_dataframe(self, table_name: str, df: pl.DataFrame):
        """Register Polars DF and insert into DuckDB."""
        if not re.match(r"^[a-zA-Z_][a-zA-Z0-9_]*$", table_name):
            logger.error(f"Invalid table name: {table_name}")
            raise ValueError(f"Invalid table name: {table_name}")
            
        if df.is_empty():
            logger.warning(f"Skipping load for table {table_name}: DataFrame is empty")
            return

        logger.info(f"Loading {len(df)} rows into table: {table_name}")
        try:
            self.conn.execute(f"CREATE TABLE IF NOT EXISTS {table_name} AS SELECT * FROM df WHERE 1=0")
            self.conn.execute(f"INSERT INTO {table_name} SELECT * FROM df")
            logger.success(f"Successfully loaded {len(df)} records into {table_name}")
        except Exception as e:
            logger.error(f"Failed to load data into {table_name}: {e}")

if __name__ == "__main__":
    # Test
    # loader = DuckDBLoader()
    # loader.load_dataframe("sales", some_df)
    pass

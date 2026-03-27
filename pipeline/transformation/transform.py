import polars as pl
from loguru import logger

class DataTransformer:
    def __init__(self):
        logger.info("Initializing Polars DataTransformer")

    def transform_sales(self, df: pl.DataFrame) -> pl.DataFrame:
        """Example transformation: filter, rename, and aggregate."""
        logger.info(f"Transforming sales data: {len(df)} rows")
        
        return (
            df.lazy()
            .filter(pl.col("amount") > 0)
            .unique(subset=["transaction_id"])
            .with_columns([
                (pl.col("amount") * 0.15).alias("tax_amount"),
                (pl.col("amount") * 1.15).alias("total_price"),
                pl.col("timestamp").str.strptime(pl.Datetime, "%Y-%m-%d %H:%M:%S")
            ])
            .sort("timestamp")
            .fill_null(strategy="forward")
            .collect()
        )

# Mocking a load for testing
if __name__ == "__main__":
    test_data = pl.DataFrame({
        "transaction_id": ["tx1", "tx2", "tx3"],
        "amount": [10, 20, -5],
        "timestamp": ["2026-03-27 10:00:00", "2026-03-27 11:00:00", "2026-03-27 12:00:00"]
    })
    transformer = DataTransformer()
    transformed = transformer.transform_sales(test_data)
    print(transformed)

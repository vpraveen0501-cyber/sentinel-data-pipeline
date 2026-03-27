import polars as pl
from loguru import logger
from typing import List, Tuple
from .schemas import SalesRecord
from pydantic import ValidationError

class DataValidator:
    def __init__(self):
        logger.info("Initializing DataValidator with Pydantic schemas")

    def validate_sales(self, df: pl.DataFrame) -> Tuple[pl.DataFrame, pl.DataFrame]:
        """
        Validate records in a Polars DataFrame using Pydantic.
        Returns a tuple of (valid_df, invalid_df).
        """
        if df.is_empty():
            return pl.DataFrame(), pl.DataFrame()

        records = df.to_dicts()
        valid_records = []
        invalid_records = []

        for record in records:
            try:
                # Basic cleanup: convert types if necessary
                validated = SalesRecord(**record)
                valid_records.append(validated.model_dump())
            except (ValidationError, ValueError) as e:
                record["error_message"] = str(e)
                invalid_records.append(record)

        valid_df = pl.from_dicts(valid_records) if valid_records else pl.DataFrame(schema=df.schema)
        invalid_df = pl.from_dicts(invalid_records) if invalid_records else pl.DataFrame()

        logger.info(f"Validation complete: {len(valid_df)} valid, {len(invalid_df)} invalid records")
        return valid_df, invalid_df

import polars as pl
import os
from loguru import logger

class DataIngestor:
    def __init__(self, input_dir: str):
        self.input_dir = input_dir
        if not os.path.exists(input_dir):
            os.makedirs(input_dir)
            logger.warning(f"Input directory {input_dir} did not exist, created it.")
        logger.info(f"Ingestor initialized for directory: {input_dir}")

    def ingest_all(self) -> pl.DataFrame:
        dfs = []
        files = [f for f in os.listdir(self.input_dir) if f.endswith(('.csv', '.json'))]
        
        if not files:
            logger.warning(f"No CSV or JSON files found in {self.input_dir}")
            return pl.DataFrame()

        for file in files:
            path = os.path.join(self.input_dir, file)
            try:
                if file.endswith(".csv"):
                    logger.info(f"Ingesting CSV: {file}")
                    dfs.append(pl.read_csv(path))
                elif file.endswith(".json"):
                    logger.info(f"Ingesting JSON: {file}")
                    dfs.append(pl.read_json(path))
            except Exception as e:
                logger.error(f"Failed to ingest {file}: {e}")
        
        if not dfs:
            return pl.DataFrame()
        
        return pl.concat(dfs, how="diagonal")

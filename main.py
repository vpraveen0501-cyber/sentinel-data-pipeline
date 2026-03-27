import click
import os
from loguru import logger
from pipeline.ingestion.ingest import DataIngestor
from pipeline.validation.validator import DataValidator
from pipeline.transformation.transform import DataTransformer
from pipeline.loading.loader import DuckDBLoader
from pipeline.monitoring.monitor import SentinelMonitor

@click.group()
def cli():
    """Sentinel ETL: Modern Data Pipeline CLI"""
    pass

@cli.command()
@click.option('--input-dir', default='./data', help='Directory containing input files (CSV/JSON)')
@click.option('--db-path', default='sentinel_store.db', help='Path to DuckDB database')
@click.option('--table', default='sales', help='Target table name')
def run(input_dir, db_path, table):
    """Run the complete ETL pipeline."""
    monitor = SentinelMonitor()
    monitor.log_step("Ingestion")
    
    ingestor = DataIngestor(input_dir)
    raw_df = ingestor.ingest_all()
    
    if raw_df.is_empty():
        logger.error("No data ingested. Exiting.")
        monitor.display_summary("FAILED", {"total_ingested": 0})
        return

    monitor.log_step("Validation")
    validator = DataValidator()
    valid_df, invalid_df = validator.validate_sales(raw_df)
    
    monitor.log_step("Transformation")
    transformer = DataTransformer()
    transformed_df = transformer.transform_sales(valid_df)
    
    monitor.log_step("Loading")
    loader = DuckDBLoader(db_path)
    loader.load_dataframe(table, transformed_df)
    
    metrics = {
        "total_ingested": len(raw_df),
        "valid_count": len(valid_df),
        "invalid_count": len(invalid_df),
        "loaded_count": len(transformed_df)
    }
    
    monitor.display_summary("SUCCESS", metrics)

if __name__ == "__main__":
    cli()

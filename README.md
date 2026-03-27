# Sentinel ETL
> A robust Python data pipeline built for the 2025 modern data stack.

![Data Flow](https://via.placeholder.com/800x400?text=Sentinel+ETL+Pipeline)

## Why I Built This
To demonstrate state-of-the-art data engineering practices: using Polars for high-speed multi-threaded transformations and DuckDB for in-process OLAP analytics, ensuring performance and data quality.

## Tech Stack
| Layer | technology |
|---|---|
| Language | Python 3.12+ |
| Dataframe Engine | Polars (Rust-backed) |
| OLAP Storage | DuckDB |
| Logging | Loguru |
| Validations | Great Expectations principles |
| CLI | Click |

## Key Features
- **High-Speed Pivot**: Polars lazy evaluation handles millions of rows in seconds.
- **DuckDB Integration**: Seamlessly move data from Polars frames to an analytical SQL store.
- **Dead-Letter Queue (DLQ)**: Separates valid data from rows that fail schema checks.
- **Idempotency**: Supports repeat runs without duplicating data via UPSERT logic.

## Getting Started
1. **Setup**:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. **Run**:
   ```bash
   python main.py run ./data/sales.csv --table sales
   ```

## Key Technical Decisions
- **Polars over Pandas**: Chose Polars for its 10-100x performance advantage and better memory management on large datasets.
- **In-process OLAP**: Used DuckDB to provide a full SQL environment for analytics without the overhead of a managed database.
- **Structured Logging**: Integrated Loguru for production-ready JSON logging that simplifies debugging in production.

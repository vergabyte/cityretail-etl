# CityRetail ETL Pipeline

Dockerized ETL pipeline for loading retail sales data into PostgreSQL with automated data quality checks and KPI views.

---

## Quick Start
```bash
# 1. Clone and navigate
git clone https://github.com/pvergas/cityretail.git
cd cityretail

# 2. Add CSV files to data/raw/
# Required: calendar.csv, cities_lookup.csv, products.csv, sales.csv, stores.csv

# 3. Configure credentials
cp .env.example .env
# Edit .env with your PostgreSQL password

# 4. Run pipeline
make all
```

---

## Commands
```bash
make all      # Clean build and run full ETL
make force    # Reprocess all raw data
make clean    # Stop and remove containers
make rebuild  # Rebuild Docker images
```

---

## Project Structure
```
cityretail/
├── src/
│   ├── config.py        # Configuration and paths
│   ├── extract.py       # Load raw CSV data
│   ├── transform.py     # Clean and enrich data
│   ├── load.py          # Load to PostgreSQL
│   └── main.py          # ETL orchestration
├── sql/
│   ├── schema.sql       # Star schema DDL
│   ├── views.sql        # KPI views
│   └── indexes.sql      # Performance indexes
├── data/
│   ├── raw/             # Input CSVs (git-ignored)
│   ├── processed/       # Cleaned CSVs (git-ignored)
│   └── logs/            # ETL logs (git-ignored)
├── docker-compose.yml
├── Dockerfile
├── Makefile
└── requirements.txt
```

---

## Database Access
```bash
# Connect to database
docker exec -it cityretail-db-1 psql -U postgres -d cityretail

# Export database
docker exec -t cityretail-db-1 pg_dump -U postgres -d cityretail > dump.sql
```

---

## KPI Views

- `v_monthly_sales` - Sales aggregated by month
- `v_weekly_sales` - Sales aggregated by week
- `v_sales_by_region` - Regional performance
- `v_product_performance` - Product-level metrics with margin
- `v_monthly_sales_by_category` - Category trends
- `v_weekend_sales_comparison` - Weekend vs weekday analysis

---

## Stack

- **Python 3.11** - ETL logic
- **PostgreSQL 15** - Data warehouse
- **Docker** - Containerization
- **pandas** - Data processing
- **loguru** - Logging

---
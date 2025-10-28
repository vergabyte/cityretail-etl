# TODO

## Scheduling

- [ ] Add automated scheduler for daily ETL runs
  - Options: cron, systemd timer, Python schedule library
  - Target: Daily at 2 AM UTC
  - Must handle failures gracefully

### Data Quality
- [ ] Add pre-load validation checks
  - Row count within expected range
  - No nulls in critical columns (productid, storeid, etc.)
  - Date ranges are reasonable
- [ ] Add post-load verification
  - Compare row counts: CSV vs DB
  - Check referential integrity


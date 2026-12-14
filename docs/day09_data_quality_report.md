
# Day 9 — Data Quality Report

## Dataset Overview
- Dataset: bus_arrivals_with_delays.csv
- Total records: 10
- Total columns: 7

## Data Quality Checks

| Check | Result |
|---|---:|
| Duplicate rows | 0 |
| Duplicate arrival IDs | 0 |
| Missing values | 0 |
| Negative delays | 0 |
| Delays greater than 15 minutes | 1 |

## Delay Statistics

- Average delay: 6.1 minutes
- Median delay: 3 minutes
- Minimum delay: 1 minute
- Maximum delay: 17 minutes
- Standard deviation: 5.49 minutes

## Key Finding

The average bus delay is 6.1 minutes.
The median delay is 3 minutes, indicating that
some unusually delayed buses increase the average.

Bus B103 recorded the highest delay at 17 minutes.

## Limitations

- The dataset contains only 10 simulated records.
- All records belong to one route and one stop.
- These results cannot represent the entire transit network.
- Passenger waiting time cannot be measured directly
  without passenger arrival and boarding observations.

## Conclusion

The dataset passes the checks for duplicates,
missing values, and negative delays. Further analysis
requires a larger and more representative dataset.

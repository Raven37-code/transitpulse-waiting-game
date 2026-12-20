# TransitPulse — The Waiting Game

## Business Question

How consistent are bus arrival intervals, and what patterns in delays and bus bunching could indicate service reliability problems?

## Project Goal

Analyze simulated bus arrival data to examine delays, arrival intervals (headways), and potential bus bunching. Identify patterns and develop recommendations for further investigation.

## Project Scope

This project analyzes 10 simulated bus arrivals on Route R01 at Stop S01 during a morning period.

The analysis examines:
- Bus arrival delays.
- Time gaps between consecutive bus arrivals.
- Potential bus bunching indicators.
- Variation in arrival intervals.
- A hypothetical scenario comparing observed headways with a consistent 10-minute target.

## Tools

- **SQL / PostgreSQL:** Data querying and relational analysis.
- **Python:** Data cleaning, analysis, and visualization using pandas and Matplotlib.
- **Power BI:** Interactive dashboard and KPI reporting.
- **Git and GitHub:** Version control and project documentation.

## Key Findings

- Average bus delay: 6.1 minutes.
- Maximum observed delay: 17 minutes.
- Average headway: approximately 10.11 minutes.
- Maximum observed headway: 25 minutes.
- Two potential bunching indicators were identified, with arrival gaps of 2 minutes.
- The observed average headway was close to the hypothetical 10-minute target, but individual gaps varied considerably.

## Important Limitations

The dataset is simulated and contains only 10 arrivals from one route and one stop. It is not representative of an entire transport network.

Passenger waiting time cannot be measured because passenger arrival and boarding times were not collected. Bus headway is the time between consecutive bus arrivals, not the actual time a passenger waits.

The findings are exploratory and should not be treated as evidence of real-world transit performance.

## Project Status

Portfolio capstone project — 21-day analysis and documentation project.
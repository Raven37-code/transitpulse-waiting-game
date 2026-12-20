# TransitPulse — The Waiting Game
## Day 18: Findings and Recommendations

### 1. Project Overview

TransitPulse analyses simulated bus arrival data to examine bus delays, arrival gaps (headways), and potential bus bunching.

The analysis covers 10 simulated bus arrivals on Route R01 at Stop S01.

### 2. Key Findings

**Finding 1: Bus delays vary considerably.**

- Average bus delay: 6.1 minutes.
- Median bus delay: 3 minutes.
- Maximum bus delay: 17 minutes.
- Bus B103 recorded the highest delay of 17 minutes.

This suggests that some arrivals experienced substantially greater delays than others within the sample.

**Finding 2: Bus arrival gaps are inconsistent.**

- Average headway: 10.11 minutes.
- Minimum headway: 2 minutes.
- Maximum headway: 25 minutes.
- One long gap exceeded 15 minutes.

The observed arrival gaps varied considerably around the assumed 10-minute scheduled interval.

**Finding 3: Potential bus bunching events were identified.**

Two headways were below the 5-minute threshold:

- B104: 2 minutes.
- B107: 2 minutes.

These are potential bunching indicators that warrant further investigation. They do not independently prove operational bus bunching.

**Finding 4: Delay and headway show a positive association.**

The Pearson correlation coefficient between bus delay and headway was 0.587, based on nine paired observations.

This indicates a moderate positive linear association in this small sample. It does not establish that longer headways cause greater delays.

### 3. Recommendations

1. **Investigate high-delay arrivals:** Review the circumstances associated with B103's 17-minute delay.
2. **Monitor short arrival gaps:** Investigate the two headways below five minutes to determine whether they reflect potential bunching.
3. **Monitor long gaps:** Examine the 25-minute headway to understand why such a large gap occurred.
4. **Improve data collection:** Collect arrival observations across multiple routes, stops, and time periods.
5. **Collect passenger data:** Record passenger arrival and boarding times to measure actual passenger waiting time.

### 4. Data Limitations

- The dataset contains only 10 simulated bus arrivals.
- All observations relate to one route (R01) and one stop (S01).
- The data covers a limited morning operating period.
- Passenger arrival and boarding times are unavailable, so actual passenger waiting time cannot be calculated.
- The correlation analysis uses only nine paired observations.
- The results cannot be generalised to an actual transit network.

### 5. Conclusion

The analysis identified variation in bus delays and arrival gaps, including two potential bunching events and one long arrival gap.

These findings demonstrate how basic data analysis can help identify operational patterns that deserve further investigation.

However, the results are exploratory and based entirely on simulated data. More extensive real-world observations are required before drawing conclusions about actual transit performance.

---

*Project: TransitPulse — The Waiting Game*  
*Analysis stage: Day 18 of 21*
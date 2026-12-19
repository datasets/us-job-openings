US employers posted a record 12.3 million job openings in March 2022, about two for every unemployed person. In October 2026 there were 7.7 million (preliminary), up from 6.6 million in December 2025 and a little above the 2019 average of 7.2 million. Hiring has slowed: the hires rate fell to 3.1% of employment in February 2026, a rate last seen in January 2011, apart from April 2020. This dataset has monthly job openings, hires, quits, layoffs and total separations since December 2000, as numbers and rates, for the whole economy and 27 industries, from the Bureau of Labor Statistics' Job Openings and Labor Turnover Survey (JOLTS).

## What stands out

- **Low hiring, low firing.** Since 2025 the hires rate has stayed between 3.1% and 3.5%, against 3.9% in 2019, while layoffs have stayed at 1.0% to 1.2% of employment, close to the record low of 0.9%, reached in 2021-22 and 2024.
- **The quits boom is over.** The quits rate peaked at 3.0% in November 2021 and again in April 2022, the fastest rate in the series; it was 2.1% in October 2026, below the 2019 average of 2.3%.
- **Openings per unemployed person** went from one opening for every 6.5 unemployed people in July 2009 to two openings for every one in February 2022; in October 2026 there were slightly more openings than unemployed people (0.9 unemployed per opening).

## Data

- `data/us-job-openings-monthly.csv`: total nonfarm, one row per month: job openings, hires, quits, layoffs and discharges, and total separations, each in thousands and as a rate, plus unemployed people per opening.
- `data/us-job-openings-by-industry.csv`: the same measures (without unemployed per opening) for 27 industries, one row per industry per month. Industry groups overlap (Total private contains Manufacturing, which contains Durable goods), so don't add rows up.

## Caveats

- **Seasonally adjusted, and the latest month is preliminary;** BLS revises it the next month, and revises earlier seasonally adjusted data once a year.
- **Rates are rounded to one decimal,** so records and "lowest since" comparisons are often ties (the 0.9% layoffs low occurs in 12 months).
- **Openings are counted on the last business day of the month;** hires, quits and layoffs are counted over the month.

## Source and licence

U.S. Bureau of Labor Statistics, [Job Openings and Labor Turnover Survey](https://www.bls.gov/jlt/), from the [JOLTS database files](https://download.bls.gov/pub/time.series/jt/), retrieved 19 December 2026 and archived in `archive/`.

BLS data are US Government works in the public domain; BLS asks to be cited ("Source: U.S. Bureau of Labor Statistics").

Changes made here: kept the seasonally adjusted national series (BLS also publishes unadjusted, state and establishment-size series) and reshaped them to one row per month (and per industry).

## Upkeep

Living: updated monthly. A GitHub Actions workflow re-downloads the BLS files a few days after each month's JOLTS release, rebuilds `data/`, checks it with the DataPressr data gate and commits any change.

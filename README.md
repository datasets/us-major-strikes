In 1952, 470 major strikes and lockouts began in the United States. In 2009 there were 5. In 2023-2025 there were about 30 a year, the most since 2000. This dataset has the Bureau of Labor Statistics' count of work stoppages involving 1,000 or more workers for every year since 1947, with the workers involved and days idle, and a list of each such stoppage since 1993: employer, union, place, industry, dates, workers and days idle.

## What stands out

- **From hundreds a year to a handful.** Major stoppages averaged about 350 a year in the 1950s and still 290 in the 1970s. They fell from 187 in 1980 to 96 in 1982 and 44 in 1990, and averaged 15 a year in the 2010s; the low was 5, in 2009.
- **A partial comeback in 2023-2025.** 33 major stoppages began in 2023, 31 in 2024 and 30 in 2025, about double the 2010s average. 2023 had 16.7 million days idle, the most since 2000, with the actors' strike (160,000 workers), Kaiser Permanente (76,000), Los Angeles schools (65,000) and the car makers (50,000). By other measures the comeback is weaker: more workers were involved in 2018 (485,000) than in any of these years, and days idle were back down to 2 million in 2025.
- **Still far below the past.** 459,000 workers were involved in stoppages that began in 2023; in 1952 it was 2.7 million.

## Data

- `data/major-strikes-annual.csv`: one row per year since 1947: stoppages beginning and in effect, workers involved (thousands), days idle (thousands) and days idle as a share of working time.
- `data/major-strikes.csv`: one row per stoppage of 1,000 or more workers since 1993 (724 stoppages; the earliest still ran into 1993 from 1988), with an identifier made here, employer, states, area, ownership, industry code (NAICS; often only to sector level), union, start and end dates, whether it was ongoing when the listing was last updated, workers and cumulative days idle.

## Caveats

- **Only big stoppages.** BLS counts strikes and lockouts involving 1,000 or more workers that last at least one full shift; most strikes are smaller and are not counted.
- **Strikes and lockouts together.** BLS does not separate them.
- **Workers count once per stoppage.** Someone in two stoppages in a year counts twice; workers are rounded to the nearest thousand to 1980 and the nearest hundred from 1981.
- **Some columns start later.** Stoppages and workers "in effect" (including those that began in earlier years) start in 1981; the share of working time is not updated after 2023.

## Source and licence

US Bureau of Labor Statistics, Work Stoppages program: [annual work stoppages involving 1,000 or more workers, 1947-present](https://www.bls.gov/web/wkstp/annual-listing.htm) and the [monthly listing](https://www.bls.gov/web/wkstp/monthly-listing.xlsx) of stoppages since 1993, retrieved 18 December 2026; copies are in `archive/`.

Public domain. BLS [copyright information](https://www.bls.gov/opub/copyright-information.htm): "everything that we publish, both in hard copy and electronically, is in the public domain ... although we do ask that you cite the Bureau of Labor Statistics as the source." Credit: "Source: US Bureau of Labor Statistics, Work Stoppages program."

Changes made here: the annual HTML table and the stoppage list turned into CSV, footnote markers replaced (not available is blank; under 0.005% is 0), ownership labels made consistent and ongoing stoppages flagged.

## Upkeep

Living, updated annually (checked monthly). BLS publishes the annual figures each February and updates the listing during the year (both were last updated in February 2026, with stoppages to December 2025); a GitHub Action (`.github/workflows/update.yml`) runs on the 12th of each month, re-downloads both files, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.

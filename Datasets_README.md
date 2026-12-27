# Applied Econ Lab data

These five deterministic synthetic CSV files are original teaching material, inspired by questions in development economics. They are not estimates for India or records of real people. They may be reused and adapted for learning.

| File | Observation | Variables and units |
| --- | --- | --- |
| wages.csv | Worker | schooling and experience in years, urban 1/0, daily wage in rupees. Worker W72 is an intentionally influential case. |
| households.csv | Household | income and food spending in thousands of rupees, household size as a count, enrolled 1/0. |
| farms.csv | Farm | hectares, irrigated 1/0, output in tonnes. Error variance rises with farm size by design. |
| prices.csv | Month, January 2020–December 2024 | Food and services price indexes have distinct shocks. Wholesale and retail share a common trending component. Index values are illustrative and are not official CPI. |
| markets.csv | Market | Standardised simulated rainfall shock, price in generic currency units, quantity in generic units. Structural demand slope is −2. |

The notebooks use the Python standard library and the included data/econlab.py helper. The workbooks reference selected printed sections from the first edition of Mukherjee, White and Wuyts (Routledge, 1998).

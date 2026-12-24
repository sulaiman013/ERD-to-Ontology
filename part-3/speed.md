# Speed: the same ten requests

Median / slowest of 20, in milliseconds. Written by `speed.py`. The database under our layer is DuckDB 1.5.5. Under Power BI it is the engine inside Power BI Desktop.

| Request | Power BI | Own layer | The same SQL straight to DuckDB |
|---|---|---|---|
| The five agents with the most premium, and their loss ratio | 9.8 / 12.4 | 107.8 / 131.9 | 76.3 / 105.2 |
| Premium of policies with and without claims | 8.0 / 10.1 | 59.4 / 73.5 | 36.2 / 45.5 |
| Loss ratio of each state in 2022 and 2023 | 10.1 / 12.1 | 77.3 / 95.9 | 29.2 / 50.6 |
| Loss ratio of each year | 9.3 / 10.8 | 45.6 / 55.0 | 22.9 / 30.9 |
| The three agents with the most premium in 2024 | 8.6 / 12.3 | 80.6 / 114.4 | 48.9 / 78.1 |
| Five numbers for Tampa | 10.7 / 14.2 | 50.0 / 65.0 | 22.4 / 31.3 |
| The same five for Tampa in 2024 | 11.1 / 13.0 | 60.8 / 70.8 | 19.1 / 34.2 |
| Total loss by kind of catastrophe | 8.1 / 15.2 | 48.5 / 57.0 | 20.9 / 31.2 |
| Policies that had such a claim, by kind of catastrophe | 7.8 / 10.2 | 68.7 / 90.5 | 46.8 / 71.8 |
| Loss ratio in 2024 | 8.6 / 12.4 | 53.9 / 71.9 | 17.4 / 22.6 |
| **All of them** | 9.1 / 15.2 | 59.6 / 131.9 | 27.4 / 105.2 |
| A query that asks for nothing | 6.8 / 8.8 | | 0.5 / 0.5 |

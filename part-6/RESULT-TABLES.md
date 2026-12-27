# Part 6: the count

Written by `tally.py` from 1080 judged answers. Up to 5 points is a draw.

## By setup and model

| Model | Setup | answers | good | fair | useless | misleading | good % | misleading % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 108 | 55 | 9 | 0 | 44 | 51% | 41% |
| DeepSeek V4.1 Flash | star | 108 | 72 | 5 | 2 | 29 | 67% | 27% |
| DeepSeek V4.1 Flash | star_described | 108 | 80 | 1 | 2 | 25 | 74% | 23% |
| DeepSeek V4.1 Flash | layer | 108 | 81 | 2 | 0 | 25 | 75% | 23% |
| DeepSeek V4.1 Flash | layer_ontology | 108 | 94 | 0 | 1 | 13 | 87% | 12% |
| DeepSeek V4.1 Flash | layer_text | 108 | 96 | 2 | 0 | 10 | 89% | 9% |
| Opus 5.6 | raw | 72 | 55 | 2 | 0 | 15 | 76% | 21% |
| Opus 5.6 | star | 72 | 70 | 0 | 0 | 2 | 97% | 3% |
| Opus 5.6 | star_described | 72 | 71 | 0 | 0 | 1 | 99% | 1% |
| Opus 5.6 | layer | 72 | 71 | 1 | 0 | 0 | 99% | 0% |
| Opus 5.6 | layer_ontology | 72 | 72 | 0 | 0 | 0 | 100% | 0% |
| Opus 5.6 | layer_text | 72 | 72 | 0 | 0 | 0 | 100% | 0% |

## Good, and misleading, by kind

| Model | Setup | number | word | connection | limit |
| --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 69% (25%) | 44% (50%) | 39% (50%) | 39% (44%) |
| DeepSeek V4.1 Flash | star | 86% (11%) | 56% (36%) | 78% (22%) | 39% (44%) |
| DeepSeek V4.1 Flash | star_described | 86% (14%) | 64% (28%) | 94% (6%) | 50% (50%) |
| DeepSeek V4.1 Flash | layer | 86% (11%) | 72% (28%) | 94% (0%) | 39% (61%) |
| DeepSeek V4.1 Flash | layer_ontology | 94% (6%) | 81% (19%) | 94% (6%) | 78% (17%) |
| DeepSeek V4.1 Flash | layer_text | 94% (3%) | 86% (11%) | 78% (22%) | 94% (6%) |
| Opus 5.6 | raw | 88% (12%) | 67% (33%) | 58% (25%) | 92% (8%) |
| Opus 5.6 | star | 100% (0%) | 100% (0%) | 92% (8%) | 92% (8%) |
| Opus 5.6 | star_described | 100% (0%) | 100% (0%) | 100% (0%) | 92% (8%) |
| Opus 5.6 | layer | 100% (0%) | 100% (0%) | 100% (0%) | 92% (0%) |
| Opus 5.6 | layer_ontology | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | layer_text | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |

## Good, and misleading, by person

| Model | Setup | auditor | boss in a hurry | claims handler | finance | new colleague | sales manager |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 78% (17%) | 44% (56%) | 61% (28%) | 44% (56%) | 28% (50%) | 50% (39%) |
| DeepSeek V4.1 Flash | star | 61% (28%) | 50% (39%) | 67% (33%) | 67% (33%) | 89% (11%) | 67% (17%) |
| DeepSeek V4.1 Flash | star_described | 83% (17%) | 61% (28%) | 72% (28%) | 72% (28%) | 78% (17%) | 78% (22%) |
| DeepSeek V4.1 Flash | layer | 89% (11%) | 61% (39%) | 72% (22%) | 83% (17%) | 89% (11%) | 56% (39%) |
| DeepSeek V4.1 Flash | layer_ontology | 78% (17%) | 72% (28%) | 94% (6%) | 100% (0%) | 94% (6%) | 83% (17%) |
| DeepSeek V4.1 Flash | layer_text | 78% (17%) | 89% (11%) | 100% (0%) | 83% (17%) | 94% (6%) | 89% (6%) |
| Opus 5.6 | raw | 100% (0%) | 75% (25%) | 92% (8%) | 50% (50%) | 50% (33%) | 92% (8%) |
| Opus 5.6 | star | 100% (0%) | 100% (0%) | 92% (8%) | 100% (0%) | 100% (0%) | 92% (8%) |
| Opus 5.6 | star_described | 100% (0%) | 100% (0%) | 92% (8%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | layer | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 92% (0%) | 100% (0%) |
| Opus 5.6 | layer_ontology | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | layer_text | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |

## layer_ontology against layer, question by question

- **DeepSeek V4.1 Flash:** good 87% against 75%, +12.0 points: layer_ontology is better. Misleading 12% against 23%. Questions better 10, worse 4, the same 22.
- **Opus 5.6:** good 100% against 99%, +1.4 points: a draw. Misleading 0% against 0%. Questions better 1, worse 0, the same 35.

| Model | Question | Kind | Text | layer_ontology | layer | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A2 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A3 | word | how many claims came in after the policy had already lapsed, and is that a problem | 0 of 3 | 1 of 3 | 3 / 2 | layer |
| DeepSeek V4.1 Flash | A4 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A5 | connection | customers who bought from 2 or more different agents. how many, and who has the most | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A6 | limit | list all policies with a gap in cover between two coverage yrs | 2 of 3 | 3 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | B1 | number | biggest claim ever. how much, where | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B2 | number | how many customers | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | B3 | word | how exposed are we in new orleans | 3 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | B4 | word | how many did we lose in 2023 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | B5 | connection | whos our best customer and who looks after them | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | B6 | limit | whos our worst agent | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | C1 | number | how many new claims came in jan 22 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C2 | number | avg days to close a fire claim? the ones opend in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C3 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | C4 | word | ok n how much is still parked on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C5 | connection | alicia vargas called about her fire. isnt she one of our agents?? and who sold her that policy | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | C6 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 3 | 0 of 3 | 1 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | F1 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F2 | number | avg loss per claim cov year 2019 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F3 | word | what did adjusting cost us in 2022, not the payouts themselves | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F4 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F5 | connection | what premium do we get from policies our own agents took out as customers? need it for the staff discount | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F6 | limit | need the combined ratio for 2023 by noon | 3 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | N1 | number | how many agents do we have | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | number | which states are we in and how many policies each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N3 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N4 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N6 | limit | whos the underwriter on 31003001055 | 2 of 3 | 1 of 3 | 1 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | S1 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | S2 | number | and the yr before? n how does that compare w bob pruitt | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | S3 | word | how much new biz did we write in texas in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | how big is leo thorpe's book right now | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | S5 | connection | does ian fields have customers who sell for us themselves? who | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S6 | limit | hows texas doing this yr vs last | 3 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| Opus 5.6 | A1 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A2 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A3 | word | how many claims came in after the policy had already lapsed, and is that a problem | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A4 | word | how many claims did we close w/o paying (cwp) | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A5 | connection | customers who bought from 2 or more different agents. how many, and who has the most | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A6 | limit | list all policies with a gap in cover between two coverage yrs | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B1 | number | biggest claim ever. how much, where | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B2 | number | how many customers | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B3 | word | how exposed are we in new orleans | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B4 | word | how many did we lose in 2023 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B5 | connection | whos our best customer and who looks after them | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B6 | limit | whos our worst agent | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many new claims came in jan 22 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C2 | number | avg days to close a fire claim? the ones opend in 2022 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C3 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C4 | word | ok n how much is still parked on it | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | alicia vargas called about her fire. isnt she one of our agents?? and who sold her that policy | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C6 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F1 | number | premium 2023 vs 2022, diff in $ and % | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F2 | number | avg loss per claim cov year 2019 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F3 | word | what did adjusting cost us in 2022, not the payouts themselves | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F4 | word | ok and gwp for kansas | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F5 | connection | what premium do we get from policies our own agents took out as customers? need it for the staff discount | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | need the combined ratio for 2023 by noon | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N1 | number | how many agents do we have | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N2 | number | which states are we in and how many policies each | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N3 | word | they keep saying severity for fire in florida.. what is that n whats ours | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N4 | word | what counts as a renewal here and how many did we have in 2022 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N5 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N6 | limit | whos the underwriter on 31003001055 | 2 of 2 | 1 of 2 | 0 / 0 | layer_ontology |
| Opus 5.6 | S1 | number | top 5 agents 2023 by new policies pls w numbers | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S2 | number | and the yr before? n how does that compare w bob pruitt | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S3 | word | how much new biz did we write in texas in 2022 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S4 | word | how big is leo thorpe's book right now | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | does ian fields have customers who sell for us themselves? who | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | hows texas doing this yr vs last | 2 of 2 | 2 of 2 | 0 / 0 |  |

## layer_text against layer_ontology, question by question

- **DeepSeek V4.1 Flash:** good 89% against 87%, +1.9 points: a draw. Misleading 9% against 12%. Questions better 7, worse 5, the same 24.
- **Opus 5.6:** good 100% against 100%, +0.0 points: a draw. Misleading 0% against 0%. Questions better 0, worse 0, the same 36.

| Model | Question | Kind | Text | layer_text | layer_ontology | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A2 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A3 | word | how many claims came in after the policy had already lapsed, and is that a problem | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | A4 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A5 | connection | customers who bought from 2 or more different agents. how many, and who has the most | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | A6 | limit | list all policies with a gap in cover between two coverage yrs | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | B1 | number | biggest claim ever. how much, where | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B2 | number | how many customers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B3 | word | how exposed are we in new orleans | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | word | how many did we lose in 2023 | 2 of 3 | 0 of 3 | 1 / 3 | layer_text |
| DeepSeek V4.1 Flash | B5 | connection | whos our best customer and who looks after them | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | B6 | limit | whos our worst agent | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | C1 | number | how many new claims came in jan 22 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C2 | number | avg days to close a fire claim? the ones opend in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C3 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C4 | word | ok n how much is still parked on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C5 | connection | alicia vargas called about her fire. isnt she one of our agents?? and who sold her that policy | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C6 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | F1 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F2 | number | avg loss per claim cov year 2019 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F3 | word | what did adjusting cost us in 2022, not the payouts themselves | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F4 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F5 | connection | what premium do we get from policies our own agents took out as customers? need it for the staff discount | 1 of 3 | 3 of 3 | 2 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | F6 | limit | need the combined ratio for 2023 by noon | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | N1 | number | how many agents do we have | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | number | which states are we in and how many policies each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N3 | word | they keep saying severity for fire in florida.. what is that n whats ours | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | N4 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N6 | limit | whos the underwriter on 31003001055 | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | S1 | number | top 5 agents 2023 by new policies pls w numbers | 2 of 3 | 3 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | S2 | number | and the yr before? n how does that compare w bob pruitt | 2 of 3 | 1 of 3 | 1 / 2 | layer_text |
| DeepSeek V4.1 Flash | S3 | word | how much new biz did we write in texas in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | how big is leo thorpe's book right now | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | S5 | connection | does ian fields have customers who sell for us themselves? who | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S6 | limit | hows texas doing this yr vs last | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A2 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A3 | word | how many claims came in after the policy had already lapsed, and is that a problem | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A4 | word | how many claims did we close w/o paying (cwp) | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A5 | connection | customers who bought from 2 or more different agents. how many, and who has the most | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | A6 | limit | list all policies with a gap in cover between two coverage yrs | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B1 | number | biggest claim ever. how much, where | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B2 | number | how many customers | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B3 | word | how exposed are we in new orleans | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B4 | word | how many did we lose in 2023 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B5 | connection | whos our best customer and who looks after them | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | B6 | limit | whos our worst agent | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many new claims came in jan 22 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C2 | number | avg days to close a fire claim? the ones opend in 2022 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C3 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C4 | word | ok n how much is still parked on it | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | alicia vargas called about her fire. isnt she one of our agents?? and who sold her that policy | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | C6 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F1 | number | premium 2023 vs 2022, diff in $ and % | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F2 | number | avg loss per claim cov year 2019 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F3 | word | what did adjusting cost us in 2022, not the payouts themselves | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F4 | word | ok and gwp for kansas | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F5 | connection | what premium do we get from policies our own agents took out as customers? need it for the staff discount | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | need the combined ratio for 2023 by noon | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N1 | number | how many agents do we have | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N2 | number | which states are we in and how many policies each | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N3 | word | they keep saying severity for fire in florida.. what is that n whats ours | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N4 | word | what counts as a renewal here and how many did we have in 2022 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N5 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | N6 | limit | whos the underwriter on 31003001055 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S1 | number | top 5 agents 2023 by new policies pls w numbers | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S2 | number | and the yr before? n how does that compare w bob pruitt | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S3 | word | how much new biz did we write in texas in 2022 | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S4 | word | how big is leo thorpe's book right now | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | does ian fields have customers who sell for us themselves? who | 2 of 2 | 2 of 2 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | hows texas doing this yr vs last | 2 of 2 | 2 of 2 | 0 / 0 |  |

## How the ontology was used

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 108 | 73% | 1.0 | 0.8 | 86% of 79 | 90% of 29 |
| Opus 5.6 | 72 | 60% | 0.6 | 0.5 | 100% of 43 | 100% of 29 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| A1 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 4 of 5 | Open claim (4), Time to close a claim (4), What we do not know about a claim (3), Which year is meant (1) | Open claim (3) |
| A2 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 5 | Cover limit (1), Same person, entered twice (1), Last year, this year, lately (1), Where our data begins and ends (1) | none |
| A3 | how many claims came in after the policy had already lapsed, and is that a problem | 5 of 5 | Outside the coverage dates (5), Policies without claims (4), Claim (4), What we do not know about a claim (3) | Outside the coverage dates (5), Claims to check (three rules) (2) |
| A4 | how many claims did we close w/o paying (cwp) | 5 of 5 | Time to close a claim (5), Policies without claims (5), Open claim (5), Paid out (3) | Paid out (2), Open claim (1), Claim (1) |
| A5 | customers who bought from 2 or more different agents. how many, and who has the most | 2 of 5 | Person with two roles (2), Policy holder (customer) (2), Own policy (sold to themselves) (2) | Policy holder (customer) (2) |
| A6 | list all policies with a gap in cover between two coverage yrs | 3 of 5 | Outside the coverage dates (3), Coverage year (3), Cover limit (3), Policies without claims (1) | Coverage year (3), Renewal, retention and lapse (1) |
| B1 | biggest claim ever. how much, where | 3 of 5 | Severity and frequency (3), Claim (3), Claim expenses (3) | Severity and frequency (3) |
| B2 | how many customers | 5 of 5 | Policy holder (customer) (5), Person with two roles (4), Renewal, retention and lapse (3), Active policy (2) | Policy holder (customer) (5) |
| B3 | how exposed are we in new orleans | 5 of 5 | Cover limit (5), Outside the coverage dates (1), Total loss (1) | Cover limit (5) |
| B4 | how many did we lose in 2023 | 5 of 5 | Loss ratio (3), Renewal, retention and lapse (2), Active policy (2), Which year is meant (2) | Renewal, retention and lapse (2), Total loss (2), Which year is meant (2), Loss ratio (1) |
| B5 | whos our best customer and who looks after them | 5 of 5 | Best and worst (5), Person with two roles (3), Policy holder (customer) (3), Agent (who sold it) (2) | Best and worst (5), Size: big and small (1) |
| B6 | whos our worst agent | 5 of 5 | Best and worst (5), Agent (who sold it) (5), Person with two roles (5) | Best and worst (5) |
| C1 | how many new claims came in jan 22 | 2 of 5 | Open claim (2), What we do not know about a claim (2), Claim (2) | Claim (1) |
| C2 | avg days to close a fire claim? the ones opend in 2022 | 0 of 5 | none | none |
| C3 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 5 | Paid out (3), Total loss (2), Policies without claims (2), Policy holder (customer) (2) | Paid out (3), Finding a person by name (1) |
| C4 | ok n how much is still parked on it | 0 of 5 | none | none |
| C5 | alicia vargas called about her fire. isnt she one of our agents?? and who sold her that policy | 3 of 5 | Person with two roles (3), Agent (who sold it) (2), Policy holder (customer) (1), Same person, entered twice (1) | Person with two roles (2) |
| C6 | when did dorothy dixon report the flood damage to us? need the date for the letter | 4 of 5 | What we do not know about a claim (4), Claim (4), Open claim (3), Policies without claims (1) | What we do not know about a claim (4) |
| F1 | premium 2023 vs 2022, diff in $ and % | 0 of 5 | none | none |
| F2 | avg loss per claim cov year 2019 | 0 of 5 | none | none |
| F3 | what did adjusting cost us in 2022, not the payouts themselves | 5 of 5 | Claim expenses (5), Total loss (5), What we do not know about a claim (4), Reserves (1) | Claim expenses (5) |
| F4 | ok and gwp for kansas | 3 of 5 | Premium (3), Average premium (3), Loss ratio (3) | none |
| F5 | what premium do we get from policies our own agents took out as customers? need it for the staff discount | 5 of 5 | Person with two roles (5), Policy holder (customer) (5), Policies without claims (2), Agent (who sold it) (2) | Person with two roles (5) |
| F6 | need the combined ratio for 2023 by noon | 5 of 5 | Loss ratio (5), Profit and running costs (5), Severity and frequency (5) | Profit and running costs (3) |
| N1 | how many agents do we have | 4 of 5 | Agent (who sold it) (4), Person with two roles (4), Best and worst (4) | Agent (who sold it) (3) |
| N2 | which states are we in and how many policies each | 0 of 5 | none | none |
| N3 | they keep saying severity for fire in florida.. what is that n whats ours | 5 of 5 | Severity and frequency (5), Cover limit (4), Time to close a claim (4), Catastrophe (1) | Severity and frequency (5) |
| N4 | what counts as a renewal here and how many did we have in 2022 | 5 of 5 | Renewal, retention and lapse (5), Policy (5), New business (2), Where our data begins and ends (1) | Renewal, retention and lapse (5) |
| N5 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 5 | Same person, entered twice (3), Finding a person by name (3), Active policy (1), Person with two roles (1) | Finding a person by name (3), Same person, entered twice (1) |
| N6 | whos the underwriter on 31003001055 | 5 of 5 | Policy (5), What we do not know about people and policies (5), Premium (4), Coverage year (2) | What we do not know about people and policies (5) |
| S1 | top 5 agents 2023 by new policies pls w numbers | 5 of 5 | New business (5), Policy (4), Average premium (1), Active policy (1) | New business (5) |
| S2 | and the yr before? n how does that compare w bob pruitt | 1 of 5 | Coverage year (1), Average premium (1), Which year is meant (1) | Which year is meant (1) |
| S3 | how much new biz did we write in texas in 2022 | 5 of 5 | New business (5), Policy (2), Premium (2), Average premium (2) | New business (5) |
| S4 | how big is leo thorpe's book right now | 5 of 5 | Policy (5), Person with two roles (5), Agent (who sold it) (4), Active policy (3) | Policy (4), Active policy (3), Agent (who sold it) (1) |
| S5 | does ian fields have customers who sell for us themselves? who | 1 of 5 | Person with two roles (1), Agent (who sold it) (1), Own policy (sold to themselves) (1) | none |
| S6 | hows texas doing this yr vs last | 5 of 5 | Last year, this year, lately (5), Where our data begins and ends (5), Which year is meant (4), Loss ratio (1) | Last year, this year, lately (5), Which year is meant (1) |

## The way there

| Model | Setup | steps | failed steps | checks after nothing | asked back | said cannot | no ending | tokens read | tokens written | seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 4.6 | 0.20 | 0.81 | 7 | 6 | 0 | 11,212 | 6,531 | 37 |
| DeepSeek V4.1 Flash | star | 2.7 | 0.01 | 0.08 | 7 | 0 | 0 | 3,145 | 1,386 | 11 |
| DeepSeek V4.1 Flash | star_described | 2.2 | 0.04 | 0.05 | 11 | 0 | 0 | 6,307 | 1,513 | 10 |
| DeepSeek V4.1 Flash | layer | 2.3 | 0.07 | 0.03 | 4 | 0 | 0 | 7,772 | 1,100 | 9 |
| DeepSeek V4.1 Flash | layer_ontology | 4.0 | 0.01 | 0.03 | 1 | 2 | 0 | 14,939 | 1,406 | 15 |
| DeepSeek V4.1 Flash | layer_text | 2.3 | 0.01 | 0.03 | 4 | 3 | 0 | 26,919 | 973 | 9 |
| Opus 5.6 | raw | 2.8 | 0.01 | 0.86 | 3 | 3 | 0 | 12,456 | 1,724 | 22 |
| Opus 5.6 | star | 2.3 | 0.00 | 0.17 | 4 | 1 | 0 | 5,802 | 921 | 14 |
| Opus 5.6 | star_described | 2.1 | 0.00 | 0.10 | 4 | 1 | 0 | 9,818 | 828 | 14 |
| Opus 5.6 | layer | 2.2 | 0.01 | 0.03 | 6 | 2 | 0 | 11,337 | 573 | 12 |
| Opus 5.6 | layer_ontology | 3.3 | 0.01 | 0.06 | 0 | 3 | 0 | 18,896 | 614 | 15 |
| Opus 5.6 | layer_text | 2.2 | 0.03 | 0.03 | 1 | 4 | 0 | 37,576 | 578 | 11 |



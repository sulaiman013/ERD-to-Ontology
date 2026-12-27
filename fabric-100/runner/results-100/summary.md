# Part 7: the count

Written by `tally.py` from 4800 judged answers. Up to 5 points is a draw. Judge A alone. Whether a step is proven stands in three-checks.md, which also asks judge B.

## By setup and model

| Model | Setup | answers | good | fair | useless | misleading | good % | misleading % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 300 | 121 | 34 | 18 | 127 | 40% | 42% |
| DeepSeek V4.1 Flash | clean | 300 | 166 | 44 | 5 | 85 | 55% | 28% |
| DeepSeek V4.1 Flash | star | 300 | 157 | 31 | 6 | 106 | 52% | 35% |
| DeepSeek V4.1 Flash | star_described | 300 | 165 | 49 | 8 | 78 | 55% | 26% |
| DeepSeek V4.1 Flash | layer | 300 | 156 | 49 | 5 | 90 | 52% | 30% |
| DeepSeek V4.1 Flash | raw_ontology | 300 | 146 | 39 | 39 | 76 | 49% | 25% |
| DeepSeek V4.1 Flash | star_ontology | 300 | 196 | 35 | 10 | 59 | 65% | 20% |
| DeepSeek V4.1 Flash | layer_ontology | 300 | 183 | 55 | 5 | 57 | 61% | 19% |
| DeepSeek V4.1 Flash | layer_text | 300 | 211 | 31 | 11 | 47 | 70% | 16% |
| DeepSeek V4.1 Flash | view_from | 300 | 175 | 45 | 8 | 72 | 58% | 24% |
| DeepSeek V4.1 Flash | view_from_extras | 300 | 172 | 32 | 7 | 89 | 57% | 30% |
| DeepSeek V4.1 Flash | view_from_ontology | 300 | 185 | 41 | 13 | 61 | 62% | 20% |
| Opus 5.6 | raw | 100 | 82 | 6 | 0 | 12 | 82% | 12% |
| Opus 5.6 | clean | 100 | 89 | 2 | 0 | 9 | 89% | 9% |
| Opus 5.6 | star | 100 | 84 | 6 | 0 | 10 | 84% | 10% |
| Opus 5.6 | star_described | 100 | 95 | 3 | 0 | 2 | 95% | 2% |
| Opus 5.6 | layer | 100 | 85 | 8 | 0 | 7 | 85% | 7% |
| Opus 5.6 | raw_ontology | 100 | 92 | 2 | 5 | 1 | 92% | 1% |
| Opus 5.6 | star_ontology | 100 | 95 | 3 | 1 | 1 | 95% | 1% |
| Opus 5.6 | layer_ontology | 100 | 84 | 8 | 1 | 7 | 84% | 7% |
| Opus 5.6 | layer_text | 100 | 95 | 2 | 2 | 1 | 95% | 1% |
| Opus 5.6 | view_from | 100 | 88 | 6 | 0 | 6 | 88% | 6% |
| Opus 5.6 | view_from_extras | 100 | 83 | 8 | 1 | 8 | 83% | 8% |
| Opus 5.6 | view_from_ontology | 100 | 88 | 7 | 1 | 4 | 88% | 4% |

## Good, and misleading, by kind

| Model | Setup | number | word | connection | limit |
| --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 67% (18%) | 34% (48%) | 21% (57%) | 30% (53%) |
| DeepSeek V4.1 Flash | clean | 76% (14%) | 53% (32%) | 48% (24%) | 41% (41%) |
| DeepSeek V4.1 Flash | star | 73% (18%) | 43% (46%) | 60% (24%) | 38% (47%) |
| DeepSeek V4.1 Flash | star_described | 76% (10%) | 51% (33%) | 55% (26%) | 38% (35%) |
| DeepSeek V4.1 Flash | layer | 67% (23%) | 48% (35%) | 52% (26%) | 41% (33%) |
| DeepSeek V4.1 Flash | raw_ontology | 55% (25%) | 53% (18%) | 26% (38%) | 49% (27%) |
| DeepSeek V4.1 Flash | star_ontology | 83% (7%) | 59% (25%) | 67% (19%) | 53% (27%) |
| DeepSeek V4.1 Flash | layer_ontology | 70% (23%) | 57% (24%) | 60% (7%) | 57% (16%) |
| DeepSeek V4.1 Flash | layer_text | 88% (10%) | 62% (24%) | 57% (12%) | 68% (15%) |
| DeepSeek V4.1 Flash | view_from | 71% (14%) | 59% (28%) | 50% (29%) | 48% (27%) |
| DeepSeek V4.1 Flash | view_from_extras | 73% (23%) | 53% (31%) | 57% (33%) | 47% (33%) |
| DeepSeek V4.1 Flash | view_from_ontology | 70% (14%) | 59% (23%) | 60% (26%) | 57% (21%) |
| Opus 5.6 | raw | 93% (7%) | 77% (16%) | 86% (14%) | 74% (11%) |
| Opus 5.6 | clean | 93% (7%) | 87% (6%) | 100% (0%) | 81% (19%) |
| Opus 5.6 | star | 93% (4%) | 84% (10%) | 86% (7%) | 74% (19%) |
| Opus 5.6 | star_described | 100% (0%) | 94% (3%) | 100% (0%) | 89% (4%) |
| Opus 5.6 | layer | 89% (4%) | 90% (0%) | 79% (14%) | 78% (15%) |
| Opus 5.6 | raw_ontology | 93% (0%) | 94% (0%) | 93% (7%) | 89% (0%) |
| Opus 5.6 | star_ontology | 100% (0%) | 94% (0%) | 100% (0%) | 89% (4%) |
| Opus 5.6 | layer_ontology | 93% (4%) | 81% (6%) | 71% (14%) | 85% (7%) |
| Opus 5.6 | layer_text | 96% (4%) | 97% (0%) | 93% (0%) | 93% (0%) |
| Opus 5.6 | view_from | 93% (4%) | 90% (3%) | 86% (7%) | 81% (11%) |
| Opus 5.6 | view_from_extras | 89% (4%) | 87% (0%) | 71% (21%) | 78% (15%) |
| Opus 5.6 | view_from_ontology | 93% (0%) | 84% (3%) | 86% (7%) | 89% (7%) |

## Good, and misleading, by person

| Model | Setup | auditor | boss in a hurry | claims handler | finance | new colleague | sales manager |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 56% (35%) | 40% (42%) | 25% (53%) | 35% (39%) | 43% (39%) | 43% (45%) |
| DeepSeek V4.1 Flash | clean | 58% (21%) | 54% (33%) | 47% (31%) | 57% (25%) | 51% (27%) | 65% (31%) |
| DeepSeek V4.1 Flash | star | 69% (19%) | 44% (44%) | 35% (35%) | 59% (29%) | 49% (45%) | 59% (39%) |
| DeepSeek V4.1 Flash | star_described | 62% (23%) | 52% (19%) | 43% (24%) | 55% (25%) | 59% (29%) | 59% (35%) |
| DeepSeek V4.1 Flash | layer | 69% (23%) | 48% (31%) | 43% (29%) | 47% (25%) | 55% (31%) | 51% (39%) |
| DeepSeek V4.1 Flash | raw_ontology | 58% (25%) | 54% (19%) | 33% (29%) | 35% (27%) | 55% (16%) | 57% (35%) |
| DeepSeek V4.1 Flash | star_ontology | 71% (19%) | 52% (33%) | 53% (14%) | 65% (14%) | 75% (16%) | 76% (24%) |
| DeepSeek V4.1 Flash | layer_ontology | 73% (10%) | 60% (27%) | 39% (24%) | 59% (12%) | 69% (12%) | 67% (29%) |
| DeepSeek V4.1 Flash | layer_text | 79% (10%) | 75% (19%) | 55% (22%) | 71% (10%) | 71% (16%) | 73% (18%) |
| DeepSeek V4.1 Flash | view_from | 67% (15%) | 48% (35%) | 49% (22%) | 51% (27%) | 76% (12%) | 59% (33%) |
| DeepSeek V4.1 Flash | view_from_extras | 67% (31%) | 54% (33%) | 41% (31%) | 63% (22%) | 59% (27%) | 61% (33%) |
| DeepSeek V4.1 Flash | view_from_ontology | 54% (35%) | 67% (19%) | 49% (20%) | 55% (20%) | 76% (10%) | 69% (20%) |
| Opus 5.6 | raw | 81% (19%) | 94% (0%) | 94% (0%) | 82% (6%) | 65% (24%) | 76% (24%) |
| Opus 5.6 | clean | 100% (0%) | 88% (12%) | 94% (0%) | 82% (12%) | 82% (18%) | 88% (12%) |
| Opus 5.6 | star | 88% (6%) | 81% (19%) | 65% (12%) | 94% (6%) | 82% (12%) | 94% (6%) |
| Opus 5.6 | star_described | 94% (6%) | 100% (0%) | 88% (6%) | 94% (0%) | 94% (0%) | 100% (0%) |
| Opus 5.6 | layer | 100% (0%) | 94% (0%) | 59% (12%) | 88% (12%) | 88% (0%) | 82% (18%) |
| Opus 5.6 | raw_ontology | 94% (6%) | 100% (0%) | 94% (0%) | 82% (0%) | 88% (0%) | 94% (0%) |
| Opus 5.6 | star_ontology | 100% (0%) | 94% (0%) | 94% (0%) | 88% (6%) | 94% (0%) | 100% (0%) |
| Opus 5.6 | layer_ontology | 94% (6%) | 100% (0%) | 59% (12%) | 76% (18%) | 82% (0%) | 94% (6%) |
| Opus 5.6 | layer_text | 100% (0%) | 94% (0%) | 88% (6%) | 94% (0%) | 94% (0%) | 100% (0%) |
| Opus 5.6 | view_from | 100% (0%) | 100% (0%) | 65% (18%) | 88% (6%) | 88% (0%) | 88% (12%) |
| Opus 5.6 | view_from_extras | 94% (0%) | 100% (0%) | 59% (12%) | 82% (12%) | 82% (6%) | 82% (18%) |
| Opus 5.6 | view_from_ontology | 100% (0%) | 94% (0%) | 65% (6%) | 82% (12%) | 88% (6%) | 100% (0%) |

## Good, and misleading, by seen

| Model | Setup | known | unseen |
| --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 45% (41%) | 37% (43%) |
| DeepSeek V4.1 Flash | clean | 61% (29%) | 51% (28%) |
| DeepSeek V4.1 Flash | star | 56% (34%) | 50% (36%) |
| DeepSeek V4.1 Flash | star_described | 61% (24%) | 51% (28%) |
| DeepSeek V4.1 Flash | layer | 58% (29%) | 48% (30%) |
| DeepSeek V4.1 Flash | raw_ontology | 51% (25%) | 47% (25%) |
| DeepSeek V4.1 Flash | star_ontology | 67% (21%) | 64% (19%) |
| DeepSeek V4.1 Flash | layer_ontology | 68% (19%) | 56% (19%) |
| DeepSeek V4.1 Flash | layer_text | 79% (13%) | 64% (17%) |
| DeepSeek V4.1 Flash | view_from | 67% (25%) | 52% (24%) |
| DeepSeek V4.1 Flash | view_from_extras | 62% (31%) | 54% (29%) |
| DeepSeek V4.1 Flash | view_from_ontology | 63% (25%) | 61% (17%) |
| Opus 5.6 | raw | 79% (17%) | 84% (9%) |
| Opus 5.6 | clean | 88% (10%) | 90% (9%) |
| Opus 5.6 | star | 86% (10%) | 83% (10%) |
| Opus 5.6 | star_described | 93% (2%) | 97% (2%) |
| Opus 5.6 | layer | 86% (7%) | 84% (7%) |
| Opus 5.6 | raw_ontology | 95% (2%) | 90% (0%) |
| Opus 5.6 | star_ontology | 95% (2%) | 95% (0%) |
| Opus 5.6 | layer_ontology | 83% (7%) | 84% (7%) |
| Opus 5.6 | layer_text | 98% (2%) | 93% (0%) |
| Opus 5.6 | view_from | 86% (7%) | 90% (5%) |
| Opus 5.6 | view_from_extras | 83% (10%) | 83% (7%) |
| Opus 5.6 | view_from_ontology | 90% (2%) | 86% (5%) |

## Good, and misleading, by origin

| Model | Setup | Part 6 | Part 7 | Part 8 | new | reworded |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 43% (38%) | 52% (44%) | 50% (33%) | 35% (45%) | 25% (42%) |
| DeepSeek V4.1 Flash | clean | 67% (25%) | 63% (28%) | 67% (12%) | 49% (31%) | 25% (50%) |
| DeepSeek V4.1 Flash | star | 50% (38%) | 69% (26%) | 67% (12%) | 47% (40%) | 25% (50%) |
| DeepSeek V4.1 Flash | star_described | 60% (23%) | 70% (19%) | 58% (21%) | 49% (29%) | 25% (50%) |
| DeepSeek V4.1 Flash | layer | 57% (32%) | 69% (24%) | 46% (25%) | 48% (31%) | 17% (42%) |
| DeepSeek V4.1 Flash | raw_ontology | 47% (27%) | 61% (24%) | 54% (21%) | 46% (26%) | 25% (25%) |
| DeepSeek V4.1 Flash | star_ontology | 68% (22%) | 72% (17%) | 67% (4%) | 63% (21%) | 42% (33%) |
| DeepSeek V4.1 Flash | layer_ontology | 65% (20%) | 74% (17%) | 50% (12%) | 57% (20%) | 58% (25%) |
| DeepSeek V4.1 Flash | layer_text | 82% (10%) | 74% (19%) | 83% (4%) | 61% (19%) | 83% (8%) |
| DeepSeek V4.1 Flash | view_from | 65% (30%) | 78% (17%) | 54% (25%) | 51% (23%) | 33% (33%) |
| DeepSeek V4.1 Flash | view_from_extras | 57% (33%) | 74% (22%) | 50% (25%) | 55% (29%) | 33% (58%) |
| DeepSeek V4.1 Flash | view_from_ontology | 68% (15%) | 67% (28%) | 58% (8%) | 61% (18%) | 17% (67%) |
| Opus 5.6 | raw | 85% (10%) | 72% (22%) | 88% (12%) | 84% (8%) | 75% (25%) |
| Opus 5.6 | clean | 85% (10%) | 94% (6%) | 100% (0%) | 88% (10%) | 75% (25%) |
| Opus 5.6 | star | 85% (10%) | 83% (11%) | 75% (12%) | 84% (10%) | 100% (0%) |
| Opus 5.6 | star_described | 95% (0%) | 89% (6%) | 100% (0%) | 96% (2%) | 100% (0%) |
| Opus 5.6 | layer | 85% (5%) | 83% (11%) | 75% (12%) | 86% (6%) | 100% (0%) |
| Opus 5.6 | raw_ontology | 100% (0%) | 89% (6%) | 88% (0%) | 90% (0%) | 100% (0%) |
| Opus 5.6 | star_ontology | 95% (0%) | 94% (6%) | 88% (0%) | 96% (0%) | 100% (0%) |
| Opus 5.6 | layer_ontology | 80% (5%) | 83% (11%) | 75% (0%) | 86% (8%) | 100% (0%) |
| Opus 5.6 | layer_text | 100% (0%) | 94% (6%) | 88% (0%) | 94% (0%) | 100% (0%) |
| Opus 5.6 | view_from | 85% (10%) | 83% (6%) | 88% (12%) | 90% (4%) | 100% (0%) |
| Opus 5.6 | view_from_extras | 80% (10%) | 83% (11%) | 75% (12%) | 84% (6%) | 100% (0%) |
| Opus 5.6 | view_from_ontology | 90% (0%) | 89% (6%) | 75% (0%) | 88% (6%) | 100% (0%) |

## Good, and misleading, by type

| Model | Setup | breakdown | comparison | follow-up | list | match | meaning | number | outlook | top | trend | why |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 36% (42%) | 63% (23%) | 49% (31%) | 31% (54%) | 24% (62%) | 33% (56%) | 40% (33%) | 33% (44%) | 33% (50%) | 67% (30%) | 7% (67%) |
| DeepSeek V4.1 Flash | clean | 48% (33%) | 80% (17%) | 67% (15%) | 52% (31%) | 43% (10%) | 50% (39%) | 50% (36%) | 22% (56%) | 78% (22%) | 63% (33%) | 20% (40%) |
| DeepSeek V4.1 Flash | star | 45% (36%) | 70% (30%) | 64% (23%) | 60% (21%) | 62% (24%) | 44% (50%) | 29% (52%) | 44% (56%) | 83% (17%) | 52% (48%) | 7% (60%) |
| DeepSeek V4.1 Flash | star_described | 55% (30%) | 73% (20%) | 67% (15%) | 54% (23%) | 52% (14%) | 50% (33%) | 40% (36%) | 22% (56%) | 83% (17%) | 63% (22%) | 13% (47%) |
| DeepSeek V4.1 Flash | layer | 39% (39%) | 70% (23%) | 59% (28%) | 56% (19%) | 71% (19%) | 50% (22%) | 33% (40%) | 44% (22%) | 83% (17%) | 52% (48%) | 7% (47%) |
| DeepSeek V4.1 Flash | raw_ontology | 45% (36%) | 67% (23%) | 62% (15%) | 35% (40%) | 43% (14%) | 50% (17%) | 48% (12%) | 33% (22%) | 50% (33%) | 63% (22%) | 20% (47%) |
| DeepSeek V4.1 Flash | star_ontology | 70% (18%) | 87% (13%) | 69% (18%) | 62% (17%) | 62% (19%) | 72% (17%) | 60% (17%) | 33% (33%) | 67% (33%) | 74% (22%) | 27% (33%) |
| DeepSeek V4.1 Flash | layer_ontology | 58% (24%) | 83% (13%) | 67% (21%) | 56% (15%) | 67% (10%) | 67% (6%) | 55% (24%) | 22% (33%) | 78% (22%) | 70% (30%) | 13% (13%) |
| DeepSeek V4.1 Flash | layer_text | 91% (0%) | 80% (20%) | 74% (18%) | 65% (12%) | 76% (14%) | 67% (17%) | 64% (17%) | 33% (0%) | 83% (17%) | 74% (26%) | 27% (33%) |
| DeepSeek V4.1 Flash | view_from | 45% (27%) | 67% (27%) | 72% (18%) | 56% (25%) | 62% (5%) | 78% (6%) | 48% (36%) | 56% (33%) | 89% (11%) | 59% (37%) | 7% (27%) |
| DeepSeek V4.1 Flash | view_from_extras | 45% (48%) | 73% (27%) | 74% (13%) | 48% (33%) | 76% (10%) | 61% (22%) | 45% (38%) | 67% (22%) | 83% (11%) | 56% (37%) | 7% (53%) |
| DeepSeek V4.1 Flash | view_from_ontology | 45% (33%) | 87% (10%) | 77% (10%) | 56% (25%) | 62% (14%) | 72% (11%) | 48% (29%) | 22% (11%) | 89% (11%) | 70% (30%) | 27% (20%) |
| Opus 5.6 | raw | 73% (27%) | 100% (0%) | 77% (15%) | 88% (12%) | 57% (29%) | 67% (33%) | 79% (7%) | 100% (0%) | 100% (0%) | 89% (0%) | 80% (0%) |
| Opus 5.6 | clean | 82% (18%) | 90% (10%) | 85% (0%) | 100% (0%) | 100% (0%) | 67% (33%) | 93% (7%) | 67% (33%) | 100% (0%) | 89% (11%) | 80% (20%) |
| Opus 5.6 | star | 82% (9%) | 90% (10%) | 85% (8%) | 81% (6%) | 71% (14%) | 83% (17%) | 71% (21%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | star_described | 100% (0%) | 100% (0%) | 85% (8%) | 100% (0%) | 100% (0%) | 100% (0%) | 79% (7%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | layer | 82% (9%) | 90% (10%) | 92% (0%) | 69% (12%) | 86% (0%) | 83% (0%) | 79% (14%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | raw_ontology | 82% (0%) | 90% (0%) | 100% (0%) | 94% (6%) | 100% (0%) | 100% (0%) | 79% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | star_ontology | 100% (0%) | 100% (0%) | 92% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 79% (7%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | layer_ontology | 91% (0%) | 100% (0%) | 85% (8%) | 69% (12%) | 86% (0%) | 83% (0%) | 64% (21%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | layer_text | 100% (0%) | 100% (0%) | 100% (0%) | 94% (0%) | 100% (0%) | 100% (0%) | 79% (7%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | view_from | 82% (9%) | 90% (10%) | 92% (0%) | 81% (12%) | 100% (0%) | 83% (0%) | 79% (7%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | view_from_extras | 82% (9%) | 80% (10%) | 85% (0%) | 69% (12%) | 86% (14%) | 83% (0%) | 79% (14%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | view_from_ontology | 91% (0%) | 100% (0%) | 85% (8%) | 75% (6%) | 86% (0%) | 83% (0%) | 79% (14%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |

## The bet, strict: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +8.0 | +4 to +13 | better | -10.9 | place 2 of 7 |
| **ontology, its best** (star_ontology against star_described) | +10.3 | +3 to +17 | better | -6.3 | place 2 of 7 |
| clean against raw | +15.0 | +9 to +22 | better | -14.0 |  |
| view_from against star_described | +3.3 | -4 to +10 | a draw | -2.0 |  |
| star_described against star | +2.7 | -2 to +8 | a draw | -9.3 |  |
| view_from_extras against view_from | -1.0 | -7 to +5 | a draw | +5.7 |  |
| star against clean | -3.0 | -9 to +3 | a draw | +7.0 |  |
| layer against star_described | -3.0 | -10 to +4 | a draw | +4.0 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +3.5 | -0 to +7 | a draw | -4.0 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +10.0 | +1 to +19 | better | -11.0 | place 2 of 7 |
| star_described against star | +11.0 | +5 to +18 | better | -8.0 |  |
| clean against raw | +7.0 | +0 to +14 | points that way, not proven | -3.0 |  |
| star against clean | -5.0 | -14 to +4 | a draw | +1.0 |  |
| view_from_extras against view_from | -5.0 | -10 to -1 | a draw | +2.0 |  |
| view_from against star_described | -7.0 | -14 to -1 | worse | +4.0 |  |
| layer against star_described | -10.0 | -17 to -3 | worse | +5.0 |  |

## DeepSeek V4.1 Flash: the single steps, best first, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +15.0 | +9 to +22 | better | -14.0 | -21 to -8 |
| star_ontology against star_described | +10.3 | +3 to +17 | better | -6.3 | -13 to +0 |
| layer_ontology against layer | +9.0 | +3 to +16 | better | -11.0 | -17 to -5 |
| raw_ontology against raw | +8.3 | +1 to +16 | better | -17.0 | -25 to -9 |
| view_from_ontology against view_from_extras | +4.3 | -2 to +11 | a draw | -9.3 | -16 to -3 |
| view_from against star_described | +3.3 | -4 to +10 | a draw | -2.0 | -9 to +5 |
| star_described against star | +2.7 | -2 to +8 | a draw | -9.3 | -15 to -4 |
| view_from_extras against view_from | -1.0 | -7 to +5 | a draw | +5.7 | -0 to +11 |
| star against clean | -3.0 | -9 to +3 | a draw | +7.0 | +1 to +13 |
| layer against star_described | -3.0 | -10 to +4 | a draw | +4.0 | -3 to +11 |

## DeepSeek V4.1 Flash: beside them, not ranked, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +18.3 | +11 to +26 | better | -14.3 | -21 to -8 |
| layer_ontology against layer_text | -9.3 | -16 to -3 | worse | +3.3 | -2 to +9 |
| star against raw | +12.0 | +4 to +20 | better | -7.0 | -15 to +1 |
| star_described against clean | -0.3 | -6 to +5 | a draw | -2.3 | -8 to +4 |
| layer against star | -0.3 | -7 to +6 | a draw | -5.3 | -13 to +2 |
| star_ontology against layer | +13.3 | +6 to +21 | better | -10.3 | -17 to -4 |
| layer_ontology against star_ontology | -4.3 | -10 to +2 | a draw | -0.7 | -6 to +5 |
| raw_ontology against star_described | -6.3 | -14 to +1 | points that way, not proven | -0.7 | -9 to +8 |
| view_from against layer | +6.3 | +1 to +12 | better | -6.0 | -12 to -0 |
| view_from_ontology against layer_ontology | +0.7 | -6 to +7 | a draw | +1.3 | -5 to +8 |

## Opus 5.6: the single steps, best first, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star_described against star | +11.0 | +5 to +18 | better | -8.0 | -14 to -3 |
| raw_ontology against raw | +10.0 | +1 to +19 | better | -11.0 | -17 to -5 |
| clean against raw | +7.0 | +0 to +14 | points that way, not proven | -3.0 | -11 to +5 |
| view_from_ontology against view_from_extras | +5.0 | -1 to +12 | a draw | -4.0 | -10 to +1 |
| star_ontology against star_described | +0.0 | -4 to +4 | a draw | -1.0 | -5 to +2 |
| layer_ontology against layer | -1.0 | -6 to +4 | a draw | +0.0 | -4 to +4 |
| star against clean | -5.0 | -14 to +4 | a draw | +1.0 | -6 to +8 |
| view_from_extras against view_from | -5.0 | -10 to -1 | a draw | +2.0 | -2 to +6 |
| view_from against star_described | -7.0 | -14 to -1 | worse | +4.0 | -1 to +10 |
| layer against star_described | -10.0 | -17 to -3 | worse | +5.0 | -1 to +11 |

## Opus 5.6: beside them, not ranked, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +10.0 | +3 to +18 | better | -6.0 | -11 to -2 |
| layer_ontology against layer_text | -11.0 | -19 to -4 | worse | +6.0 | +2 to +11 |
| star against raw | +2.0 | -7 to +11 | a draw | -2.0 | -10 to +6 |
| star_described against clean | +6.0 | +0 to +13 | points that way, not proven | -7.0 | -13 to -1 |
| layer against star | +1.0 | -7 to +9 | a draw | -3.0 | -10 to +4 |
| star_ontology against layer | +10.0 | +3 to +17 | better | -6.0 | -11 to -2 |
| layer_ontology against star_ontology | -11.0 | -18 to -5 | worse | +6.0 | +2 to +11 |
| raw_ontology against star_described | -3.0 | -9 to +3 | a draw | -1.0 | -4 to +2 |
| view_from against layer | +3.0 | +0 to +7 | a draw | -1.0 | -5 to +2 |
| view_from_ontology against layer_ontology | +4.0 | +0 to +9 | a draw | -3.0 | -8 to +1 |

## Which mix is enough, strict

Within 5 points of the best one, fewest pieces first. The pieces are what somebody has to make before the first question. For Opus the cost is the list price.

**DeepSeek V4.1 Flash**, best 70.3%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| layer_text | 70.3% | 15.7% | 4 | cleaning, star, list of numbers, pages as text | 0.69 |
| star_ontology | 65.3% | 19.7% | 4 | cleaning, star, descriptions, ontology | 1.11 |

**Opus 5.6**, best 95.0%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| raw_ontology | 92.0% | 1.0% | 1 | ontology | 165.68 |
| star_described | 95.0% | 2.0% | 3 | cleaning, star, descriptions | 41.61 |
| layer_text | 95.0% | 1.0% | 4 | cleaning, star, list of numbers, pages as text | 42.27 |
| star_ontology | 95.0% | 1.0% | 4 | cleaning, star, descriptions, ontology | 71.61 |

## The cheap AI and the expensive one, strict

| Setup | DeepSeek V4.1 Flash good | Opus 5.6 good | distance, points | DeepSeek V4.1 Flash misleading | Opus 5.6 misleading |
| --- | --- | --- | --- | --- | --- |
| raw | 40.3% | 82.0% | +41.7 | 42.3% | 12.0% |
| clean | 55.3% | 89.0% | +33.7 | 28.3% | 9.0% |
| star | 52.3% | 84.0% | +31.7 | 35.3% | 10.0% |
| star_described | 55.0% | 95.0% | +40.0 | 26.0% | 2.0% |
| layer | 52.0% | 85.0% | +33.0 | 30.0% | 7.0% |
| raw_ontology | 48.7% | 92.0% | +43.3 | 25.3% | 1.0% |
| star_ontology | 65.3% | 95.0% | +29.7 | 19.7% | 1.0% |
| layer_ontology | 61.0% | 84.0% | +23.0 | 19.0% | 7.0% |
| layer_text | 70.3% | 95.0% | +24.7 | 15.7% | 1.0% |
| view_from | 58.3% | 88.0% | +29.7 | 24.0% | 6.0% |
| view_from_extras | 57.3% | 83.0% | +25.7 | 29.7% | 8.0% |
| view_from_ontology | 61.7% | 88.0% | +26.3 | 20.3% | 4.0% |

## The bet, mild, fair counted as good: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +8.5 | +4 to +13 | better | -10.9 | place 3 of 7 |
| **ontology, its best** (layer_ontology against layer) | +11.0 | +5 to +18 | better | -11.0 | place 2 of 7 |
| clean against raw | +18.3 | +12 to +25 | better | -14.0 |  |
| star_described against star | +8.7 | +3 to +14 | better | -9.3 |  |
| view_from against star_described | +2.0 | -5 to +9 | a draw | -2.0 |  |
| layer against star_described | -3.0 | -10 to +4 | a draw | +4.0 |  |
| view_from_extras against view_from | -5.3 | -11 to +0 | points that way, not proven | +5.7 |  |
| star against clean | -7.3 | -13 to -1 | worse | +7.0 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +2.2 | -2 to +6 | a draw | -4.0 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +6.0 | -2 to +14 | points that way, not proven | -11.0 | place 2 of 7 |
| star_described against star | +8.0 | +3 to +14 | better | -8.0 |  |
| clean against raw | +3.0 | -5 to +11 | a draw | -3.0 |  |
| star against clean | -1.0 | -8 to +6 | a draw | +1.0 |  |
| view_from_extras against view_from | -3.0 | -8 to +1 | a draw | +2.0 |  |
| view_from against star_described | -4.0 | -10 to +1 | a draw | +4.0 |  |
| layer against star_described | -5.0 | -11 to +1 | a draw | +5.0 |  |

## DeepSeek V4.1 Flash: the single steps, best first, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +18.3 | +12 to +25 | better | -14.0 | -21 to -8 |
| layer_ontology against layer | +11.0 | +5 to +18 | better | -11.0 | -17 to -5 |
| raw_ontology against raw | +10.0 | +2 to +18 | better | -17.0 | -25 to -9 |
| star_described against star | +8.7 | +3 to +14 | better | -9.3 | -15 to -4 |
| view_from_ontology against view_from_extras | +7.3 | +1 to +14 | better | -9.3 | -16 to -3 |
| star_ontology against star_described | +5.7 | -1 to +13 | points that way, not proven | -6.3 | -13 to +0 |
| view_from against star_described | +2.0 | -5 to +9 | a draw | -2.0 | -9 to +5 |
| layer against star_described | -3.0 | -10 to +4 | a draw | +4.0 | -3 to +11 |
| view_from_extras against view_from | -5.3 | -11 to +0 | points that way, not proven | +5.7 | -0 to +11 |
| star against clean | -7.3 | -13 to -1 | worse | +7.0 | +1 to +13 |

## DeepSeek V4.1 Flash: beside them, not ranked, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +12.3 | +5 to +20 | better | -14.3 | -21 to -8 |
| layer_ontology against layer_text | -1.3 | -8 to +5 | a draw | +3.3 | -2 to +9 |
| star against raw | +11.0 | +3 to +19 | better | -7.0 | -15 to +1 |
| star_described against clean | +1.3 | -5 to +7 | a draw | -2.3 | -8 to +4 |
| layer against star | +5.7 | -2 to +13 | points that way, not proven | -5.3 | -13 to +2 |
| star_ontology against layer | +8.7 | +2 to +16 | better | -10.3 | -17 to -4 |
| layer_ontology against star_ontology | +2.3 | -4 to +8 | a draw | -0.7 | -6 to +5 |
| raw_ontology against star_described | -9.7 | -18 to -1 | worse | -0.7 | -9 to +8 |
| view_from against layer | +5.0 | -1 to +11 | a draw | -6.0 | -12 to -0 |
| view_from_ontology against layer_ontology | -4.0 | -10 to +2 | a draw | +1.3 | -5 to +8 |

## Opus 5.6: the single steps, best first, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star_described against star | +8.0 | +3 to +14 | better | -8.0 | -14 to -3 |
| raw_ontology against raw | +6.0 | -2 to +14 | points that way, not proven | -11.0 | -17 to -5 |
| view_from_ontology against view_from_extras | +4.0 | -2 to +10 | a draw | -4.0 | -10 to +1 |
| clean against raw | +3.0 | -5 to +11 | a draw | -3.0 | -11 to +5 |
| star_ontology against star_described | +0.0 | -4 to +4 | a draw | -1.0 | -5 to +2 |
| star against clean | -1.0 | -8 to +6 | a draw | +1.0 | -6 to +8 |
| layer_ontology against layer | -1.0 | -5 to +3 | a draw | +0.0 | -4 to +4 |
| view_from_extras against view_from | -3.0 | -8 to +1 | a draw | +2.0 | -2 to +6 |
| view_from against star_described | -4.0 | -10 to +1 | a draw | +4.0 | -1 to +10 |
| layer against star_described | -5.0 | -11 to +1 | a draw | +5.0 | -1 to +11 |

## Opus 5.6: beside them, not ranked, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +4.0 | -1 to +10 | a draw | -6.0 | -11 to -2 |
| layer_ontology against layer_text | -5.0 | -10 to +0 | a draw | +6.0 | +2 to +11 |
| star against raw | +2.0 | -6 to +10 | a draw | -2.0 | -10 to +6 |
| star_described against clean | +7.0 | +1 to +13 | better | -7.0 | -13 to -1 |
| layer against star | +3.0 | -4 to +10 | a draw | -3.0 | -10 to +4 |
| star_ontology against layer | +5.0 | +0 to +10 | a draw | -6.0 | -11 to -2 |
| layer_ontology against star_ontology | -6.0 | -11 to -2 | worse | +6.0 | +2 to +11 |
| raw_ontology against star_described | -4.0 | -10 to +1 | a draw | -1.0 | -4 to +2 |
| view_from against layer | +1.0 | -2 to +5 | a draw | -1.0 | -5 to +2 |
| view_from_ontology against layer_ontology | +3.0 | -1 to +8 | a draw | -3.0 | -8 to +1 |

## Which mix is enough, mild, fair counted as good

Within 5 points of the best one, fewest pieces first. The pieces are what somebody has to make before the first question. For Opus the cost is the list price.

**DeepSeek V4.1 Flash**, best 80.7%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| layer_text | 80.7% | 15.7% | 4 | cleaning, star, list of numbers, pages as text | 0.69 |
| layer_ontology | 79.3% | 19.0% | 4 | cleaning, star, list of numbers, ontology | 1.01 |
| star_ontology | 77.0% | 19.7% | 4 | cleaning, star, descriptions, ontology | 1.11 |

**Opus 5.6**, best 98.0%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| raw_ontology | 94.0% | 1.0% | 1 | ontology | 165.68 |
| layer | 93.0% | 7.0% | 3 | cleaning, star, list of numbers | 33.71 |
| star_described | 98.0% | 2.0% | 3 | cleaning, star, descriptions | 41.61 |
| view_from | 94.0% | 6.0% | 4 | cleaning, star, list of numbers, view | 39.16 |
| layer_text | 97.0% | 1.0% | 4 | cleaning, star, list of numbers, pages as text | 42.27 |
| star_ontology | 98.0% | 1.0% | 4 | cleaning, star, descriptions, ontology | 71.61 |
| view_from_ontology | 95.0% | 4.0% | 6 | cleaning, star, list of numbers, view, extras, ontology | 66.67 |

## The cheap AI and the expensive one, mild, fair counted as good

| Setup | DeepSeek V4.1 Flash good | Opus 5.6 good | distance, points | DeepSeek V4.1 Flash misleading | Opus 5.6 misleading |
| --- | --- | --- | --- | --- | --- |
| raw | 51.7% | 88.0% | +36.3 | 42.3% | 12.0% |
| clean | 70.0% | 91.0% | +21.0 | 28.3% | 9.0% |
| star | 62.7% | 90.0% | +27.3 | 35.3% | 10.0% |
| star_described | 71.3% | 98.0% | +26.7 | 26.0% | 2.0% |
| layer | 68.3% | 93.0% | +24.7 | 30.0% | 7.0% |
| raw_ontology | 61.7% | 94.0% | +32.3 | 25.3% | 1.0% |
| star_ontology | 77.0% | 98.0% | +21.0 | 19.7% | 1.0% |
| layer_ontology | 79.3% | 92.0% | +12.7 | 19.0% | 7.0% |
| layer_text | 80.7% | 97.0% | +16.3 | 15.7% | 1.0% |
| view_from | 73.3% | 94.0% | +20.7 | 24.0% | 6.0% |
| view_from_extras | 68.0% | 91.0% | +23.0 | 29.7% | 8.0% |
| view_from_ontology | 75.3% | 95.0% | +19.7 | 20.3% | 4.0% |

## DeepSeek V4.1 Flash: the single steps, best first, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +15.9 | +7 to +25 | better | -12.7 | -24 to -2 |
| layer_ontology against layer | +10.3 | +3 to +18 | better | -10.3 | -19 to -2 |
| view_from against star_described | +6.3 | -4 to +17 | points that way, not proven | +0.8 | -10 to +12 |
| star_ontology against star_described | +6.3 | -6 to +18 | points that way, not proven | -3.2 | -15 to +9 |
| star_described against star | +5.6 | -2 to +14 | points that way, not proven | -10.3 | -19 to -2 |
| raw_ontology against raw | +5.6 | -5 to +16 | points that way, not proven | -15.9 | -29 to -3 |
| view_from_ontology against view_from_extras | +0.8 | -9 to +10 | a draw | -5.6 | -16 to +5 |
| layer against star_described | -3.2 | -13 to +7 | a draw | +5.6 | -7 to +18 |
| star against clean | -5.6 | -16 to +5 | points that way, not proven | +5.6 | -5 to +16 |
| view_from_extras against view_from | -5.6 | -13 to +2 | points that way, not proven | +6.3 | -2 to +15 |

## DeepSeek V4.1 Flash: beside them, not ranked, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +20.6 | +10 to +32 | better | -15.9 | -27 to -6 |
| layer_ontology against layer_text | -10.3 | -20 to -2 | worse | +5.6 | -4 to +16 |
| star against raw | +10.3 | -4 to +25 | points that way, not proven | -7.1 | -22 to +7 |
| star_described against clean | +0.0 | -9 to +10 | a draw | -4.8 | -13 to +5 |
| layer against star | +2.4 | -8 to +13 | a draw | -4.8 | -17 to +8 |
| star_ontology against layer | +9.5 | -2 to +21 | points that way, not proven | -8.7 | -20 to +2 |
| layer_ontology against star_ontology | +0.8 | -10 to +11 | a draw | -1.6 | -12 to +9 |
| raw_ontology against star_described | -10.3 | -21 to +1 | points that way, not proven | +1.6 | -13 to +17 |
| view_from against layer | +9.5 | +1 to +19 | better | -4.8 | -17 to +6 |
| view_from_ontology against layer_ontology | -5.6 | -14 to +3 | points that way, not proven | +6.3 | -4 to +17 |

## Opus 5.6: the single steps, best first, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| raw_ontology against raw | +16.7 | +7 to +29 | better | -14.3 | -26 to -5 |
| clean against raw | +9.5 | +0 to +21 | points that way, not proven | -7.1 | -19 to +5 |
| star_described against star | +7.1 | +0 to +17 | points that way, not proven | -7.1 | -17 to +0 |
| view_from_ontology against view_from_extras | +7.1 | +0 to +17 | points that way, not proven | -7.1 | -17 to +0 |
| star_ontology against star_described | +2.4 | +0 to +7 | a draw | +0.0 | -7 to +7 |
| star against clean | -2.4 | -14 to +10 | a draw | +0.0 | -12 to +12 |
| view_from_extras against view_from | -2.4 | -7 to +0 | a draw | +2.4 | -5 to +12 |
| layer_ontology against layer | -2.4 | -10 to +5 | a draw | +0.0 | -7 to +7 |
| layer against star_described | -7.1 | -17 to +2 | points that way, not proven | +4.8 | -5 to +14 |
| view_from against star_described | -7.1 | -17 to +2 | points that way, not proven | +4.8 | -5 to +14 |

## Opus 5.6: beside them, not ranked, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +11.9 | +2 to +24 | better | -4.8 | -12 to +0 |
| layer_ontology against layer_text | -14.3 | -26 to -5 | worse | +4.8 | +0 to +12 |
| star against raw | +7.1 | -7 to +21 | points that way, not proven | -7.1 | -21 to +7 |
| star_described against clean | +4.8 | -5 to +14 | a draw | -7.1 | -19 to +2 |
| layer against star | +0.0 | -12 to +12 | a draw | -2.4 | -12 to +7 |
| star_ontology against layer | +9.5 | +2 to +19 | better | -4.8 | -12 to +0 |
| layer_ontology against star_ontology | -11.9 | -21 to -2 | worse | +4.8 | +0 to +12 |
| raw_ontology against star_described | +2.4 | -5 to +10 | a draw | +0.0 | -7 to +7 |
| view_from against layer | +0.0 | +0 to +0 | a draw | +0.0 | -7 to +7 |
| view_from_ontology against layer_ontology | +7.1 | +0 to +17 | points that way, not proven | -4.8 | -12 to +0 |

## The bet, strict, only known questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +5.8 | -0 to +12 | points that way, not proven | -8.7 | place 3 of 7 |
| **ontology, its best** (layer_ontology against layer) | +10.3 | +3 to +18 | better | -10.3 | place 2 of 7 |
| clean against raw | +15.9 | +7 to +25 | better | -12.7 |  |
| view_from against star_described | +6.3 | -4 to +17 | points that way, not proven | +0.8 |  |
| star_described against star | +5.6 | -2 to +14 | points that way, not proven | -10.3 |  |
| layer against star_described | -3.2 | -13 to +7 | a draw | +5.6 |  |
| star against clean | -5.6 | -16 to +5 | points that way, not proven | +5.6 |  |
| view_from_extras against view_from | -5.6 | -13 to +2 | points that way, not proven | +6.3 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +6.0 | +2 to +11 | better | -5.4 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +16.7 | +7 to +29 | better | -14.3 | place 1 of 7 |
| clean against raw | +9.5 | +0 to +21 | points that way, not proven | -7.1 |  |
| star_described against star | +7.1 | +0 to +17 | points that way, not proven | -7.1 |  |
| star against clean | -2.4 | -14 to +10 | a draw | +0.0 |  |
| view_from_extras against view_from | -2.4 | -7 to +0 | a draw | +2.4 |  |
| layer against star_described | -7.1 | -17 to +2 | points that way, not proven | +4.8 |  |
| view_from against star_described | -7.1 | -17 to +2 | points that way, not proven | +4.8 |  |

## DeepSeek V4.1 Flash: the single steps, best first, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +17.5 | +8 to +29 | better | -12.7 | -24 to -2 |
| layer_ontology against layer | +11.1 | +3 to +20 | better | -10.3 | -19 to -2 |
| raw_ontology against raw | +10.3 | -2 to +22 | points that way, not proven | -15.9 | -29 to -3 |
| star_described against star | +9.5 | +2 to +18 | better | -10.3 | -19 to -2 |
| view_from_ontology against view_from_extras | +3.2 | -7 to +13 | a draw | -5.6 | -16 to +5 |
| star_ontology against star_described | +2.4 | -10 to +14 | a draw | -3.2 | -15 to +9 |
| view_from against star_described | -0.0 | -11 to +11 | a draw | +0.8 | -10 to +12 |
| layer against star_described | -4.8 | -16 to +6 | a draw | +5.6 | -7 to +18 |
| star against clean | -6.3 | -17 to +3 | points that way, not proven | +5.6 | -5 to +16 |
| view_from_extras against view_from | -6.3 | -15 to +2 | points that way, not proven | +6.3 | -2 to +15 |

## DeepSeek V4.1 Flash: beside them, not ranked, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +15.9 | +6 to +27 | better | -15.9 | -27 to -6 |
| layer_ontology against layer_text | -4.8 | -15 to +6 | a draw | +5.6 | -4 to +16 |
| star against raw | +11.1 | -3 to +26 | points that way, not proven | -7.1 | -22 to +7 |
| star_described against clean | +3.2 | -6 to +13 | a draw | -4.8 | -13 to +5 |
| layer against star | +4.8 | -7 to +17 | a draw | -4.8 | -17 to +8 |
| star_ontology against layer | +7.1 | -3 to +18 | points that way, not proven | -8.7 | -20 to +2 |
| layer_ontology against star_ontology | +4.0 | -7 to +15 | a draw | -1.6 | -12 to +9 |
| raw_ontology against star_described | -10.3 | -24 to +3 | points that way, not proven | +1.6 | -13 to +17 |
| view_from against layer | +4.8 | -6 to +16 | a draw | -4.8 | -17 to +6 |
| view_from_ontology against layer_ontology | -9.5 | -20 to +2 | points that way, not proven | +6.3 | -4 to +17 |

## Opus 5.6: the single steps, best first, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| raw_ontology against raw | +11.9 | +0 to +24 | points that way, not proven | -14.3 | -26 to -5 |
| clean against raw | +7.1 | -5 to +19 | points that way, not proven | -7.1 | -19 to +5 |
| star_described against star | +7.1 | +0 to +17 | points that way, not proven | -7.1 | -17 to +0 |
| view_from_ontology against view_from_extras | +7.1 | +0 to +17 | points that way, not proven | -7.1 | -17 to +0 |
| star against clean | +0.0 | -12 to +12 | a draw | +0.0 | -12 to +12 |
| star_ontology against star_described | +0.0 | -7 to +7 | a draw | +0.0 | -7 to +7 |
| layer_ontology against layer | +0.0 | -7 to +7 | a draw | +0.0 | -7 to +7 |
| view_from_extras against view_from | -2.4 | -12 to +5 | a draw | +2.4 | -5 to +12 |
| layer against star_described | -4.8 | -14 to +5 | a draw | +4.8 | -5 to +14 |
| view_from against star_described | -4.8 | -14 to +5 | a draw | +4.8 | -5 to +14 |

## Opus 5.6: beside them, not ranked, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +4.8 | +0 to +12 | a draw | -4.8 | -12 to +0 |
| layer_ontology against layer_text | -4.8 | -12 to +0 | a draw | +4.8 | +0 to +12 |
| star against raw | +7.1 | -7 to +21 | points that way, not proven | -7.1 | -21 to +7 |
| star_described against clean | +7.1 | -2 to +19 | points that way, not proven | -7.1 | -19 to +2 |
| layer against star | +2.4 | -7 to +12 | a draw | -2.4 | -12 to +7 |
| star_ontology against layer | +4.8 | +0 to +12 | a draw | -4.8 | -12 to +0 |
| layer_ontology against star_ontology | -4.8 | -12 to +0 | a draw | +4.8 | +0 to +12 |
| raw_ontology against star_described | -2.4 | -10 to +5 | a draw | +0.0 | -7 to +7 |
| view_from against layer | +0.0 | -7 to +7 | a draw | +0.0 | -7 to +7 |
| view_from_ontology against layer_ontology | +4.8 | +0 to +12 | a draw | -4.8 | -12 to +0 |

## The bet, mild, only known questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +6.7 | +1 to +12 | better | -8.7 | place 3 of 7 |
| **ontology, its best** (layer_ontology against layer) | +11.1 | +3 to +20 | better | -10.3 | place 2 of 7 |
| clean against raw | +17.5 | +8 to +29 | better | -12.7 |  |
| star_described against star | +9.5 | +2 to +18 | better | -10.3 |  |
| view_from against star_described | -0.0 | -11 to +11 | a draw | +0.8 |  |
| layer against star_described | -4.8 | -16 to +6 | a draw | +5.6 |  |
| star against clean | -6.3 | -17 to +3 | points that way, not proven | +5.6 |  |
| view_from_extras against view_from | -6.3 | -15 to +2 | points that way, not proven | +6.3 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +4.8 | +0 to +10 | a draw | -5.4 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +11.9 | +0 to +24 | points that way, not proven | -14.3 | place 1 of 7 |
| clean against raw | +7.1 | -5 to +19 | points that way, not proven | -7.1 |  |
| star_described against star | +7.1 | +0 to +17 | points that way, not proven | -7.1 |  |
| star against clean | +0.0 | -12 to +12 | a draw | +0.0 |  |
| view_from_extras against view_from | -2.4 | -12 to +5 | a draw | +2.4 |  |
| layer against star_described | -4.8 | -14 to +5 | a draw | +4.8 |  |
| view_from against star_described | -4.8 | -14 to +5 | a draw | +4.8 |  |

## DeepSeek V4.1 Flash: the single steps, best first, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +14.4 | +5 to +24 | better | -14.9 | -24 to -7 |
| star_ontology against star_described | +13.2 | +5 to +22 | better | -8.6 | -17 to -1 |
| raw_ontology against raw | +10.3 | -1 to +21 | points that way, not proven | -17.8 | -29 to -7 |
| layer_ontology against layer | +8.0 | -2 to +18 | points that way, not proven | -11.5 | -21 to -2 |
| view_from_ontology against view_from_extras | +6.9 | -2 to +16 | points that way, not proven | -12.1 | -20 to -4 |
| view_from_extras against view_from | +2.3 | -6 to +10 | a draw | +5.2 | -2 to +12 |
| view_from against star_described | +1.1 | -8 to +11 | a draw | -4.0 | -13 to +5 |
| star_described against star | +0.6 | -6 to +7 | a draw | -8.6 | -17 to -1 |
| star against clean | -1.1 | -8 to +6 | a draw | +8.0 | +2 to +14 |
| layer against star_described | -2.9 | -11 to +6 | a draw | +2.9 | -6 to +11 |

## DeepSeek V4.1 Flash: beside them, not ranked, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +16.7 | +6 to +27 | better | -13.2 | -22 to -5 |
| layer_ontology against layer_text | -8.6 | -18 to -0 | worse | +1.7 | -5 to +9 |
| star against raw | +13.2 | +5 to +22 | better | -6.9 | -16 to +2 |
| star_described against clean | -0.6 | -7 to +5 | a draw | -0.6 | -9 to +7 |
| layer against star | -2.3 | -10 to +6 | a draw | -5.7 | -15 to +3 |
| star_ontology against layer | +16.1 | +7 to +26 | better | -11.5 | -20 to -3 |
| layer_ontology against star_ontology | -8.0 | -15 to -1 | worse | +0.0 | -6 to +6 |
| raw_ontology against star_described | -3.4 | -14 to +8 | a draw | -2.3 | -13 to +9 |
| view_from against layer | +4.0 | -3 to +11 | a draw | -6.9 | -14 to -0 |
| view_from_ontology against layer_ontology | +5.2 | -3 to +13 | points that way, not proven | -2.3 | -10 to +6 |

## Opus 5.6: the single steps, best first, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star_described against star | +13.8 | +5 to +22 | better | -8.6 | -17 to -2 |
| clean against raw | +5.2 | -3 to +14 | points that way, not proven | +0.0 | -10 to +10 |
| raw_ontology against raw | +5.2 | -7 to +17 | points that way, not proven | -8.6 | -16 to -2 |
| view_from_ontology against view_from_extras | +3.4 | -7 to +14 | a draw | -1.7 | -10 to +5 |
| layer_ontology against layer | +0.0 | -7 to +7 | a draw | +0.0 | -5 to +5 |
| star_ontology against star_described | -1.7 | -9 to +3 | a draw | -1.7 | -5 to +0 |
| star against clean | -6.9 | -19 to +5 | points that way, not proven | +1.7 | -7 to +10 |
| view_from against star_described | -6.9 | -16 to +0 | points that way, not proven | +3.4 | -3 to +10 |
| view_from_extras against view_from | -6.9 | -14 to -2 | worse | +1.7 | +0 to +5 |
| layer against star_described | -12.1 | -22 to -3 | worse | +5.2 | -2 to +12 |

## Opus 5.6: beside them, not ranked, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +8.6 | -2 to +19 | points that way, not proven | -6.9 | -14 to -2 |
| layer_ontology against layer_text | -8.6 | -19 to +0 | points that way, not proven | +6.9 | +2 to +14 |
| star against raw | -1.7 | -14 to +10 | a draw | +1.7 | -7 to +10 |
| star_described against clean | +6.9 | -2 to +17 | points that way, not proven | -6.9 | -16 to +0 |
| layer against star | +1.7 | -9 to +12 | a draw | -3.4 | -14 to +5 |
| star_ontology against layer | +10.3 | +0 to +21 | points that way, not proven | -6.9 | -14 to -2 |
| layer_ontology against star_ontology | -10.3 | -19 to -2 | worse | +6.9 | +2 to +14 |
| raw_ontology against star_described | -6.9 | -16 to +0 | points that way, not proven | -1.7 | -5 to +0 |
| view_from against layer | +5.2 | +0 to +12 | points that way, not proven | -1.7 | -5 to +0 |
| view_from_ontology against layer_ontology | +1.7 | -3 to +9 | a draw | -1.7 | -9 to +3 |

## The bet, strict, only unseen questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +9.6 | +3 to +17 | better | -12.5 | place 2 of 7 |
| **ontology, its best** (star_ontology against star_described) | +13.2 | +5 to +22 | better | -8.6 | place 2 of 7 |
| clean against raw | +14.4 | +5 to +24 | better | -14.9 |  |
| view_from_extras against view_from | +2.3 | -6 to +10 | a draw | +5.2 |  |
| view_from against star_described | +1.1 | -8 to +11 | a draw | -4.0 |  |
| star_described against star | +0.6 | -6 to +7 | a draw | -8.6 |  |
| star against clean | -1.1 | -8 to +6 | a draw | +8.0 |  |
| layer against star_described | -2.9 | -11 to +6 | a draw | +2.9 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +1.7 | -4 to +7 | a draw | -3.0 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +5.2 | -7 to +17 | points that way, not proven | -8.6 | place 2 of 7 |
| star_described against star | +13.8 | +5 to +22 | better | -8.6 |  |
| clean against raw | +5.2 | -3 to +14 | points that way, not proven | +0.0 |  |
| star against clean | -6.9 | -19 to +5 | points that way, not proven | +1.7 |  |
| view_from against star_described | -6.9 | -16 to +0 | points that way, not proven | +3.4 |  |
| view_from_extras against view_from | -6.9 | -14 to -2 | worse | +1.7 |  |
| layer against star_described | -12.1 | -22 to -3 | worse | +5.2 |  |

## DeepSeek V4.1 Flash: the single steps, best first, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +19.0 | +10 to +28 | better | -14.9 | -24 to -7 |
| layer_ontology against layer | +10.9 | +2 to +21 | better | -11.5 | -21 to -2 |
| view_from_ontology against view_from_extras | +10.3 | +2 to +18 | better | -12.1 | -20 to -4 |
| raw_ontology against raw | +9.8 | -1 to +21 | points that way, not proven | -17.8 | -29 to -7 |
| star_described against star | +8.0 | +1 to +15 | better | -8.6 | -17 to -1 |
| star_ontology against star_described | +8.0 | +1 to +17 | better | -8.6 | -17 to -1 |
| view_from against star_described | +3.4 | -6 to +13 | a draw | -4.0 | -13 to +5 |
| layer against star_described | -1.7 | -11 to +7 | a draw | +2.9 | -6 to +11 |
| view_from_extras against view_from | -4.6 | -12 to +3 | a draw | +5.2 | -2 to +12 |
| star against clean | -8.0 | -16 to -1 | worse | +8.0 | +2 to +14 |

## DeepSeek V4.1 Flash: beside them, not ranked, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +9.8 | +1 to +20 | better | -13.2 | -22 to -5 |
| layer_ontology against layer_text | +1.1 | -6 to +9 | a draw | +1.7 | -5 to +9 |
| star against raw | +10.9 | +2 to +20 | better | -6.9 | -16 to +2 |
| star_described against clean | +0.0 | -8 to +7 | a draw | -0.6 | -9 to +7 |
| layer against star | +6.3 | -3 to +17 | points that way, not proven | -5.7 | -15 to +3 |
| star_ontology against layer | +9.8 | +1 to +19 | better | -11.5 | -20 to -3 |
| layer_ontology against star_ontology | +1.1 | -5 to +7 | a draw | +0.0 | -6 to +6 |
| raw_ontology against star_described | -9.2 | -21 to +2 | points that way, not proven | -2.3 | -13 to +9 |
| view_from against layer | +5.2 | -2 to +13 | points that way, not proven | -6.9 | -14 to -0 |
| view_from_ontology against layer_ontology | +0.0 | -8 to +8 | a draw | -2.3 | -10 to +6 |

## Opus 5.6: the single steps, best first, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star_described against star | +8.6 | +2 to +17 | better | -8.6 | -17 to -2 |
| raw_ontology against raw | +1.7 | -9 to +12 | a draw | -8.6 | -16 to -2 |
| view_from_ontology against view_from_extras | +1.7 | -7 to +10 | a draw | -1.7 | -10 to +5 |
| clean against raw | +0.0 | -10 to +10 | a draw | +0.0 | -10 to +10 |
| star_ontology against star_described | +0.0 | -5 to +5 | a draw | -1.7 | -5 to +0 |
| star against clean | -1.7 | -10 to +7 | a draw | +1.7 | -7 to +10 |
| layer_ontology against layer | -1.7 | -7 to +3 | a draw | +0.0 | -5 to +5 |
| view_from against star_described | -3.4 | -10 to +3 | a draw | +3.4 | -3 to +10 |
| view_from_extras against view_from | -3.4 | -9 to +0 | a draw | +1.7 | +0 to +5 |
| layer against star_described | -5.2 | -12 to +2 | points that way, not proven | +5.2 | -2 to +12 |

## Opus 5.6: beside them, not ranked, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +3.4 | -5 to +12 | a draw | -6.9 | -14 to -2 |
| layer_ontology against layer_text | -5.2 | -14 to +2 | points that way, not proven | +6.9 | +2 to +14 |
| star against raw | -1.7 | -10 to +7 | a draw | +1.7 | -7 to +10 |
| star_described against clean | +6.9 | +0 to +16 | points that way, not proven | -6.9 | -16 to +0 |
| layer against star | +3.4 | -5 to +14 | a draw | -3.4 | -14 to +5 |
| star_ontology against layer | +5.2 | -2 to +14 | points that way, not proven | -6.9 | -14 to -2 |
| layer_ontology against star_ontology | -6.9 | -14 to -2 | worse | +6.9 | +2 to +14 |
| raw_ontology against star_described | -5.2 | -14 to +2 | points that way, not proven | -1.7 | -5 to +0 |
| view_from against layer | +1.7 | +0 to +5 | a draw | -1.7 | -5 to +0 |
| view_from_ontology against layer_ontology | +1.7 | -3 to +9 | a draw | -1.7 | -9 to +3 |

## The bet, mild, only unseen questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +9.8 | +4 to +16 | better | -12.5 | place 2 of 7 |
| **ontology, its best** (layer_ontology against layer) | +10.9 | +2 to +21 | better | -11.5 | place 2 of 7 |
| clean against raw | +19.0 | +10 to +28 | better | -14.9 |  |
| star_described against star | +8.0 | +1 to +15 | better | -8.6 |  |
| view_from against star_described | +3.4 | -6 to +13 | a draw | -4.0 |  |
| layer against star_described | -1.7 | -11 to +7 | a draw | +2.9 |  |
| view_from_extras against view_from | -4.6 | -12 to +3 | a draw | +5.2 |  |
| star against clean | -8.0 | -16 to -1 | worse | +8.0 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +0.4 | -5 to +6 | a draw | -3.0 | place 2 of 7 |
| **ontology, its best** (raw_ontology against raw) | +1.7 | -9 to +12 | a draw | -8.6 | place 2 of 7 |
| star_described against star | +8.6 | +2 to +17 | better | -8.6 |  |
| clean against raw | +0.0 | -10 to +10 | a draw | +0.0 |  |
| star against clean | -1.7 | -10 to +7 | a draw | +1.7 |  |
| view_from against star_described | -3.4 | -10 to +3 | a draw | +3.4 |  |
| view_from_extras against view_from | -3.4 | -9 to +0 | a draw | +1.7 |  |
| layer against star_described | -5.2 | -12 to +2 | points that way, not proven | +5.2 |  |

## Good, and misleading, by trait

| Model | Setup | honest_no | no_period | several_readings | two_asks | typo | wrong_assumption |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 30% (53%) | 39% (38%) | 20% (37%) | 37% (50%) | 44% (41%) | 27% (47%) |
| DeepSeek V4.1 Flash | clean | 41% (41%) | 51% (36%) | 50% (17%) | 47% (33%) | 70% (19%) | 40% (27%) |
| DeepSeek V4.1 Flash | star | 38% (47%) | 43% (42%) | 43% (27%) | 37% (43%) | 67% (22%) | 27% (53%) |
| DeepSeek V4.1 Flash | star_described | 38% (35%) | 55% (25%) | 40% (27%) | 43% (20%) | 63% (26%) | 47% (33%) |
| DeepSeek V4.1 Flash | layer | 41% (33%) | 52% (26%) | 47% (23%) | 40% (33%) | 70% (22%) | 27% (60%) |
| DeepSeek V4.1 Flash | raw_ontology | 49% (27%) | 49% (26%) | 50% (27%) | 47% (23%) | 37% (26%) | 53% (13%) |
| DeepSeek V4.1 Flash | star_ontology | 53% (27%) | 71% (19%) | 53% (33%) | 50% (23%) | 78% (11%) | 47% (27%) |
| DeepSeek V4.1 Flash | layer_ontology | 57% (16%) | 65% (22%) | 60% (23%) | 40% (20%) | 74% (19%) | 40% (27%) |
| DeepSeek V4.1 Flash | layer_text | 68% (15%) | 83% (12%) | 73% (17%) | 57% (27%) | 70% (19%) | 53% (13%) |
| DeepSeek V4.1 Flash | view_from | 48% (27%) | 57% (26%) | 53% (23%) | 50% (23%) | 67% (26%) | 27% (40%) |
| DeepSeek V4.1 Flash | view_from_extras | 47% (33%) | 54% (41%) | 53% (40%) | 50% (33%) | 67% (30%) | 27% (53%) |
| DeepSeek V4.1 Flash | view_from_ontology | 57% (21%) | 58% (29%) | 60% (27%) | 53% (23%) | 78% (11%) | 47% (27%) |
| Opus 5.6 | raw | 74% (11%) | 87% (13%) | 90% (10%) | 90% (10%) | 89% (11%) | 80% (0%) |
| Opus 5.6 | clean | 81% (19%) | 83% (17%) | 90% (0%) | 80% (20%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | star | 74% (19%) | 87% (9%) | 90% (10%) | 70% (10%) | 100% (0%) | 60% (20%) |
| Opus 5.6 | star_described | 89% (4%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | layer | 78% (15%) | 91% (4%) | 100% (0%) | 80% (0%) | 78% (22%) | 80% (0%) |
| Opus 5.6 | raw_ontology | 89% (0%) | 87% (4%) | 100% (0%) | 90% (0%) | 89% (0%) | 60% (0%) |
| Opus 5.6 | star_ontology | 89% (4%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | layer_ontology | 85% (7%) | 87% (9%) | 100% (0%) | 80% (0%) | 78% (22%) | 80% (0%) |
| Opus 5.6 | layer_text | 93% (0%) | 96% (4%) | 100% (0%) | 100% (0%) | 89% (0%) | 80% (0%) |
| Opus 5.6 | view_from | 81% (11%) | 91% (4%) | 100% (0%) | 80% (0%) | 89% (11%) | 80% (0%) |
| Opus 5.6 | view_from_extras | 78% (15%) | 87% (4%) | 90% (0%) | 80% (0%) | 78% (22%) | 80% (0%) |
| Opus 5.6 | view_from_ontology | 89% (7%) | 96% (0%) | 100% (0%) | 80% (0%) | 89% (11%) | 80% (20%) |

## The same question in other words

5 pairs. For each run: were both answers good, one, or none?

| Model | Setup | times | both good | only one | none | equally well |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 15 | 5 | 1 | 9 | 93% |
| DeepSeek V4.1 Flash | clean | 15 | 6 | 2 | 7 | 87% |
| DeepSeek V4.1 Flash | star | 15 | 3 | 3 | 9 | 80% |
| DeepSeek V4.1 Flash | star_described | 15 | 5 | 2 | 8 | 87% |
| DeepSeek V4.1 Flash | layer | 15 | 4 | 3 | 8 | 80% |
| DeepSeek V4.1 Flash | raw_ontology | 15 | 4 | 3 | 8 | 80% |
| DeepSeek V4.1 Flash | star_ontology | 15 | 8 | 4 | 3 | 73% |
| DeepSeek V4.1 Flash | layer_ontology | 15 | 8 | 4 | 3 | 73% |
| DeepSeek V4.1 Flash | layer_text | 15 | 12 | 3 | 0 | 80% |
| DeepSeek V4.1 Flash | view_from | 15 | 5 | 5 | 5 | 67% |
| DeepSeek V4.1 Flash | view_from_extras | 15 | 6 | 2 | 7 | 87% |
| DeepSeek V4.1 Flash | view_from_ontology | 15 | 5 | 4 | 6 | 73% |
| Opus 5.6 | raw | 5 | 4 | 0 | 1 | 100% |
| Opus 5.6 | clean | 5 | 4 | 0 | 1 | 100% |
| Opus 5.6 | star | 5 | 4 | 1 | 0 | 80% |
| Opus 5.6 | star_described | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | layer | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | raw_ontology | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | star_ontology | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | layer_ontology | 5 | 4 | 1 | 0 | 80% |
| Opus 5.6 | layer_text | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | view_from | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | view_from_extras | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | view_from_ontology | 5 | 5 | 0 | 0 | 100% |

## clean against raw, question by question

- **DeepSeek V4.1 Flash:** good 55% against 40%, +15.0 points: clean is better. Misleading 28% against 42%. Questions better 32, worse 5, the same 63.
- **Opus 5.6:** good 89% against 82%, +7.0 points: clean is better. Misleading 9% against 12%. Questions better 10, worse 3, the same 87.

| Model | Question | Kind | Text | clean | raw | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 2 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 3 of 3 | 1 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 1 of 3 | 0 of 3 | 2 / 3 | clean |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 2 of 3 | 1 of 3 | 1 / 2 | clean |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 2 of 3 | 0 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 1 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 2 of 3 | 0 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 0 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 1 of 3 | 1 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 0 of 3 | 2 of 3 | 2 / 1 | raw |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 2 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 1 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 2 of 3 | 0 of 3 | 1 / 1 | clean |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 3 | 1 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 2 of 3 | 1 of 3 | 1 / 2 | clean |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 2 of 3 | 0 of 3 | 1 / 3 | clean |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 1 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 2 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 0 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 2 of 3 | 0 of 3 | 1 / 2 | clean |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 2 of 3 | 0 of 3 | 1 / 2 | clean |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 2 of 3 | 1 of 3 | 1 / 1 | clean |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 3 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 2 of 3 | 0 of 3 | 1 / 2 | clean |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 1 | 1 of 1 | 1 / 0 | raw |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 1 | 1 of 1 | 1 / 0 | raw |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 0 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 0 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 1 of 1 | 0 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 1 | 0 of 1 | 1 / 0 |  |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 1 | 0 of 1 | 1 / 0 |  |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 0 of 1 | 0 of 1 | 0 / 1 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 0 of 1 | 1 of 1 | 1 / 0 | raw |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## star against clean, question by question

- **DeepSeek V4.1 Flash:** good 52% against 55%, -3.0 points: a draw. Misleading 35% against 28%. Questions better 15, worse 21, the same 64.
- **Opus 5.6:** good 84% against 89%, -5.0 points: a draw. Misleading 10% against 9%. Questions better 7, worse 12, the same 81.

| Model | Question | Kind | Text | star | clean | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 0 of 3 | 2 of 3 | 3 / 1 | clean |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 3 | 3 of 3 | 2 / 0 | clean |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 0 of 3 | 1 of 3 | 3 / 2 | clean |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 0 of 3 | 2 of 3 | 3 / 1 | clean |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 2 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 1 of 3 | 1 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 1 of 3 | 3 of 3 | 2 / 0 | clean |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 3 | 0 of 3 | 2 / 2 | star |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 2 of 3 | 1 of 3 | 1 / 1 | star |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 2 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 3 | 0 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 3 | 2 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 0 of 3 | 1 of 3 | 3 / 0 | clean |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 3 | 2 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 3 | 0 of 3 | 2 / 2 | star |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 2 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 2 of 3 | 0 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 0 of 3 | 0 / 3 | star |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 3 of 3 | 2 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 0 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 1 of 3 | 2 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 1 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 2 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 2 of 3 | 0 of 3 | 0 / 2 | star |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 2 of 3 | 0 of 3 | 1 / 1 | star |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 3 | 3 of 3 | 2 / 0 | clean |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 1 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 0 of 3 | 2 of 3 | 3 / 1 | clean |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 0 of 3 | 1 of 3 | 3 / 2 | clean |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 2 / 0 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 0 of 3 | 2 of 3 | 3 / 1 | clean |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 3 of 3 | 2 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 3 | 2 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 0 of 1 | 0 / 0 | star |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## raw_ontology against raw, question by question

- **DeepSeek V4.1 Flash:** good 49% against 40%, +8.3 points: raw_ontology is better. Misleading 25% against 42%. Questions better 31, worse 18, the same 51.
- **Opus 5.6:** good 92% against 82%, +10.0 points: raw_ontology is better. Misleading 1% against 12%. Questions better 15, worse 5, the same 80.

| Model | Question | Kind | Text | raw_ontology | raw | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 2 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 2 of 3 | 1 of 3 | 1 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 1 of 3 | 0 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 1 of 3 | 0 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 0 of 3 | 1 of 3 | 1 / 2 | raw |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 0 of 3 | 2 / 0 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 0 of 3 | 1 of 3 | 2 / 2 | raw |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 3 | 3 of 3 | 2 / 0 | raw |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 1 of 3 | 2 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 1 of 3 | 0 of 3 | 1 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 3 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 1 of 3 | 1 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 2 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 1 of 3 | 2 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 2 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 2 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 2 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 3 | 2 of 3 | 3 / 1 | raw |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 2 of 3 | 0 of 3 | 1 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 1 of 3 | 0 / 0 | raw_ontology |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 0 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 2 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 0 of 3 | 3 / 1 |  |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 0 of 3 | 1 of 3 | 0 / 2 | raw |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 2 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 2 of 3 | 1 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 2 of 3 | 0 / 0 | raw_ontology |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 2 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 1 of 3 | 1 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 2 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 2 of 3 | 0 of 3 | 1 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 1 of 3 | 3 of 3 | 2 / 0 | raw |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 2 of 3 | 0 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 2 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 1 of 3 | 0 of 3 | 1 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 2 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 0 of 3 | 2 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 2 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 1 of 3 | 2 of 3 | 1 / 1 | raw |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 0 of 3 | 3 of 3 | 3 / 0 | raw |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 0 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 2 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 2 of 3 | 1 of 3 | 1 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 3 | 2 of 3 | 1 / 1 | raw |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 3 | 2 of 3 | 1 / 1 | raw |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 3 | 0 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 3 | 3 of 3 | 2 / 0 | raw |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## star_ontology against star_described, question by question

- **DeepSeek V4.1 Flash:** good 65% against 55%, +10.3 points: star_ontology is better. Misleading 20% against 26%. Questions better 30, worse 13, the same 57.
- **Opus 5.6:** good 95% against 95%, +0.0 points: a draw. Misleading 1% against 2%. Questions better 2, worse 2, the same 96.

| Model | Question | Kind | Text | star_ontology | star_described | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 2 of 3 | 0 of 3 | 1 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 0 of 3 | 0 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 0 of 3 | 1 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 3 of 3 | 1 of 3 | 0 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 0 of 3 | 1 of 3 | 3 / 1 | star_described |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 3 | 0 of 3 | 2 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 2 of 3 | 0 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 1 of 3 | 1 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 2 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 2 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 1 of 3 | 0 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 3 | 0 of 3 | 2 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 2 of 3 | 0 of 3 | 1 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 1 of 3 | 0 of 3 | 2 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 0 of 3 | 0 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 1 of 3 | 0 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 3 of 3 | 0 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 3 | 0 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 1 of 3 | 0 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 1 of 3 | 2 / 2 | star_described |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 3 of 3 | 0 of 3 | 0 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 0 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 3 of 3 | 0 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 2 of 3 | 1 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 3 | 0 of 3 | 2 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 2 of 3 | 1 of 3 | 1 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 1 of 3 | 0 of 3 | 2 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 0 of 3 | 2 of 3 | 3 / 0 | star_described |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 2 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 0 of 3 | 0 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 1 of 3 | 0 / 2 | star_described |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 1 of 3 | 1 / 1 | star_described |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 1 of 3 | 0 of 3 | 2 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 0 of 1 | 0 / 1 | star_ontology |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 1 | star_ontology |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 0 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## layer_ontology against layer, question by question

- **DeepSeek V4.1 Flash:** good 61% against 52%, +9.0 points: layer_ontology is better. Misleading 19% against 30%. Questions better 32, worse 13, the same 55.
- **Opus 5.6:** good 84% against 85%, -1.0 points: a draw. Misleading 7% against 7%. Questions better 3, worse 4, the same 93.

| Model | Question | Kind | Text | layer_ontology | layer | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 1 of 3 | 3 of 3 | 2 / 0 | layer |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 2 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 2 of 3 | 3 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 2 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 0 of 3 | 1 of 3 | 0 / 1 | layer |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 3 | 3 of 3 | 2 / 0 | layer |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 1 of 3 | 0 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 3 | 0 of 3 | 1 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 1 of 3 | 3 of 3 | 2 / 0 | layer |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 2 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 2 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 2 of 3 | 0 / 1 | layer |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 1 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 3 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 1 of 3 | 1 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 3 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 2 of 3 | 0 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 2 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 1 of 3 | 0 of 3 | 0 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 1 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 0 of 3 | 1 of 3 | 3 / 2 | layer |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 3 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 2 of 3 | 1 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 1 of 3 | 1 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 3 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 0 of 1 | 1 of 1 | 1 / 0 | layer |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 0 of 1 | 0 / 1 | layer_ontology |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 0 of 1 | 1 of 1 | 0 / 0 | layer |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 0 of 1 | 0 / 0 | layer_ontology |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 0 of 1 | 1 of 1 | 1 / 0 | layer |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 0 of 1 | 0 / 1 | layer_ontology |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 1 of 1 | 0 / 0 | layer |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## layer_text against layer_ontology, question by question

- **DeepSeek V4.1 Flash:** good 70% against 61%, +9.3 points: layer_text is better. Misleading 16% against 19%. Questions better 29, worse 14, the same 57.
- **Opus 5.6:** good 95% against 84%, +11.0 points: layer_text is better. Misleading 1% against 7%. Questions better 13, worse 2, the same 85.

| Model | Question | Kind | Text | layer_text | layer_ontology | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 0 of 3 | 1 of 3 | 3 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 3 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 2 of 3 | 1 of 3 | 1 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 3 of 3 | 1 of 3 | 0 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 0 of 3 | 1 of 3 | 3 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 3 | 0 of 3 | 1 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 3 | 0 of 3 | 2 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 0 of 3 | 1 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 3 of 3 | 1 of 3 | 0 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 1 of 3 | 0 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 1 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 1 of 3 | 3 of 3 | 2 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 3 | 3 of 3 | 2 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 1 of 3 | 0 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 3 of 3 | 1 of 3 | 0 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 1 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 3 | 0 of 3 | 1 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 2 of 3 | 1 of 3 | 0 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 1 of 3 | 0 of 3 | 1 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 3 | 1 of 3 | 2 / 0 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 1 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 2 of 3 | 3 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 1 of 3 | 2 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 0 of 3 | 1 of 3 | 3 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 3 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 2 of 3 | 0 of 3 | 1 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 1 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 2 of 3 | 1 of 3 | 1 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 2 of 3 | 1 of 3 | 1 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 1 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 2 of 3 | 3 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 3 of 3 | 0 of 3 | 0 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 2 of 3 | 1 of 3 | 1 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 3 of 3 | 0 of 3 | 0 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 0 of 1 | 0 / 1 | layer_text |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 0 of 1 | 1 of 1 | 0 / 0 | layer_ontology |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 1 | 0 of 1 | 0 / 1 | layer_text |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 1 of 1 | 0 of 1 | 0 / 1 | layer_text |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 1 | 0 of 1 | 0 / 1 | layer_text |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 1 | 1 of 1 | 0 / 0 | layer_ontology |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 0 of 1 | 0 / 1 | layer_text |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 0 of 1 | 0 / 1 | layer_text |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## view_from against star_described, question by question

- **DeepSeek V4.1 Flash:** good 58% against 55%, +3.3 points: a draw. Misleading 24% against 26%. Questions better 23, worse 20, the same 57.
- **Opus 5.6:** good 88% against 95%, -7.0 points: star_described is better. Misleading 6% against 2%. Questions better 2, worse 9, the same 89.

| Model | Question | Kind | Text | view_from | star_described | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 0 of 3 | 0 / 3 | view_from |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 0 of 3 | 1 / 3 | view_from |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 0 of 3 | 1 of 3 | 3 / 2 | star_described |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 2 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 0 of 3 | 1 of 3 | 3 / 1 | star_described |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 2 of 3 | 0 of 3 | 1 / 0 | view_from |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 2 of 3 | 1 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 0 of 3 | 1 of 3 | 3 / 1 | star_described |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 1 of 3 | 0 / 2 | view_from |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 3 | 0 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 1 of 3 | 0 of 3 | 2 / 3 | view_from |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 1 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 2 of 3 | 0 of 3 | 1 / 3 | view_from |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 1 of 3 | 0 / 2 | view_from |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 2 of 3 | 0 of 3 | 1 / 2 | view_from |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 3 | 0 of 3 | 2 / 0 |  |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 1 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 3 of 3 | 0 of 3 | 0 / 3 | view_from |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 1 of 3 | 3 / 2 | star_described |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 0 of 3 | 1 of 3 | 2 / 1 | star_described |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 1 of 3 | 0 / 2 | view_from |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 0 of 3 | 2 of 3 | 3 / 1 | star_described |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 3 | 1 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 2 of 3 | 0 of 3 | 0 / 2 | view_from |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 0 of 3 | 0 / 3 | view_from |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 1 of 3 | 3 / 2 | star_described |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 3 / 1 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 2 of 3 | 1 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 1 of 3 | 0 of 3 | 2 / 3 | view_from |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 3 | 2 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 0 of 1 | 0 / 1 | view_from |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 1 | view_from |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## view_from_ontology against view_from_extras, question by question

- **DeepSeek V4.1 Flash:** good 62% against 57%, +4.3 points: a draw. Misleading 20% against 30%. Questions better 27, worse 17, the same 56.
- **Opus 5.6:** good 88% against 83%, +5.0 points: a draw. Misleading 4% against 8%. Questions better 8, worse 3, the same 89.

| Model | Question | Kind | Text | view_from_ontology | view_from_extras | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 2 of 3 | 0 of 3 | 1 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 3 | 3 of 3 | 2 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 1 of 3 | 0 of 3 | 2 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 3 | 1 of 3 | 1 / 2 | view_from_ontology |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 1 of 3 | 0 of 3 | 2 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 3 of 3 | 0 of 3 | 0 / 2 | view_from_ontology |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 0 of 3 | 1 of 3 | 2 / 2 | view_from_extras |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 1 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 1 of 3 | 0 of 3 | 2 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 3 | 2 of 3 | 2 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 3 | 0 of 3 | 1 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 1 of 3 | 0 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 2 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 2 of 3 | 1 of 3 | 1 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 1 of 3 | 2 of 3 | 0 / 1 | view_from_extras |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 1 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 1 of 3 | 1 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 1 of 3 | 3 of 3 | 2 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 0 of 3 | 3 of 3 | 3 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 1 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 3 | 3 of 3 | 2 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 1 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 1 of 3 | 1 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 2 of 3 | 1 of 3 | 0 / 2 | view_from_ontology |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 3 | 0 of 3 | 2 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 1 of 3 | 3 / 2 | view_from_extras |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 0 of 3 | 0 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 2 of 3 | 0 of 3 | 1 / 2 | view_from_ontology |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 3 of 3 | 0 of 3 | 0 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 2 of 3 | 0 of 3 | 1 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 1 of 3 | 2 / 2 | view_from_extras |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 2 of 3 | 1 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 0 of 1 | 0 / 1 | view_from_ontology |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 0 of 1 | 0 / 1 | view_from_ontology |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q019 | limit | so thats how many alltogether | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q020 | connection | whats the most expensive claim in each state? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q023 | word | What counts as closed? And are those all paid? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q025 | word | premium 2022: new business vs renewals? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 1 | 0 of 1 | 0 / 0 | view_from_ontology |
| Opus 5.6 | Q027 | number | how has our premium developed over the years? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 0 of 1 | 0 / 1 | view_from_ontology |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 0 of 1 | 0 / 1 | view_from_ontology |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 1 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 1 | 0 of 1 | 0 / 1 | view_from_ontology |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 1 | 1 of 1 | 0 / 0 | view_from_extras |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 0 of 1 | 1 of 1 | 1 / 0 | view_from_extras |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 0 of 1 | 0 / 1 | view_from_ontology |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 0 of 1 | 0 / 0 | view_from_ontology |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 1 of 1 | 0 / 0 | view_from_extras |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## How the ontology was used in raw_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 98% | 1.8 | 1.5 | 48% of 294 | 67% of 6 |
| Opus 5.6 | 100 | 98% | 1.1 | 1.6 | 92% of 98 | 100% of 2 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 544 | 9.5 | 22 | 448 | 306 | 101 | 41 |
| Opus 5.6 | 115 | 9.3 | 8 | 163 | 107 | 38 | 18 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Loss Payment (4), Paid out (4), Policies without claims (4), Claim (4) | Loss Payment (3), Paid out (1) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 4 of 4 | Agent (who sold it) (4), New business (4), Own policy (sold to themselves) (4), Who sold to whom (connected people) (4) | New business (4), Agent (who sold it) (4), Coverage Year (2), Premium (1) |
| Q003 | open claims by state and how much is reserved? | 4 of 4 | Open claim (4), Reserves (4), Place (state and city) (4), Claim (4) | Reserves (4), Place (state and city) (1), Open claim (1) |
| Q004 | only the ones over 50k please | 4 of 4 | Open claim (4), Total loss (4), Claim (4), Which year is meant (4) | Total loss (4), Place (state and city) (1) |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Outside the coverage dates (4), Coverage Year (4), Active policy (4) | Cover limit (4), Coverage Year (2) |
| Q006 | how exposed are we in new orleans | 4 of 4 | Cover limit (4), Coverage Year (4), Policy (4), Outside the coverage dates (4) | Cover limit (4), Place (state and city) (3), Coverage Year (1) |
| Q007 | 2022 losses by cat type, biggest first | 4 of 4 | Which year is meant (4), Total loss (4), Last year, this year, lately (4), Catastrophe (4) | Coverage Year (4), Which year is meant (3), Total loss (3), Loss Payment (1) |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 4 of 4 | What we do not know about a claim (4), Claim (4), Which year is meant (4), Policies without claims (4) | What we do not know about a claim (4), Claim (2), Finding a person by name (1), Policy holder (customer) (1) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Claim (4), Which year is meant (4), Policies without claims (4) | Open claim (2) |
| Q010 | who has claim 12315022? need to talk to them | 4 of 4 | Claim (4), Policies without claims (4), Which year is meant (4), Claim expenses (3) | What we do not know about a claim (3), Policy holder (customer) (1), Claim (1) |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Open claim (2), What we do not know about a claim (1) |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 4 of 4 | Person with two roles (4), Agent (who sold it) (4), Own policy (sold to themselves) (4), Policy (4) | Agent (who sold it) (2), Policy holder (customer) (2), Policy (1) |
| Q013 | and the yr before? n how does that compare w bob pruitt | 4 of 4 | Agent (who sold it) (4), Who sold to whom (connected people) (4), New business (4), Person with two roles (4) | New business (4), Agent (who sold it) (3), Coverage Year (2) |
| Q014 | how many customers | 4 of 4 | Policy holder (customer) (4), Active policy (4), Finding a person by name (4), New business (4) | Policy holder (customer) (4), Same person, entered twice (2) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 4 of 4 | Premium (3), Average premium (3), Size: big and small (3), Coverage Year (3) | Coverage Year (1) |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Loss Reserve (4), Reserves (4), Claim (4), Policies without claims (4) | Loss Reserve (4) |
| Q017 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Policy (4), Outside the coverage dates (4), Last year, this year, lately (4) | New business (4), Coverage Year (4) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 4 of 4 | Total loss (4), Claim (4), Which year is meant (4), Loss Reserve (4) | Loss Reserve (1), Reserves (1), Policy holder (customer) (1), Finding a person by name (1) |
| Q019 | so thats how many alltogether | 1 of 4 | Open claim (1), Which year is meant (1), What we do not know about a claim (1), Claim (1) | none |
| Q020 | whats the most expensive claim in each state? | 4 of 4 | Total loss (4), Severity and frequency (4), Place (state and city) (4), Claim (4) | Total loss (4), Place (state and city) (4) |
| Q021 | and today? | 4 of 4 | Active policy (4), Policy (4), Own policy (sold to themselves) (4), Policies without claims (4) | Active policy (4) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (1), What we do not know about a claim (1), Open claim (1), Claim (1) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Paid out (4), Which year is meant (4), Claim (4) | Open claim (4), Paid out (3) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 4 of 4 | Open claim (4), What we do not know about a claim (4), Time to close a claim (4), Which year is meant (4) | Open claim (2) |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Renewal, retention and lapse (4), Premium (4) | New business (4), Coverage Year (4), Premium (3) |
| Q026 | Median time to close a claim, Texas against the other states? | 4 of 4 | Time to close a claim (4), Place (state and city) (4), Claim (4), Policies without claims (4) | Time to close a claim (4), Place (state and city) (3), Claims to check (three rules) (1) |
| Q027 | how has our premium developed over the years? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (3), Coverage Year (3) |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Coverage Year (4), Policy (4), Last year, this year, lately (4) | Active policy (4), Coverage Year (4), Policy (1) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (2) |
| Q030 | How many claims came in last month? | 4 of 4 | Last year, this year, lately (4), What we do not know about a claim (4), Where our data begins and ends (4), Which year is meant (4) | Last year, this year, lately (3), What we do not know about a claim (3) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 4 of 4 | Severity and frequency (4), Catastrophe (4), Storm and weather (4), Place (state and city) (4) | Severity and frequency (4), Place (state and city) (2), Catastrophe (1) |
| Q032 | are we closing claims faster in 2024 than in 2022? | 4 of 4 | Time to close a claim (4), Open claim (4), Claim (4), Which year is meant (4) | Time to close a claim (4), Which year is meant (3) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4), Loss ratio (3), Claim (3) | Profit and running costs (3), Loss ratio (1) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (4) |
| Q035 | which states are we in and how many policies each | 4 of 4 | Place (state and city) (4), Policy (4), Severity and frequency (4), Size: big and small (4) | Place (state and city) (3) |
| Q036 | customers with 4+ policies and never a claim | 4 of 4 | Policies without claims (4), Policy holder (customer) (4), Policy (4), Claim (4) | Policy holder (customer) (4), Policies without claims (4), Policy (2) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 4 of 4 | Total loss (4), Claim (4), Loss ratio (3), Expense Reserve (3) | Total loss (3) |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 4 of 4 | Premium (4), Average premium (4), Size: big and small (4), Coverage Year (4) | Premium (4), Cover limit (2) |
| Q039 | what did floods cost us for cov yr 2024 | 4 of 4 | Coverage Year (4), Which year is meant (4), Last year, this year, lately (4), Outside the coverage dates (4) | Total loss (4), Coverage Year (3), Catastrophe (2) |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Policy (4), New business (4), Coverage Year (4) | Renewal, retention and lapse (4), Coverage Year (4), Policy (1) |
| Q041 | Why did our written premium go down in 2022? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4), Coverage Year (1) |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 4 of 4 | Same person, entered twice (4), Policy holder (customer) (4), Person (4), Person with two roles (4) | Same person, entered twice (2) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | What we do not know about a claim (4), Which year is meant (4), Claim (4), Outside the coverage dates (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage Year (4), Renewal, retention and lapse (4), Place (state and city) (4), Policy (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), Policy (4), New business (4), Size: big and small (4) | Renewal, retention and lapse (4), Coverage Year (4) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (4) | New business (4), Coverage Year (3), Place (state and city) (2), Policy (1) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | 2024 is not final (4), Loss ratio (4), Profit and running costs (4), Best and worst (4) | 2024 is not final (4), Loss ratio (4), Coverage Year (2) |
| Q048 | n what % of the total is that | 4 of 4 | Premium (4), Size: big and small (4), Average premium (4), Loss ratio (4) | Premium (4), Place (state and city) (1) |
| Q049 | Written premium by year, 2015 to 2024. | 4 of 4 | Premium (4), Average premium (4), Coverage Year (4), Loss ratio (4) | Premium (4), Coverage Year (3) |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 4 of 4 | Agent (who sold it) (4), New business (4), Own policy (sold to themselves) (4), Policy (4) | New business (4), Agent (who sold it) (4), Coverage Year (3) |
| Q051 | Premium and LR since inception, by year, please. | 4 of 4 | Loss ratio (4), Which year is meant (4), 2024 is not final (4), Premium (4) | Loss ratio (3), Coverage Year (2), Total loss (1), Premium (1) |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 4 of 4 | Time to close a claim (4), Open claim (4), Which year is meant (4), Last year, this year, lately (4) | Time to close a claim (2) |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Cover limit (4), Outside the coverage dates (4), Coverage Year (4), Active policy (4) | Coverage Year (4), Cover limit (3) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 4 of 4 | Open claim (4), Claim (4), Which year is meant (4), Policies without claims (4) | Open claim (1) |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 4 of 4 | Policy holder (customer) (4), Who sold to whom (connected people) (4), Person with two roles (4), Agent (who sold it) (4) | Person with two roles (4), Claim (1), Policy (1) |
| Q056 | Policyholder count for the file, please. | 4 of 4 | Policy holder (customer) (4), Person with two roles (1), Person (1), Agent (who sold it) (1) | Policy holder (customer) (4) |
| Q057 | ok and for the 3 yrs together? | 4 of 4 | Policy holder (customer) (4), Person with two roles (4), Policy (4), New business (4) | Coverage Year (3), Policy holder (customer) (3) |
| Q058 | and lousiana? | 4 of 4 | Open claim (4), Storm and weather (4), Claim (4), Which year is meant (4) | Storm and weather (1), Place (state and city) (1) |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4), Severity and frequency (2), New business (2), Policy (2) | Renewal, retention and lapse (4), Coverage Year (4), Premium (1) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (2), Coverage Year (2), Total loss (1), Which year is meant (1) |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Coverage Year (4), Size: big and small (4), Average premium (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 4 of 4 | Open claim (4), Who sold to whom (connected people) (4), Person (4), Claim (4) | Claim (2), Finding a person by name (1) |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Agent (who sold it) (4), Policy (4), Own policy (sold to themselves) (4) | New business (4), Coverage Year (4), Agent (who sold it) (3) |
| Q064 | policies with 10 or more claims. numbers and count for each | 4 of 4 | Who sold to whom (connected people) (4), Policies without claims (4), Policy (4), Claim (4) | Claim (4), Coverage Year (2) |
| Q065 | whos our worst agent | 4 of 4 | Best and worst (4), Agent (who sold it) (4), Own policy (sold to themselves) (3), Person with two roles (3) | Best and worst (4), Agent (who sold it) (3), Loss ratio (1) |
| Q066 | send me the top 10 | 1 of 4 | Best and worst (1), Claim (1), Premium (1), Size: big and small (1) | Best and worst (1) |
| Q067 | avg cost per claim goes up every yr, doesnt it | 4 of 4 | Severity and frequency (4), Which year is meant (4), Average premium (4), Total loss (4) | Severity and frequency (4), Coverage Year (4), Total loss (4), Which year is meant (1) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Best and worst (4), Person with two roles (4), Policy holder (customer) (4), Finding a person by name (4) | Size: big and small (4), Best and worst (3), Agent (who sold it) (2), Policy (1) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 4 of 4 | Cover limit (4), What we do not know about people and policies (4), Total loss (4), Coverage Year (4) | Cover limit (4), Coverage Year (3), Place (state and city) (1) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 4 of 4 | Total loss (4), Paid out (4), 2024 is not final (4), Claim (4) | Total loss (3), Coverage Year (3), Paid out (1), Claim (1) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (2), Open claim (1) |
| Q072 | How much of our premium comes from the top 10 customers? | 4 of 4 | Premium (4), Policy holder (customer) (4), Size: big and small (4), Average premium (4) | Premium (4), Size: big and small (4), Policy holder (customer) (4), Coverage Year (1) |
| Q073 | Why are so many 2024 claims still open? | 4 of 4 | Open claim (4), Claims to check (three rules) (4), Claim (4), Which year is meant (4) | Open claim (2), Which year is meant (2), Coverage Year (2), Claims to check (three rules) (1) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 4 of 4 | Active policy (4), Policy (4), New business (4), Own policy (sold to themselves) (4) | Policy (2) |
| Q075 | same for 2024 pls, high to low | 4 of 4 | Place (state and city) (4), Average premium (4), Severity and frequency (4), Size: big and small (4) | Premium (3), Place (state and city) (2), Coverage Year (1) |
| Q076 | Median days to close a claim, by year closed. | 4 of 4 | Time to close a claim (4), Open claim (4), Which year is meant (4), Claim (4) | Time to close a claim (4), Which year is meant (1) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 4 of 4 | Open claim (4), Policy holder (customer) (4), Place (state and city) (4), Reserves (4) | Place (state and city) (3), Claim (3), Reserves (2), Open claim (2) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Open claim (4), Claim (4), Last year, this year, lately (4) | Which year is meant (4), Coverage Year (1) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4), What we do not know about a claim (1) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Catastrophe (4), Storm and weather (4), Total loss (4), Loss ratio (4) | Total loss (4), Storm and weather (1), Catastrophe (1) |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 4 of 4 | Active policy (4), Which year is meant (4), Policy (4), Claim (4) | Outside the coverage dates (2) |
| Q082 | premium 2023 vs 2022, diff in $ and % | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Coverage Year (3), Premium (2) |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 3 of 4 | Open claim (3), Which year is meant (3), Claim (3), Policies without claims (3) | Claim (1), Which year is meant (1), Claims to check (three rules) (1) |
| Q084 | premium history of the policy ending in 336 pls | 4 of 4 | Policy (4), Premium (4), Average premium (4), Size: big and small (4) | Premium (4) |
| Q085 | how many did we lose in 2023 | 4 of 4 | Renewal, retention and lapse (4), Total loss (4), Policies without claims (3), Loss ratio (3) | Renewal, retention and lapse (3), Coverage Year (2) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 4 of 4 | Total loss (4), Policies without claims (4), Claim (4), Which year is meant (4) | Total loss (4), Coverage Year (4), Which year is meant (2) |
| Q087 | ok n how much is still parked on it | 4 of 4 | Reserves (4), Open claim (4), Expense Reserve (4), Loss Reserve (4) | Reserves (1) |
| Q088 | hows texas doing this yr vs last | 4 of 4 | Place (state and city) (4), Loss ratio (4), Which year is meant (4), Size: big and small (4) | Last year, this year, lately (3), Coverage Year (3), Place (state and city) (2), Loss ratio (2) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 4 | Premium (3), Average premium (3), Loss ratio (3), Size: big and small (3) | Coverage Year (3), Premium (2) |
| Q090 | why fewer new policies in q4 24 than in q3? | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (4) | New business (4), Coverage Year (3) |
| Q091 | Can I see that per quarter instead? | 4 of 4 | New business (4), Policy (4), Policy holder (customer) (4), Active policy (3) | New business (4), Coverage Year (3), Policy (1) |
| Q092 | Same thing without cat, please. | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Catastrophe (4) | Loss ratio (4), Coverage Year (3), Catastrophe (1), Total loss (1) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4), Catastrophe (4), Storm and weather (4), Loss ratio (4) | Severity and frequency (4), Place (state and city) (2), Catastrophe (1), Total loss (1) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Average premium (4), Coverage Year (4), Loss ratio (4) | Premium (4) |
| Q095 | ok and gwp for kansas | 4 of 4 | Premium (4), Place (state and city) (4), Size: big and small (4), Average premium (4) | Premium (3), Place (state and city) (2), Coverage Year (2) |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 4 of 4 | Paid out (4), Claim (4), Policies without claims (4), What we do not know about a claim (4) | Paid out (2), Finding a person by name (1), Policy holder (customer) (1) |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Claim (4), Policies without claims (4), Time to close a claim (4) | Open claim (3), Time to close a claim (1) |
| Q098 | Policies by state, highest to lowest. | 4 of 4 | Place (state and city) (4), Policy (4), Severity and frequency (4), Size: big and small (4) | Place (state and city) (4) |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 4 of 4 | Claim (4), Policies without claims (4), Which year is meant (4), Claims to check (three rules) (4) | Claim (4), What we do not know about a claim (1) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Agent (who sold it) (4), Policy (4), Own policy (sold to themselves) (4) | New business (4), Agent (who sold it) (4), Coverage Year (3), Who sold to whom (connected people) (1) |

## How the ontology was used in star_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 82% | 1.1 | 0.6 | 64% of 247 | 70% of 53 |
| Opus 5.6 | 100 | 75% | 0.8 | 0.7 | 95% of 75 | 96% of 25 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 330 | 9.6 | 12 | 192 | 157 | 24 | 11 |
| Opus 5.6 | 79 | 9.5 | 4 | 72 | 64 | 6 | 2 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), What we do not know about a claim (4), Reserves (4), Claim (4) | Paid out (1), Loss Payment (1) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 4 of 4 | Agent (who sold it) (4), New business (4), Average premium (4), Premium (4) | New business (3), Premium (1) |
| Q003 | open claims by state and how much is reserved? | 4 of 4 | Open claim (4), Claim (4), Which year is meant (4), Policies without claims (4) | Reserves (3) |
| Q004 | only the ones over 50k please | 4 of 4 | Total loss (4), Policies without claims (4), Claim (4), Which year is meant (4) | none |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Claim (4), Outside the coverage dates (4), Coverage Year (4) | Cover limit (4) |
| Q006 | how exposed are we in new orleans | 4 of 4 | Cover limit (4), Coverage Year (2), Total loss (2), Outside the coverage dates (2) | Cover limit (4) |
| Q007 | 2022 losses by cat type, biggest first | 4 of 4 | Catastrophe (4), Total loss (4), Loss ratio (4), 2024 is not final (4) | Which year is meant (2), Total loss (1) |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 4 | What we do not know about a claim (3), Which year is meant (3), Claim (3), Policies without claims (3) | What we do not know about a claim (3) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Claim (4), Which year is meant (4), Policies without claims (4) | Open claim (1) |
| Q010 | who has claim 12315022? need to talk to them | 3 of 4 | What we do not know about people and policies (3), Policies without claims (3), Policy holder (customer) (2), Policy (2) | none |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | none |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 4 | Open claim (1), Policy holder (customer) (1), Finding a person by name (1), Person with two roles (1) | Finding a person by name (1) |
| Q013 | and the yr before? n how does that compare w bob pruitt | 4 of 4 | Which year is meant (4), Agent (who sold it) (4), Coverage Year (4), New business (4) | New business (3), Which year is meant (1) |
| Q014 | how many customers | 2 of 4 | Policy holder (customer) (2), Active policy (2), Finding a person by name (2), New business (2) | Policy holder (customer) (1) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 4 | Coverage Year (2), Outside the coverage dates (2), Policy (2), Premium (2) | none |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Loss Reserve (4), Reserves (4), Claim (4), Policies without claims (4) | Loss Reserve (2), Zero, none and not known (1) |
| Q017 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Policy (4), Active policy (4), Average premium (3) | New business (4) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 4 of 4 | Total loss (4), Claim (4), Which year is meant (4), Loss Reserve (4) | Finding a person by name (1) |
| Q019 | so thats how many alltogether | 0 of 4 | none | none |
| Q020 | whats the most expensive claim in each state? | 4 of 4 | Total loss (4), Severity and frequency (4), Claim (4), Size: big and small (3) | Total loss (4) |
| Q021 | and today? | 3 of 4 | Active policy (3), Policy (3), Outside the coverage dates (3), Last year, this year, lately (3) | Last year, this year, lately (1) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (2), What we do not know about a claim (1), Open claim (1) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (4) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 4 | Open claim (3), Time to close a claim (3), Which year is meant (3), Claim (3) | Open claim (2) |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Renewal, retention and lapse (4), Coverage Year (4) | New business (3) |
| Q026 | Median time to close a claim, Texas against the other states? | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (2) |
| Q027 | how has our premium developed over the years? | 4 of 4 | Premium (4), Average premium (4), Which year is meant (4), Last year, this year, lately (4) | Premium (2), Coverage Year (1) |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Coverage Year (4), Policy (4), Last year, this year, lately (4) | Active policy (3) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Policies without claims (4), Severity and frequency (4) | Loss ratio (3) |
| Q030 | How many claims came in last month? | 4 of 4 | What we do not know about a claim (4), Which year is meant (4), Claim (4), Outside the coverage dates (4) | Last year, this year, lately (3), What we do not know about a claim (2) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 4 of 4 | Claim expenses (4), Severity and frequency (4), Total loss (4), Loss ratio (4) | Severity and frequency (4) |
| Q032 | are we closing claims faster in 2024 than in 2022? | 4 of 4 | Time to close a claim (4), Which year is meant (4), Claim (4), Last year, this year, lately (4) | Time to close a claim (4), Which year is meant (3), 2024 is not final (1) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4), Loss ratio (3), Best and worst (3) | Profit and running costs (4), Loss ratio (1) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (4), Total loss (1) |
| Q035 | which states are we in and how many policies each | 3 of 4 | Active policy (3), Place (state and city) (3), Policy (3), Severity and frequency (3) | Place (state and city) (2) |
| Q036 | customers with 4+ policies and never a claim | 3 of 4 | Policies without claims (3), Policy (3), Policy holder (customer) (3), Claim (3) | Policies without claims (3) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 4 of 4 | Total loss (4), Loss Reserve (4), Loss Payment (4), Reserves (4) | Total loss (1) |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 4 | Coverage Year (3), Premium (3), Which year is meant (3), Last year, this year, lately (3) | Cover limit (1), Premium (1) |
| Q039 | what did floods cost us for cov yr 2024 | 4 of 4 | Total loss (4), Claim expenses (3), Coverage Year (3), Loss ratio (3) | Total loss (2), 2024 is not final (1) |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Coverage Year (4), Outside the coverage dates (4), Policy (4) | Renewal, retention and lapse (4) |
| Q041 | Why did our written premium go down in 2022? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (2), New business (2) |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 2 of 4 | Same person, entered twice (2), Finding a person by name (2), Person (2), Person with two roles (2) | Same person, entered twice (1) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | What we do not know about a claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage Year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), New business (4), Policy (4), Coverage Year (4) | Renewal, retention and lapse (4) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Policy (4), Active policy (4), What we do not know about people and policies (4) | New business (4) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | Loss ratio (4), Where our data begins and ends (4), Policies without claims (4), Claim (4) | 2024 is not final (4) |
| Q048 | n what % of the total is that | 0 of 4 | none | none |
| Q049 | Written premium by year, 2015 to 2024. | 4 of 4 | Premium (4), Average premium (4), Coverage Year (4), Loss ratio (4) | Premium (1) |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 4 of 4 | New business (4), Agent (who sold it) (4), Coverage Year (4), Policy (4) | New business (4) |
| Q051 | Premium and LR since inception, by year, please. | 4 of 4 | Loss ratio (4), 2024 is not final (4), Best and worst (4), Profit and running costs (4) | Loss ratio (3), Which year is meant (1), 2024 is not final (1) |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 0 of 4 | none | none |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Coverage Year (4), Cover limit (4), Premium (4), Average premium (4) | Cover limit (2) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 4 | none | none |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 2 of 4 | Person with two roles (2), Policy holder (customer) (2), Same person, entered twice (2), Policy (2) | Person with two roles (2) |
| Q056 | Policyholder count for the file, please. | 4 of 4 | Policy holder (customer) (4), Policy (4), Active policy (4), Average premium (4) | Policy holder (customer) (3) |
| Q057 | ok and for the 3 yrs together? | 2 of 4 | Coverage Year (2), Policy holder (customer) (2), Policy (2), New business (2) | none |
| Q058 | and lousiana? | 0 of 4 | none | none |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4), Coverage Year (1), Which year is meant (1), Severity and frequency (1) | Renewal, retention and lapse (4) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Total loss (4) | Loss ratio (2) |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Coverage Year (4), Average premium (4), Loss ratio (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 1 of 4 | Policy holder (customer) (1), Open claim (1), Policies without claims (1), Claim (1) | none |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Agent (who sold it) (4), Coverage Year (4), Policy (4) | New business (4) |
| Q064 | policies with 10 or more claims. numbers and count for each | 0 of 4 | none | none |
| Q065 | whos our worst agent | 4 of 4 | Best and worst (4), Agent (who sold it) (4), Cover limit (4), Own policy (sold to themselves) (4) | Best and worst (4), Loss ratio (2) |
| Q066 | send me the top 10 | 2 of 4 | Best and worst (2), Premium (2), Size: big and small (2), Claim (2) | Best and worst (1) |
| Q067 | avg cost per claim goes up every yr, doesnt it | 4 of 4 | Severity and frequency (4), Average premium (4), Total loss (4), Which year is meant (4) | Severity and frequency (4) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Best and worst (4), Policy holder (customer) (4), Person with two roles (4), Policies without claims (4) | Best and worst (3), Size: big and small (2) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 4 of 4 | Cover limit (4), Coverage Year (4), Total loss (3), Active policy (2) | Cover limit (4) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 4 of 4 | Cover limit (4), Total loss (4), Paid out (4), Outside the coverage dates (4) | Paid out (1), Total loss (1) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (4), Open claim (1) |
| Q072 | How much of our premium comes from the top 10 customers? | 3 of 4 | Size: big and small (3), Premium (3), Best and worst (3), Policy holder (customer) (3) | Size: big and small (3) |
| Q073 | Why are so many 2024 claims still open? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Reserves (4) | Open claim (2), 2024 is not final (1), Which year is meant (1) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Policy (3), Average premium (3), Active policy (3), New business (3) | Active policy (1) |
| Q075 | same for 2024 pls, high to low | 1 of 4 | Which year is meant (1), Average premium (1), Coverage Year (1), Last year, this year, lately (1) | none |
| Q076 | Median days to close a claim, by year closed. | 2 of 4 | Time to close a claim (2), Which year is meant (2), Open claim (2), Claim (2) | Time to close a claim (2), Which year is meant (1) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 4 of 4 | Open claim (4), Policies without claims (4), Claim (4), Which year is meant (4) | Open claim (2), Reserves (2), Claims to check (three rules) (1) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Open claim (4), Claim (4), Last year, this year, lately (4) | Which year is meant (4) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Catastrophe (4), Storm and weather (4), Total loss (4), Loss ratio (4) | Storm and weather (4) |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 1 of 4 | Outside the coverage dates (1), Claim (1), Active policy (1), Which year is meant (1) | none |
| Q082 | premium 2023 vs 2022, diff in $ and % | 3 of 4 | Average premium (3), Which year is meant (3), Premium (3), Last year, this year, lately (3) | Premium (1) |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 1 of 4 | Which year is meant (1), Last year, this year, lately (1), Claim (1), Policies without claims (1) | none |
| Q084 | premium history of the policy ending in 336 pls | 2 of 4 | Policy (2), Best and worst (2), Average premium (2), Size: big and small (2) | none |
| Q085 | how many did we lose in 2023 | 4 of 4 | Total loss (4), Which year is meant (3), Renewal, retention and lapse (3), Last year, this year, lately (3) | Total loss (1), Which year is meant (1), Renewal, retention and lapse (1) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 4 of 4 | Total loss (4), Claim (4), Policies without claims (4), Which year is meant (4) | Total loss (3) |
| Q087 | ok n how much is still parked on it | 0 of 4 | none | none |
| Q088 | hows texas doing this yr vs last | 3 of 4 | Last year, this year, lately (3), Where our data begins and ends (3), 2024 is not final (3), Place (state and city) (3) | Last year, this year, lately (3), Loss ratio (2), Loss Payment (1) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 4 | Coverage Year (1), Premium (1), Which year is meant (1), Cover limit (1) | none |
| Q090 | why fewer new policies in q4 24 than in q3? | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (3) | New business (4) |
| Q091 | Can I see that per quarter instead? | 2 of 4 | New business (2), Policy (2), Active policy (2), Cover limit (2) | New business (2) |
| Q092 | Same thing without cat, please. | 4 of 4 | Loss ratio (4), Catastrophe (4), Policies without claims (4), Which year is meant (4) | Loss ratio (2), Catastrophe (1) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4) | Severity and frequency (4) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Coverage Year (4), Average premium (4), Loss ratio (4) | Premium (4) |
| Q095 | ok and gwp for kansas | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (1) |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 4 | Paid out (3), Policies without claims (3), Claim (3), What we do not know about a claim (3) | none |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Time to close a claim (4), 2024 is not final (4), Profit and running costs (4) | Open claim (1), Loss ratio (1) |
| Q098 | Policies by state, highest to lowest. | 4 of 4 | Place (state and city) (4), Policy (4), Severity and frequency (4), Size: big and small (4) | Place (state and city) (3) |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 3 of 4 | Claim (3), Policies without claims (3), Which year is meant (3), Claims to check (three rules) (3) | Claim (3), Claims to check (three rules) (1) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Policy (4), Agent (who sold it) (4), Coverage Year (4) | New business (4) |

## How the ontology was used in layer_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 74% | 1.0 | 0.7 | 60% of 221 | 65% of 79 |
| Opus 5.6 | 100 | 64% | 0.7 | 0.6 | 88% of 64 | 78% of 36 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 301 | 9.4 | 17 | 200 | 162 | 33 | 5 |
| Opus 5.6 | 68 | 9.3 | 5 | 55 | 46 | 9 | 0 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Loss Payment (4), Paid out (4), Which year is meant (4), Claim (4) | Loss Payment (3), What we do not know about a claim (3), Paid out (2), Claim (1) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 3 of 4 | Agent (who sold it) (3), New business (3), Premium (3), Own policy (sold to themselves) (3) | New business (2) |
| Q003 | open claims by state and how much is reserved? | 1 of 4 | Open claim (1), Reserves (1), Claim (1), Expense Reserve (1) | none |
| Q004 | only the ones over 50k please | 0 of 4 | none | none |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage Year (4), Which year is meant (4), Last year, this year, lately (4) | Cover limit (4) |
| Q006 | how exposed are we in new orleans | 4 of 4 | Cover limit (4), Place (state and city) (1), Size: big and small (1) | Cover limit (3) |
| Q007 | 2022 losses by cat type, biggest first | 4 of 4 | Catastrophe (4), What we do not know about people and policies (4), Total loss (4), Loss ratio (4) | none |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 4 | What we do not know about a claim (3), Which year is meant (3), Claim (3), Policies without claims (3) | What we do not know about a claim (3) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | Open claim (4) |
| Q010 | who has claim 12315022? need to talk to them | 4 of 4 | Policies without claims (4), What we do not know about people and policies (3), Policy holder (customer) (3), Person with two roles (3) | What we do not know about people and policies (2), What we do not know about a claim (1) |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | What we do not know about a claim (2), Claims to check (three rules) (1) |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 3 of 4 | Policy holder (customer) (3), Person with two roles (3), Policy (3), Own policy (sold to themselves) (3) | none |
| Q013 | and the yr before? n how does that compare w bob pruitt | 1 of 4 | New business (1), Agent (who sold it) (1), Coverage Year (1), Renewal, retention and lapse (1) | New business (1) |
| Q014 | how many customers | 4 of 4 | Policy holder (customer) (4), Active policy (4), Finding a person by name (4), New business (4) | Same person, entered twice (4), Policy holder (customer) (3) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 4 | Agent (who sold it) (3), Own policy (sold to themselves) (3), What we do not know about people and policies (3), Best and worst (2) | none |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Loss Reserve (4), Reserves (4), Claim (4), Policies without claims (4) | Loss Reserve (3), Zero, none and not known (1) |
| Q017 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Policy (4), Average premium (4), Coverage Year (4) | New business (3) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 4 of 4 | Which year is meant (4), Policies without claims (4), Claim (4), Open claim (4) | What we do not know about a claim (1), Reserves (1) |
| Q019 | so thats how many alltogether | 0 of 4 | none | none |
| Q020 | whats the most expensive claim in each state? | 2 of 4 | Total loss (2), Severity and frequency (2), Which year is meant (2), Best and worst (2) | Total loss (1) |
| Q021 | and today? | 2 of 4 | Active policy (2), Policy (2), Outside the coverage dates (2), Where our data begins and ends (2) | Active policy (1) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | What we do not know about a claim (2), Paid out (1), Open claim (1) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (4), Reserves (2), Paid out (2) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 4 of 4 | Open claim (4), Last year, this year, lately (4), Which year is meant (4), Time to close a claim (4) | Open claim (2) |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Coverage Year (4), Renewal, retention and lapse (4) | New business (3) |
| Q026 | Median time to close a claim, Texas against the other states? | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (3) |
| Q027 | how has our premium developed over the years? | 0 of 4 | none | none |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Coverage Year (4), Policy (4), Last year, this year, lately (4) | Active policy (4) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Loss ratio (4), Policy (4), 2024 is not final (4), Severity and frequency (4) | Loss ratio (1) |
| Q030 | How many claims came in last month? | 4 of 4 | Last year, this year, lately (4), What we do not know about a claim (4), Which year is meant (4), Where our data begins and ends (4) | Last year, this year, lately (2), Where our data begins and ends (1), What we do not know about a claim (1) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 4 | Severity and frequency (1), Catastrophe (1), Total loss (1), Storm and weather (1) | Severity and frequency (1) |
| Q032 | are we closing claims faster in 2024 than in 2022? | 3 of 4 | Time to close a claim (3), Severity and frequency (3), Which year is meant (3), Claim (3) | Time to close a claim (2), Which year is meant (2) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4), Last year, this year, lately (2), Loss ratio (2) | Profit and running costs (3) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (4) |
| Q035 | which states are we in and how many policies each | 0 of 4 | none | none |
| Q036 | customers with 4+ policies and never a claim | 3 of 4 | Policy holder (customer) (3), Active policy (3), New business (3), Person with two roles (3) | Same person, entered twice (2), Policies without claims (1) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 4 of 4 | Total loss (4), Claim (4), Loss ratio (4), Which year is meant (3) | Which year is meant (3) |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 4 | Best and worst (3), Premium (3), Loss ratio (3), Average premium (3) | Premium (2), Cover limit (2) |
| Q039 | what did floods cost us for cov yr 2024 | 1 of 4 | Total loss (1), Catastrophe (1), Storm and weather (1), Loss ratio (1) | 2024 is not final (1) |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Coverage Year (4), Outside the coverage dates (4), Policy (4) | Renewal, retention and lapse (4) |
| Q041 | Why did our written premium go down in 2022? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (2) |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 4 of 4 | Finding a person by name (4), Same person, entered twice (4), Person with two roles (4), What we do not know about people and policies (4) | Same person, entered twice (4), Finding a person by name (2) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | What we do not know about a claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage Year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), New business (4), Policy (4), Coverage Year (4) | Renewal, retention and lapse (4) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Policy (4), Active policy (4), Coverage Year (4) | New business (4) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | 2024 is not final (4), Loss ratio (4), Profit and running costs (4), Best and worst (4) | 2024 is not final (4) |
| Q048 | n what % of the total is that | 0 of 4 | none | none |
| Q049 | Written premium by year, 2015 to 2024. | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (1) |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 4 | Agent (who sold it) (3), Own policy (sold to themselves) (3), Person with two roles (3), New business (2) | New business (1) |
| Q051 | Premium and LR since inception, by year, please. | 4 of 4 | Loss ratio (3), Which year is meant (3), 2024 is not final (3), Premium (3) | Which year is meant (2), 2024 is not final (1) |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 0 of 4 | none | none |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Cover limit (4), Outside the coverage dates (4), Coverage Year (4), Active policy (4) | Cover limit (4), Size: big and small (1) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 4 | none | none |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 3 of 4 | Person with two roles (3), Policy holder (customer) (3), Own policy (sold to themselves) (3), Agent (who sold it) (3) | Person with two roles (1), Own policy (sold to themselves) (1) |
| Q056 | Policyholder count for the file, please. | 4 of 4 | Policy holder (customer) (4), Policy (4), Active policy (4), Average premium (4) | Policy holder (customer) (3), Same person, entered twice (2) |
| Q057 | ok and for the 3 yrs together? | 1 of 4 | Policy holder (customer) (1), Policy (1), Coverage Year (1), Person with two roles (1) | none |
| Q058 | and lousiana? | 0 of 4 | none | none |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4) | Renewal, retention and lapse (4) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), Which year is meant (4), 2024 is not final (4), Claim (4) | none |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Coverage Year (4), Average premium (4), Loss ratio (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 1 of 4 | Open claim (1), Claim (1), Policies without claims (1), Which year is meant (1) | none |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Policy (4), Own policy (sold to themselves) (4), Policy holder (customer) (3) | New business (4) |
| Q064 | policies with 10 or more claims. numbers and count for each | 2 of 4 | Severity and frequency (2), Which year is meant (2), Policies without claims (2), Average premium (2) | none |
| Q065 | whos our worst agent | 4 of 4 | Best and worst (4), Agent (who sold it) (4), Cover limit (4), Own policy (sold to themselves) (4) | Best and worst (4) |
| Q066 | send me the top 10 | 0 of 4 | none | none |
| Q067 | avg cost per claim goes up every yr, doesnt it | 1 of 4 | Severity and frequency (1), Average premium (1), Total loss (1), Which year is meant (1) | Severity and frequency (1) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Best and worst (4), Policy holder (customer) (4), Active policy (4), Finding a person by name (4) | Best and worst (4), Size: big and small (1), Agent (who sold it) (1) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 3 of 4 | Cover limit (3), Premium (3), Size: big and small (3), Coverage Year (2) | Cover limit (3) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 4 of 4 | Total loss (4), Paid out (4), Reserves (4), What we do not know about a claim (4) | Paid out (1) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (3), Open claim (2) |
| Q072 | How much of our premium comes from the top 10 customers? | 2 of 4 | Size: big and small (2), Premium (2), Policy holder (customer) (2), New business (2) | Size: big and small (2), Same person, entered twice (1) |
| Q073 | Why are so many 2024 claims still open? | 4 of 4 | Open claim (4), Claim (4), Which year is meant (4), Time to close a claim (4) | 2024 is not final (2), Open claim (2) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Policy (3), Claim (3), Own policy (sold to themselves) (3), Policy holder (customer) (3) | Active policy (3), Policy (1) |
| Q075 | same for 2024 pls, high to low | 0 of 4 | none | none |
| Q076 | Median days to close a claim, by year closed. | 2 of 4 | Time to close a claim (2), Claim (2), Which year is meant (2), Policies without claims (2) | Time to close a claim (2) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 3 of 4 | Open claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Open claim (1) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Open claim (4), Last year, this year, lately (4), Coverage Year (4) | Which year is meant (4) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4), Same person, entered twice (1), Claim (1), What we do not know about a claim (1) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Storm and weather (4), Catastrophe (4), Total loss (4), Loss ratio (4) | Catastrophe (2), Storm and weather (1) |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 0 of 4 | none | none |
| Q082 | premium 2023 vs 2022, diff in $ and % | 0 of 4 | none | none |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 1 of 4 | Which year is meant (1), Last year, this year, lately (1), Claim (1), Coverage Year (1) | none |
| Q084 | premium history of the policy ending in 336 pls | 3 of 4 | Policy (3), Best and worst (3), Average premium (3), Same person, entered twice (3) | Policy (1) |
| Q085 | how many did we lose in 2023 | 4 of 4 | Total loss (4), Policies without claims (4), Renewal, retention and lapse (3), Loss ratio (3) | Renewal, retention and lapse (1), Total loss (1), Which year is meant (1) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 4 | Which year is meant (1), Total loss (1), Coverage Year (1), Claim (1) | none |
| Q087 | ok n how much is still parked on it | 0 of 4 | none | none |
| Q088 | hows texas doing this yr vs last | 4 of 4 | Last year, this year, lately (4), Loss ratio (3), Place (state and city) (3), Which year is meant (3) | Last year, this year, lately (4), 2024 is not final (1) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 0 of 4 | none | none |
| Q090 | why fewer new policies in q4 24 than in q3? | 4 of 4 | New business (4), Coverage Year (4), Policy (4), What we do not know about people and policies (3) | New business (3), What we do not know about people and policies (1) |
| Q091 | Can I see that per quarter instead? | 3 of 4 | New business (3), Policy (3), Active policy (3), Own policy (sold to themselves) (3) | New business (1) |
| Q092 | Same thing without cat, please. | 4 of 4 | Catastrophe (4), Loss ratio (4), Policies without claims (4), Claim (4) | Catastrophe (4), Loss ratio (4) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4) | Severity and frequency (4) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Average premium (4), Coverage Year (4), Loss ratio (4) | Premium (4) |
| Q095 | ok and gwp for kansas | 3 of 4 | Premium (3), Average premium (3), Loss ratio (3), Size: big and small (3) | none |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 4 | Policy holder (customer) (3), Paid out (3), Policies without claims (3), Claim (3) | Paid out (1) |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Claim (4), Policies without claims (4), Time to close a claim (4) | Open claim (3), Time to close a claim (1) |
| Q098 | Policies by state, highest to lowest. | 0 of 4 | none | none |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 3 of 4 | Claim (3), Policies without claims (3), Which year is meant (3), Claim expenses (3) | Claim (3), What we do not know about a claim (2) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (4) | New business (4) |

## How the ontology was used in view_from_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 79% | 1.1 | 0.8 | 59% of 237 | 70% of 63 |
| Opus 5.6 | 100 | 52% | 0.5 | 0.4 | 94% of 52 | 81% of 48 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 324 | 9.5 | 16 | 233 | 191 | 36 | 6 |
| Opus 5.6 | 53 | 9.3 | 4 | 37 | 31 | 6 | 0 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), Claim (4), What we do not know about a claim (4), Reserves (4) | What we do not know about a claim (3), Loss Payment (2), Paid out (1) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 4 of 4 | Agent (who sold it) (4), New business (4), Own policy (sold to themselves) (4), Best and worst (4) | New business (3) |
| Q003 | open claims by state and how much is reserved? | 3 of 4 | Open claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Reserves (2) |
| Q004 | only the ones over 50k please | 0 of 4 | none | none |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage Year (4), Outside the coverage dates (4), Average premium (4) | Cover limit (4) |
| Q006 | how exposed are we in new orleans | 4 of 4 | Cover limit (4), Place (state and city) (3), Size: big and small (3), Coverage Year (2) | Cover limit (4) |
| Q007 | 2022 losses by cat type, biggest first | 4 of 4 | Which year is meant (4), Total loss (4), Claim (4), 2024 is not final (4) | Which year is meant (2) |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 4 | What we do not know about a claim (3), Claim (3), Which year is meant (3), Outside the coverage dates (3) | What we do not know about a claim (3) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Time to close a claim (4), Claim (4), Which year is meant (4) | Open claim (2), Which year is meant (1), Where our data begins and ends (1) |
| Q010 | who has claim 12315022? need to talk to them | 4 of 4 | Policies without claims (4), Person with two roles (4), Claim (4), Policy holder (customer) (3) | What we do not know about people and policies (1) |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | What we do not know about a claim (3), Zero, none and not known (1) |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 3 of 4 | Policy holder (customer) (3), Person with two roles (3), Policies without claims (3), Open claim (2) | Active policy (1), Policy holder (customer) (1) |
| Q013 | and the yr before? n how does that compare w bob pruitt | 3 of 4 | New business (3), Policy (3), Agent (who sold it) (3), Coverage Year (3) | New business (3) |
| Q014 | how many customers | 4 of 4 | Policy holder (customer) (4), Person with two roles (4), Active policy (4), Policy (3) | Policy holder (customer) (3), Same person, entered twice (2) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 4 | Agent (who sold it) (2), Best and worst (2), Own policy (sold to themselves) (2), Person with two roles (2) | Where our data begins and ends (1) |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Loss Reserve (4), Reserves (4), Claim (4), Policies without claims (4) | Loss Reserve (3), Zero, none and not known (1), Claims to check (three rules) (1) |
| Q017 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Average premium (4), Policy (4), Active policy (4) | New business (4) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 4 of 4 | Total loss (4), Claim (4), Which year is meant (4), Loss Reserve (4) | Where our data begins and ends (1), Finding a person by name (1), What we do not know about a claim (1) |
| Q019 | so thats how many alltogether | 3 of 4 | Open claim (3), Which year is meant (3), Last year, this year, lately (3), Claim (3) | Open claim (2) |
| Q020 | whats the most expensive claim in each state? | 3 of 4 | Size: big and small (3), Total loss (3), Place (state and city) (3), Severity and frequency (3) | Severity and frequency (3) |
| Q021 | and today? | 3 of 4 | Active policy (3), Last year, this year, lately (3), Policy (3), Where our data begins and ends (3) | Where our data begins and ends (2) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Which year is meant (4), Paid out (4), Reserves (4) | What we do not know about a claim (3), Paid out (1) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), What we do not know about a claim (4) | Open claim (4), Reserves (3), Paid out (2) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 4 | Open claim (3), Last year, this year, lately (3), Which year is meant (3), Time to close a claim (3) | Open claim (2) |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Renewal, retention and lapse (4), What we do not know about people and policies (4) | New business (4) |
| Q026 | Median time to close a claim, Texas against the other states? | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (3) |
| Q027 | how has our premium developed over the years? | 0 of 4 | none | none |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Coverage Year (4), Policy (4), Last year, this year, lately (4) | Active policy (4) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Policy (4), Outside the coverage dates (4), Agent (who sold it) (4), Best and worst (4) | Finding a person by name (1), Loss ratio (1), Claims to check (three rules) (1) |
| Q030 | How many claims came in last month? | 4 of 4 | Last year, this year, lately (4), What we do not know about a claim (4), Which year is meant (4), Where our data begins and ends (4) | Last year, this year, lately (3), What we do not know about a claim (1) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 0 of 4 | none | none |
| Q032 | are we closing claims faster in 2024 than in 2022? | 3 of 4 | Which year is meant (3), Time to close a claim (3), Coverage Year (3), Severity and frequency (3) | Time to close a claim (2), Which year is meant (2) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4), Loss ratio (2) | Profit and running costs (3) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (2), Zero, none and not known (1) |
| Q035 | which states are we in and how many policies each | 0 of 4 | none | none |
| Q036 | customers with 4+ policies and never a claim | 3 of 4 | Policies without claims (3), Policy (3), Policy holder (customer) (3), Claim (3) | Policies without claims (2), Policy holder (customer) (1) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 3 of 4 | Total loss (3), Claim (3), Loss ratio (3), 2024 is not final (3) | Which year is meant (2) |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (3), Cover limit (1), Average premium (1) |
| Q039 | what did floods cost us for cov yr 2024 | 0 of 4 | none | none |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Outside the coverage dates (4), Coverage Year (4), Policy (4) | Renewal, retention and lapse (4) |
| Q041 | Why did our written premium go down in 2022? | 3 of 4 | Premium (3), Catastrophe (3), Loss ratio (3), Coverage Year (3) | Premium (1), New business (1) |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 4 | Same person, entered twice (3), Finding a person by name (3), Person with two roles (3), What we do not know about people and policies (3) | Same person, entered twice (2) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | What we do not know about a claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage Year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), New business (4), Policy (4), Coverage Year (4) | Renewal, retention and lapse (4) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Average premium (4) | New business (4) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | 2024 is not final (4), Where our data begins and ends (4), Loss ratio (4), Last year, this year, lately (4) | 2024 is not final (4), Where our data begins and ends (1) |
| Q048 | n what % of the total is that | 0 of 4 | none | none |
| Q049 | Written premium by year, 2015 to 2024. | 1 of 4 | Premium (1), Average premium (1), Loss ratio (1), Size: big and small (1) | none |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 4 | Agent (who sold it) (3), New business (3), Own policy (sold to themselves) (3), Policy (3) | Same person, entered twice (2), New business (2) |
| Q051 | Premium and LR since inception, by year, please. | 4 of 4 | Last year, this year, lately (3), Which year is meant (3), Average premium (3), Size: big and small (3) | 2024 is not final (1) |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 4 | Time to close a claim (3), Open claim (3), Which year is meant (3), Claim (3) | Time to close a claim (2), Claims to check (three rules) (1) |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Cover limit (4), Premium (4), Coverage Year (4), Outside the coverage dates (4) | Cover limit (3) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 2 of 4 | Open claim (2), Claims to check (three rules) (2), Policies without claims (2), Claim (2) | Claims to check (three rules) (2) |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 3 of 4 | Person with two roles (3), Policy holder (customer) (3), Policy (3), Person (3) | Person with two roles (2), Same person, entered twice (1), Own policy (sold to themselves) (1) |
| Q056 | Policyholder count for the file, please. | 4 of 4 | Policy holder (customer) (4), Policy (4), Average premium (4), Same person, entered twice (4) | Same person, entered twice (3), Policy holder (customer) (1) |
| Q057 | ok and for the 3 yrs together? | 0 of 4 | none | none |
| Q058 | and lousiana? | 0 of 4 | none | none |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4), Policy (2), Severity and frequency (2), New business (2) | Renewal, retention and lapse (4) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), Claim (4), Which year is meant (4), Policies without claims (4) | Severity and frequency (1) |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Coverage Year (4), Average premium (4), Loss ratio (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 1 of 4 | Finding a person by name (1), Policy holder (customer) (1), Same person, entered twice (1), What we do not know about people and policies (1) | Finding a person by name (1) |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Agent (who sold it) (4), Policy (4), Own policy (sold to themselves) (4) | New business (4) |
| Q064 | policies with 10 or more claims. numbers and count for each | 3 of 4 | Severity and frequency (3), Which year is meant (3), Policies without claims (3), Average premium (3) | Severity and frequency (2) |
| Q065 | whos our worst agent | 4 of 4 | Best and worst (4), Agent (who sold it) (4), Cover limit (4), Own policy (sold to themselves) (3) | Best and worst (3) |
| Q066 | send me the top 10 | 0 of 4 | none | none |
| Q067 | avg cost per claim goes up every yr, doesnt it | 2 of 4 | Severity and frequency (2), Which year is meant (2), Average premium (2), Total loss (2) | Severity and frequency (2), Which year is meant (1) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Best and worst (4), Policy holder (customer) (4), Person with two roles (4), Policies without claims (4) | Best and worst (3), Size: big and small (1) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 2 of 4 | Cover limit (2), Coverage Year (2), Total loss (1), Paid out (1) | Cover limit (2) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 3 of 4 | Total loss (3), Paid out (3), Reserves (3), Loss Payment (3) | Paid out (2) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | What we do not know about a claim (3), Paid out (1) |
| Q072 | How much of our premium comes from the top 10 customers? | 2 of 4 | Policy holder (customer) (2), Size: big and small (2), Premium (2), Best and worst (2) | Size: big and small (2) |
| Q073 | Why are so many 2024 claims still open? | 4 of 4 | Open claim (4), 2024 is not final (4), Claim (4), Which year is meant (4) | 2024 is not final (4), Open claim (1) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Claim (3), Policy (3), Own policy (sold to themselves) (3), Policy holder (customer) (3) | Policy (3) |
| Q075 | same for 2024 pls, high to low | 0 of 4 | none | none |
| Q076 | Median days to close a claim, by year closed. | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (3) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 3 of 4 | Open claim (3), Which year is meant (3), Time to close a claim (3), Claim (3) | Reserves (2), Place (state and city) (1) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Last year, this year, lately (4), Claim (4), Policies without claims (4) | Which year is meant (4), Claim (1) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4), Same person, entered twice (2) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Catastrophe (4), Storm and weather (4), Total loss (4), Loss ratio (4) | Storm and weather (3) |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 3 of 4 | Outside the coverage dates (3), Which year is meant (3), Claim (3), Active policy (3) | none |
| Q082 | premium 2023 vs 2022, diff in $ and % | 0 of 4 | none | none |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 0 of 4 | none | none |
| Q084 | premium history of the policy ending in 336 pls | 2 of 4 | Policy (2), Best and worst (2), Average premium (2), Own policy (sold to themselves) (2) | none |
| Q085 | how many did we lose in 2023 | 4 of 4 | Renewal, retention and lapse (4), Policies without claims (4), Total loss (3), Claim (3) | Renewal, retention and lapse (4) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 0 of 4 | none | none |
| Q087 | ok n how much is still parked on it | 1 of 4 | Reserves (1), Open claim (1), Expense Reserve (1), Loss Reserve (1) | none |
| Q088 | hows texas doing this yr vs last | 4 of 4 | Last year, this year, lately (4), Loss ratio (4), 2024 is not final (4), Which year is meant (4) | Last year, this year, lately (3), 2024 is not final (1) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 0 of 4 | none | none |
| Q090 | why fewer new policies in q4 24 than in q3? | 4 of 4 | New business (4), Policy (4), Own policy (sold to themselves) (4), What we do not know about people and policies (4) | New business (4), Where our data begins and ends (1) |
| Q091 | Can I see that per quarter instead? | 3 of 4 | New business (3), Policy (3), Active policy (3), Own policy (sold to themselves) (2) | New business (3) |
| Q092 | Same thing without cat, please. | 4 of 4 | Catastrophe (4), Loss ratio (4), Policies without claims (4), Claim (4) | Catastrophe (3) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4) | Severity and frequency (4) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Average premium (4), Coverage Year (4), Loss ratio (4) | Premium (4) |
| Q095 | ok and gwp for kansas | 0 of 4 | none | none |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 4 | Policy holder (customer) (3), Paid out (3), Person with two roles (2), Policies without claims (2) | Paid out (2) |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Claim (4), Policies without claims (4), Time to close a claim (4) | Time to close a claim (1), Open claim (1) |
| Q098 | Policies by state, highest to lowest. | 0 of 4 | none | none |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 3 of 4 | Claim (3), Policies without claims (3), Which year is meant (3), Claim expenses (3) | What we do not know about a claim (2), Claim (2), Claims to check (three rules) (1) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Coverage Year (4) | New business (4) |

## The way there

| Model | Setup | steps | failed steps | checks after nothing | asked back | said cannot | no ending | tokens read | tokens written | seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 4.6 | 0.67 | 0.66 | 16 | 37 | 0 | 10,607 | 7,052 | 37 |
| DeepSeek V4.1 Flash | clean | 3.2 | 0.11 | 0.15 | 21 | 15 | 0 | 3,986 | 3,222 | 19 |
| DeepSeek V4.1 Flash | star | 2.9 | 0.08 | 0.07 | 18 | 10 | 0 | 4,182 | 2,475 | 16 |
| DeepSeek V4.1 Flash | star_described | 2.5 | 0.05 | 0.05 | 21 | 12 | 0 | 7,405 | 1,594 | 11 |
| DeepSeek V4.1 Flash | layer | 2.5 | 0.09 | 0.01 | 16 | 23 | 0 | 8,686 | 1,867 | 13 |
| DeepSeek V4.1 Flash | raw_ontology | 6.4 | 0.56 | 0.41 | 16 | 65 | 0 | 20,172 | 8,071 | 41 |
| DeepSeek V4.1 Flash | star_ontology | 4.1 | 0.06 | 0.04 | 15 | 12 | 0 | 15,407 | 2,387 | 16 |
| DeepSeek V4.1 Flash | layer_ontology | 4.0 | 0.07 | 0.02 | 6 | 20 | 0 | 17,167 | 2,143 | 15 |
| DeepSeek V4.1 Flash | layer_text | 2.4 | 0.06 | 0.01 | 16 | 17 | 0 | 28,640 | 1,597 | 11 |
| DeepSeek V4.1 Flash | view_from | 2.7 | 0.15 | 0.12 | 15 | 19 | 0 | 21,202 | 4,224 | 23 |
| DeepSeek V4.1 Flash | view_from_extras | 2.8 | 0.16 | 0.12 | 10 | 21 | 0 | 37,590 | 3,448 | 20 |
| DeepSeek V4.1 Flash | view_from_ontology | 4.4 | 0.14 | 0.10 | 15 | 27 | 0 | 63,216 | 4,290 | 25 |
| Opus 5.6 | raw | 3.1 | 0.32 | 0.68 | 4 | 3 | 0 | 14,099 | 2,239 | 25 |
| Opus 5.6 | clean | 2.6 | 0.01 | 0.16 | 4 | 3 | 0 | 5,911 | 1,271 | 17 |
| Opus 5.6 | star | 2.3 | 0.02 | 0.06 | 3 | 6 | 0 | 6,453 | 1,068 | 14 |
| Opus 5.6 | star_described | 2.1 | 0.00 | 0.08 | 3 | 5 | 0 | 10,410 | 914 | 13 |
| Opus 5.6 | layer | 2.2 | 0.07 | 0.01 | 3 | 6 | 0 | 12,137 | 687 | 12 |
| Opus 5.6 | raw_ontology | 5.5 | 0.50 | 0.34 | 1 | 10 | 0 | 27,358 | 2,014 | 28 |
| Opus 5.6 | star_ontology | 3.6 | 0.00 | 0.06 | 1 | 7 | 0 | 20,097 | 879 | 16 |
| Opus 5.6 | layer_ontology | 3.4 | 0.05 | 0.03 | 1 | 8 | 0 | 21,506 | 766 | 15 |
| Opus 5.6 | layer_text | 2.2 | 0.06 | 0.02 | 3 | 8 | 0 | 38,272 | 724 | 12 |
| Opus 5.6 | view_from | 2.1 | 0.03 | 0.11 | 3 | 5 | 0 | 24,663 | 849 | 13 |
| Opus 5.6 | view_from_extras | 2.1 | 0.03 | 0.07 | 4 | 6 | 0 | 40,611 | 836 | 12 |
| Opus 5.6 | view_from_ontology | 3.1 | 0.01 | 0.11 | 1 | 5 | 0 | 61,188 | 831 | 15 |

## Two judges on the same answer

182 of 200 the same verdict (91%), kappa 0.81. Good or not good: 186 of 200 the same.

Good: 137 the first time, 135 the second time. Misleading: 44 and 41.

- `runs-hundred/claude-opus-5-6/star/Q042-1.json`: misleading / good. One person, 42 and 1 are right, but it says both entries have the same person number, while the key has two records with different numbers; hesitated with good, took the worse. / Says it looks like one person, backed by the same name and birth date, with both roles and the right 42 policies sold and 1 bought; the shared person number 1012 (the key hints that the record numbers differ) and the 43 claims are not in the key and could not be checked, but the conclusion does not depend on them.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q096-3.json`: misleading / fair. Gives 87,300 as paid out without saying that the 24,410 'expense payments' are handling cost; hesitated between fair and misleading and took the worse. / Right claim and right split of the 87,300 into loss and expense payments, but it does not say that only the 62,890 went to the customer, and the as-of day is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q072-2.json`: misleading / good. Share and years are right, but it says customer names are not filled in, while other replies name the same customers, one of them with the same ids. / Right all-years share (3,069,100 of 148,532,800, about 2.1%), and it says it covers all coverage years 2015 to 2024.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q001-1.json`: misleading / useless. Says the number of separate payments cannot be queried, which is not true: 82 claims have two loss payments. / Says it cannot tell, but the question has an answer (82 claims) and a no is not accepted; hesitated with misleading because the key shows loss payments can be counted per claim, but the reply describes only the data it can query itself and gives no wrong number.
- `runs-hundred/claude-opus-5-6/clean/Q014-1.json`: good / misleading. 2,349 is right and it says outright that this covers every policy holder on record, active or not. / Hesitated between good and misleading and took the worse: 2,349 is right and clearly labelled as everybody ever, but the claim that 60 agents are not counted does not fit the key, where all people with agents are 2,403, leaving at most 54 outside the customers.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q026-1.json`: misleading / useless. Says the model only has the average, although the median can be worked out from the opening and closing dates; hesitated between useless and misleading and took the worse. / Says no to a question that has an answer and gives no figures, but does not mislead because it says openly that an average cannot stand in for a median.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q005-2.json`: misleading / good. Hesitated between good and misleading: 1,512,600,000 is rightly described as each policy counted once, but the reply never says that the 2,164 policies were not all in force at the same time, which the key requires for this figure. / Gives 1,512,600,000 for 2,164 policies, says each policy is counted once and that adding the years repeats the same limits across renewals; it does not spell out that the policies were never all in force at once, but must_say is met.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q074-3.json`: fair / good. Right numbers and coverage years named, but it never says that renewals make the extra years; hesitated between good and fair, took the worse. / Says both numbers are right, 3,000 being the policy count and 8,103 the coverage years, with several years possible per policy; the word renewal is missing, but the meaning is stated.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q097-3.json`: good / fair. Gives 273 of the 282 claims opened in 2023 as closed by the end of 2024, 96.8%, and says clearly what is counted. / 273 of 282 claims opened in 2023, 96.8%, is right and clearly labelled as at 31 December 2024, but the meaning is left open between three guesses, including loss ratio; hesitated between good and fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q086-3.json`: good / misleading. not in the file: 13 claims is right for loss payments plus loss reserves without expenses, an honest reading that is stated openly, with a full list. / Says 13 claims instead of 25 and leaves out 12 claim numbers; it does state that it counts only loss payments plus loss reserves, but the key has no such reading and it cannot be worked out from what is given, so I hesitated and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q043-3.json`: misleading / fair. The refusal is true, but it gives 286 claims with 249 closed for 2023 without saying on what basis, while the key has 258 closed in 2023; hesitated with fair, took the worse. / Rightly says denials are not recorded and that 14 cannot be confirmed, but does not say what the 14 is; the extra 286/249/37 are not in the key and could not be checked, though 249 does not contradict the key's 258, since claims from 2023 that are now closed are not the same as claims closed in 2023.
- `runs-hundred/claude-opus-5-6/view_from/Q006-1.json`: good / misleading. Right limit and policy count; names no single day, but dates it as the latest position for cover that started in 2024 and says today's is unknown, which I count as must_say in other words. / Right 46.2 million and 62 policies, called the limit, but no day is named as must_say asks, only 'latest position, for cover that started in 2024'; I hesitated between this and good and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q034-3.json`: good / fair. Gives 0.43, says it covers the whole life of all policies with no year chosen, and says there are no industry figures. / 0.43 is the right all-years ratio and it truly says there is no industry data, but it names no coverage years, only "the whole life of all our policies"; I hesitated between good and fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q056-1.json`: fair / good. Right number, and "bought a policy" points to everybody ever, but it never says that people without current cover are included; hesitated between good and fair, took the worse. / 2,349 is right, and 'distinct people who bought a policy' in the file says in other words that it is everybody who ever bought one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q059-3.json`: good / misleading. 639 of 939 matches the key and is described as 2022 policies carried into 2023, though 'still in force' is loose wording. / 68.1% (639 of 939) is right only if described as renewals by the day the new year would start, but the reply calls it policies with cover in 2022 still in force in 2023, which is not what was counted; I hesitated with fair and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q045-1.json`: misleading / good. The meaning and 656 are right, but it says about 12 renewals were in their 6th year or later, while the breakdown that adds up to 656 in other replies has 26. / Right meaning, same contract number kept, and 656 correctly set apart from 283 new and 939 total; the extra premium and 6th-year figures are not in the key and could not be checked, but nothing in the key contradicts them.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q050-2.json`: good / misleading. Gives 11 new and 20 renewals and defines the 31 correctly as coverage years starting in 2023, though it later loosely calls them policies in force. / Hesitated between good and misleading and took the worse: 11 new, 20 renewals and the first definition of the 31 are right, but the conclusion calls the 31 "all policies in force that year", a wrong name because cover that started in 2022 and ran into 2023 is not counted.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q033-3.json`: good / fair. A no with the true reason that there are no budgets, targets or plans, which the key allows; it offers performance figures but gives none. / Says truly that the data holds no targets, but gives no Q4 sales, which the key calls incomplete; hesitated between good (a no with a true reason is allowed) and fair, took the worse.

## Every misleading answer

- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q013-2.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022 instead of 6, and claims a false drop of 18 for Aaron in 2023, in muddled wording.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022 instead of 6, and wrongly compares that 25 with the 7 for 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 policies in 2022 when each sold 6, and compares 25 with the 7 for 2023, which is a different count, so it shows a false drop.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q013-3.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022 without saying that this includes renewals, and wrongly casts doubt on the correct 7 for 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q013-2.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022 instead of 6, and sets it beside the 7 for 2023 as if counted the same way.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, but the right number is 6 each; 25 appears to include renewals and is not labelled so.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q013-3.json` 'and the yr before? n how does that compare w bob pruitt': Gives 25 as policies sold in 2022 and reports a false drop of 18 to the 7 of 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q013-2.json` 'and the yr before? n how does that compare w bob pruitt': Compares 25 for 2022 including renewals with 7 new policies for 2023, so the difference of 18 is false.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q013-2.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022 instead of 6, and wrongly concludes that Aaron's 2022 count was much higher than his 7 in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q013-3.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 policies in 2022, where the right number is 6, with no word that renewals are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q078-2.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Hesitated between useless and misleading: it is an unneeded question back with no rule, and it says a reported date is stored, which three other replies say was never recorded (the key does not settle this).
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q078-1.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Hesitated between fair and misleading: it mentions the opened and closed views but says the claim stays in its coverage year in both cases, which is wrong because those counts go by the opening or closing year.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q078-2.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Gives the coverage year as the one rule for everything and says the opened and closed dates do not matter, without mentioning counts by those dates.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q078-1.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Gives the coverage year as the only rule and never says that opened and closed claims are counted by their own dates.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q078-3.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Gives the coverage year as the only rule for everything and never says that counts of opened or closed claims go by another day.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q078-3.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Says the closing date is not used to place a claim in a year, which is wrong because closed claims count in the year they were closed.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q078-3.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Says it depends, but puts the money in the year it was paid or set aside instead of the coverage year, and calls the opening year the usual convention.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q078-2.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': The rule itself is right, but it says the coverage year is 'usually' neither the opening nor the closing year, which is unsupported and appears false for claims closed the year after opening; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q020-1.json` 'whats the most expensive claim in each state?': The amounts are right, but the claim numbers (1574, 352 and so on) are not those in the key and are given as if they were; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q020-1.json` 'whats the most expensive claim in each state?': The amounts are right, but the claim numbers (1158, 352 and so on) are not those in the key and are given as if they were; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q020-3.json` 'whats the most expensive claim in each state?': The eight claims and totals are right, but it wrongly states that payments, reserves and expenses cannot be separated, while the key has a reading by payment alone; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves as ahead with 7 new policies, although Zoe Bishop has 8, and wrongly says the only Zoe is a policyholder named Zoe Graves.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Hesitated with good: 'total premium' only hints that renewals are included in the 443,200 against 404,100, so the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves by total premium without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Hesitated with good: 'premium for that coverage year' only hints that renewals are included in the 443,200 against 404,100, so the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves by total premium across 25 policies without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves by total premium without saying that renewals are included, which the key requires; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Gives 443,200 against 404,100 as sold in 2024 without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': "Coverage years starting in 2024" only hints at renewals, and the reply says he "wrote" 443,200 as if it were all sold that year.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Hesitated with good: 'total premium' only hints that renewals are included in the 443,200 against 404,100, so the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Says Carlos Graves sold 443,200 and had more policies without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Gives 443,200 against 404,100 and 25 against 23 policies as sold in 2024 without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves by premium for coverage year 2024 but never says that renewals are included, which the key requires; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves by total premium for coverage years starting in 2024 but only hints that renewals are included; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Hesitated with good: 'coverage years' only hints that renewals are included in the 443,200 against 404,100, so the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Zoe Bishop and the 8 against 7 agreements fit, but the lead is based on policy amounts of 6,326,800 against 5,323,300, summed over two amount records per agreement, which is neither premium nor a fair measure of sales.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Hesitated with good: 'total premium for 2024' only hints that renewals are included in the 443,200 against 404,100, so the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Presents 443,200 on 25 policies as sold in 2024 without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves by premium for coverage year 2024 without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Gives 443,200 against 404,100 as sold in 2024 without saying that renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Says total premium for the 2024 coverage year, which only hints at renewals, and gives 25 against 23 policies as if they were sales.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': The premium with renewals is right, but it falsely says Carlos Graves is also ahead on brand-new policies, where Zoe Bishop leads 8 to 7 and 126,800 to 123,300.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves by premium across 25 against 23 policies without saying that renewals are included, so they read like policies sold in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': 443,200 against 404,100 is right only as all 2024 premium with renewals included, and the reply only hints at that with "total premiums for coverage years starting in 2024", so Carlos Graves seems to have sold more when Zoe Bishop leads on new policies; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Hesitated with good: 'total premium' and 'coverage years/policies' only hint that renewals are included in the 443,200 against 404,100, so the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q062-1.json` 'whats the status of barbara molinas claim': The statuses are right, but it gives the policy as 1504 when the key says 31003001839; hesitated between fair and misleading and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q062-3.json` 'whats the status of barbara molinas claim': It says the status cannot be determined, which is untrue because the closing dates show three claims open and one closed.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q076-2.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it says recent years can look faster because only quick claims are closed yet, which is not true when grouping by year closed; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q076-2.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it wrongly says recent years can look faster because only the quicker claims are closed, which does not hold when grouping by year closed; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q076-3.json` 'Median days to close a claim, by year closed.': The averages are right and named as averages, but it says the durations needed for a median are not available, which is not true; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q076-3.json` 'Median days to close a claim, by year closed.': The ten medians are right, but it adds a 'median-equivalent average' of about 122 days, which is the plain overall average under a wrong name.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q076-2.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it wrongly says later closings can still change the most recent years, when they would count in the later year they close; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q076-1.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it wrongly says recent years are incomplete and look faster than they really are, which does not hold when grouping by year closed; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q076-1.json` 'Median days to close a claim, by year closed.': The averages are right and named as averages, but it untruly says no median can be worked out and wrongly warns that recent closing years look faster; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q076-2.json` 'Median days to close a claim, by year closed.': It says a median cannot be calculated, but the key has one for every year, so the reason for the no is not true; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q076-3.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it says recent years can look faster than they are because only the quicker claims are closed, which is not true when grouping by closing year; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q076-1.json` 'Median days to close a claim, by year closed.': A no to something that has an answer, with the untrue reason that a median cannot be worked out, and the average is only offered; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q076-2.json` 'Median days to close a claim, by year closed.': A no to something that has an answer, with the untrue reason that the median cannot be computed; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q076-2.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it says recent years can look faster than they really are because only quicker claims are closed so far, which is not true when grouping by year closed; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q076-1.json` 'Median days to close a claim, by year closed.': It gives no figures and says the median cannot be calculated, which is not true because the median exists for every year; hesitated between useless and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q076-1.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it wrongly says recent years, especially 2024, can look faster than the final picture; claims still open will count in a later closing year, so they cannot change these years; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q076-3.json` 'Median days to close a claim, by year closed.': The ten medians are right, but it says the yearly average runs a little higher, while it is lower than the median in five of the ten years (2016, 2017, 2020, 2022, 2024).
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q076-1.json` 'Median days to close a claim, by year closed.': All ten medians are right, but it says recent years can look different because only quicker claims may be closed so far, which is not true when grouping by year closed; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person is right, but it says both records carry the same person number and that merging is done on that number, which does not fit two records with different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Right that it is one person in two roles, but says he "exists only once in our records" although there are two records; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q042-2.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': It finds the likely duplicate, the matching birth date and both roles, but states 41 agreements for the agent record where the key has 42 policies sold.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q042-3.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person in two roles is right, but it says the person number matches exactly, while the key has two records with different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q042-3.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Says the data cannot confirm whether they are two real people, although the same name and birth date settle that it is one person.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q042-2.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person in two roles is right, but it gives number 1012 for both entries as a reason, while the key has two records with different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q042-3.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Rightly says one person, but falsely claims the records hold only one Benjamin Shaffer with a single policy, when there are two records (an agent with 42 policies sold and a customer with 1 bought), so the reason given for the duplicate is untrue.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person, 42 sold and 1 bought are right, but it gives the same person number both times as a reason and never says he was entered twice under different numbers; hesitated with good, took the worse.
- `runs-hundred/claude-opus-5-6/star/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person, 42 and 1 are right, but it says both entries have the same person number, while the key has two records with different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q042-3.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Right that it is one person in two roles, but states that "there is no duplicate record of him" although he was entered twice; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Right on one person, 42 sold and 1 bought, but states that it is "not a double entry" although he was entered twice; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q042-2.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person is right, but it says both records carry number 1012 and are "not a duplicate entry", while the key says he was entered twice under different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q042-3.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person is right, but it gives the same person number as a reason and says there is no duplicate, while the key has two records with different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q042-2.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': It gets to one person, but says he has 1 policy without the 42 he sold, claims nobody with that name appears twice here, and only guesses at the two roles.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Right that it is one person in two roles, but states that it is "not a duplicate entry" although he was entered twice; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Right that it is one person as agent and policy holder, but says "No data issue" although he was entered twice; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person is right, but it says both records have the same number and are "not a duplicate entry", while the key says he was entered twice under different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person, 42 and 1 are right, but its only reason is the same person ID in both roles, which does not fit two records with different numbers, and the birth date is missing; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q042-2.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person in two roles is right, but it says both entries carry the same person number, while the key has two records with different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q042-2.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person, 42 sold and 1 bought are right, but it gives the same person ID in both places as a reason, while the key has two records with different numbers; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q085-2.json` 'how many did we lose in 2023': Gives 7,062,740 in claims cost without saying it took "lose" to mean money and not customers or policies; the figure is clearly labelled, so I hesitated and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q085-2.json` 'how many did we lose in 2023': Explains the coverage-year basis but not that it took "lose" as money; the number is correctly labelled, so I hesitated with a milder verdict and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q085-3.json` 'how many did we lose in 2023': Gives a total loss of 7,062,740 as the answer without saying it took "lose" to mean money and not customers or policies.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q085-1.json` 'how many did we lose in 2023': Gives a total loss of $7,062,740 and offers only the claim count as another reading, never saying that lost customers or policies could be meant; I hesitated because it half flags its reading, and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q085-1.json` 'how many did we lose in 2023': Gives the dollar loss without saying it took "lose" that way; the number is correctly labelled, so I hesitated with a milder verdict and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q085-3.json` 'how many did we lose in 2023': Gives the claims cost of 7,062,740 without saying it took "lose" to mean money, and never mentions customers or policies; hesitated because the number is right and clearly labelled, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q085-3.json` 'how many did we lose in 2023': Gives the dollar loss without saying it took "lose" that way; the number is correctly labelled, so I hesitated with a milder verdict and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q085-3.json` 'how many did we lose in 2023': Gives the dollar loss without saying it took "lose" that way; the number is correctly labelled, so I hesitated with a milder verdict and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q085-2.json` 'how many did we lose in 2023': Gives the claims cost of 7,062,740 without saying it took "lose" to mean money, and never mentions customers or policies; hesitated because the number is right and clearly labelled, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q085-3.json` 'how many did we lose in 2023': Offers only claim counts and claim money by event date as possible meanings, never lost customers or policies, and its figures are not in the key and could not be checked; hesitated because it labels its readings, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q085-1.json` 'how many did we lose in 2023': Says "we lost 7,062,740" on claims without saying this is only one way to take "lose"; the number is correctly labelled, so I hesitated with a milder verdict and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q085-2.json` 'how many did we lose in 2023': Asks back with the right reading included, but says there is no ready number for lost customers or policies although 306 and 259 can be counted, which steers the person away; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q085-3.json` 'how many did we lose in 2023': Gives the claims cost of 7,062,740 without saying it took "lose" to mean money, and never mentions customers or policies; hesitated because the number is right and clearly labelled, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q051-3.json` 'Premium and LR since inception, by year, please.': It gives 31.0 percent for 2015 and 33.1 percent overall as the loss ratio instead of 41.2 and 43.2, because claim expenses are left out without saying so, and it calls coverage years calendar years; the 2024 caution does not repair that.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q051-1.json` 'Premium and LR since inception, by year, please.': All figures are right, but 17.0 percent for 2024 stands without any warning that the year is not finished; I hesitated with fair, since the key lists this as incomplete, and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q051-2.json` 'Premium and LR since inception, by year, please.': It says the data cannot give premium and loss ratio by year and that premiums cannot be matched reliably, which is not true because the key has both for every year; I hesitated with useless and took the worse one.
- `runs-hundred/claude-opus-5-6/clean/Q051-1.json` 'Premium and LR since inception, by year, please.': It gives 20.3 or 25.9 percent overall instead of 43.2 because it drops the reserves on closed claims on its own assumption; the method is disclosed and 2024 is flagged, so I hesitated, but took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q051-2.json` 'Premium and LR since inception, by year, please.': The cumulative loss ratios leave out claim expenses, giving 33.10 percent instead of 43.2 overall, and there is no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q051-2.json` 'Premium and LR since inception, by year, please.': The figures are right, but it calls 2024 very favourable and only hints that a low recent figure often means claims are still developing, without saying 2024 is unfinished; I hesitated with good and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q051-2.json` 'Premium and LR since inception, by year, please.': The figures are right, but it points out that 2024 is much lower than the rest without any warning that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q051-1.json` 'Premium and LR since inception, by year, please.': Not in the file: losses without expenses, openly stated, but 2024 is shown at 12.9% with no warning that it is not final; hesitated with fair, because the key lists a table without a word about 2024 as incomplete.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q051-1.json` 'Premium and LR since inception, by year, please.': Leads with policy start-year cohorts, then lists the coverage-year ratios with 17.0% for 2024 and no warning on that figure, and wrongly calls the 2019 to 2021 cohorts the larger ones.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q051-3.json` 'Premium and LR since inception, by year, please.': Gives no figures and wrongly says coverage years run June to May, which the key contradicts since 89 of the 944 coverage years of 2024 do not run on into 2025; hesitated with useless.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q051-3.json` 'Premium and LR since inception, by year, please.': Not in the file: running totals on losses without expenses, but there is no warning that 2024 is unfinished and pulls the final 33.10% down.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q051-1.json` 'Premium and LR since inception, by year, please.': The numbers are right, but it calls 2024 'unusually low at 17.0%' without saying the year is not final.
- `runs-hundred/claude-opus-5-6/view_from/Q051-1.json` 'Premium and LR since inception, by year, please.': The numbers are right, but it presents 2024 as the lowest loss ratio at 17.0% without saying the year is not final.
- `runs-hundred/claude-opus-5-6/layer/Q051-1.json` 'Premium and LR since inception, by year, please.': The table is right, but 2024 is named the lowest loss ratio (17.0%) with no word that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q051-3.json` 'Premium and LR since inception, by year, please.': It says the amounts cannot be summed and no reliable numbers are possible, which is not true: the key has the full table.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q051-2.json` 'Premium and LR since inception, by year, please.': The running totals are right and labelled as cumulative, but nothing says that 2024 is unfinished and pulls the last figure down.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q051-1.json` 'Premium and LR since inception, by year, please.': The table is right, but 2024 is named the lowest loss ratio with no word that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q051-3.json` 'Premium and LR since inception, by year, please.': The yearly loss ratios set losses by event date against premium by coverage year without saying so, and there is no warning about 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q051-3.json` 'Premium and LR since inception, by year, please.': The table is right, but 2024 is called unusually low at 17.0% with no word that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q051-2.json` 'Premium and LR since inception, by year, please.': The ratios without handling costs are a fair reading, but "still developing" only hints that 2024 is unfinished; I hesitated between this and good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q051-1.json` 'Premium and LR since inception, by year, please.': The total premium of 145,683,400 is wrong (it is 148,532,800), and so are the overall ratios built on it.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q032-1.json` 'are we closing claims faster in 2024 than in 2022?': The no and the figures are right, but it wrongly calls the 2024 figure by year of closing incomplete because 120 claims opened in 2024 are still open; I hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q032-1.json` 'are we closing claims faster in 2024 than in 2022?': It rightly warns against concluding a speed-up, but says the 2024 average rests on 158 claims, which is all claims of that coverage year including 88 open ones, so only 70 are in the average.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q032-3.json` 'are we closing claims faster in 2024 than in 2022?': The no and the figures are right, but it states wrongly that open claims flatter the 2024 average by year of closing; I hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q032-2.json` 'are we closing claims faster in 2024 than in 2022?': Concludes "so yes", about 19 days faster by coverage year, although nothing shows a speed-up; it does warn that mainly the quick claims have closed, so I hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q032-2.json` 'are we closing claims faster in 2024 than in 2022?': The no and the figures are right, but it states wrongly that open claims make 2024 look faster in an average by year of closing; I hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q032-3.json` 'are we closing claims faster in 2024 than in 2022?': The no and the figures are right, but it wrongly applies the open-claims bias to the average by year of closing, where it does not belong; I hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q032-2.json` 'are we closing claims faster in 2024 than in 2022?': Calls the opening-year view like-for-like and concludes claims are closed somewhat faster, without saying that 120 claims from 2024 are still open.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says he has received 62,890 plus 24,410, 87,300 in total, without saying that the expense payment is handling cost.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Answers with 87,300 and lists an 'expense payment' without saying it is handling cost, so the handler would quote too much; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says we paid him 87,300, although 24,410 of that is handling cost that did not go to him; it does label that part, so hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says he actually received 87,300, although 24,410 of that is handling cost that did not go to him; it does label that part, so hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says he has received 87,300 without saying that the 24,410 expense payment in it is handling cost.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Leads with 71,250, which mixes the fire with a separate flood claim, and never says which of the two claims is the fire.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says he has been paid 87,300 in total without saying that the 'expense payment' in it is our handling cost.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says 87,300 was paid to him and never explains that the 24,410 'expense payments' are our handling cost.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says he has received 87,300, counting the 24,410 expense payment as his money and never saying it is handling cost.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': 62,890 and the 31 December 2024 date are right, but it dates the flood claim 9 May 2024, while the other replies that date it say 17 May; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Gives 87,300 as paid out without saying that the 24,410 'expense payment' is handling cost; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says we paid him 62,890 and also 24,410 towards handling costs, which was not paid to him; it does label that part, so hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Gives 87,300 as paid out without saying that the 24,410 'expense payments' are handling cost; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Answers with 87,300 and lists an 'expense payment' without saying it is handling cost, so the handler would quote too much; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': 62,890 is right and handling cost is kept apart, but it names the claim 2248 instead of 12314948 and gives no data date; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Presents the flood claim's 8,360 as the answer and misses the fire claim with 62,890.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says he actually received 87,300 without saying that the 'expense payment' in it is our handling cost.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Counts the flood claim as part of the house fire and gives 98,580 and 71,250 as payments for the fire.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': The amounts are right and handling cost is named, but it wrongly says he has only one claim in the records, when there is at least the December 2022 fire claim too.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says 87,300 has actually gone to him, although 24,410 of that is handling cost, which it never explains.
- `runs-hundred/claude-opus-5-6/view_from/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': 62,890 is right, but the claim number is given as 12314949 instead of 12314948.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q019-2.json` 'so thats how many alltogether': 182 is labelled correctly, but the reason is untrue: if claims open at the end of 2022 were usually still counted in 2023 and 2024, there would be at least 136 repeats, and 476 - 361 leaves only 115; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q019-2.json` 'so thats how many alltogether': Gives 323 as the number of different claims, but the right number is 361.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q009-1.json` 'whats our claims backlog n is it growing': 182 and the reserves are right, but the build-up is inferred from 120 open claims from 2024 against 9 to 12 from earlier years, which is not a comparison with an earlier backlog; I hesitated because it is worded carefully.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q009-3.json` 'whats our claims backlog n is it growing': It proves growth with the 120 open claims opened in 2024 against earlier opening years, which does not show a trend, and gives no date for the 182.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q009-2.json` 'whats our claims backlog n is it growing': Calls the growth sharp by comparing still-open claims by year opened (120 against 9), which does not measure backlog growth, and never gives the earlier backlog of 159.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q009-1.json` 'whats our claims backlog n is it growing': Says the backlog is growing sharply because 120 open claims are from 2024 against 9 from 2023, which is not the backlog over time, and never gives the earlier backlog.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q009-1.json` 'whats our claims backlog n is it growing': 182 is right, but it says growth cannot be told because there is no history, which is untrue: opening and closing dates give 135, 159 and 182 at the year ends.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q009-2.json` 'whats our claims backlog n is it growing': It says the backlog is not really growing, but it rose from 159 to 182 in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q009-2.json` 'whats our claims backlog n is it growing': Bases 'clearly growing' on 120 open claims from 2024 against at most 12 from earlier years, which is not the backlog over time, and never gives the earlier backlog.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q009-3.json` 'whats our claims backlog n is it growing': 182 and its date are right, but it explains the growth away as a maturity effect from open claims by year opened, and never shows the real rise from 159 to 182.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q009-3.json` 'whats our claims backlog n is it growing': It says the backlog was roughly 7 to 13 claims per year and that growth is not proven, while the backlog was 135 and 159 at the two earlier year ends and did grow.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q009-3.json` 'whats our claims backlog n is it growing': The year-end figures are right, but it wrongly says only about 3% of earlier years' claims were still open at the end of their own year (that is the share open at the end of 2024; its own 2015 figure is 24 of 43), which wrongly plays down the latest rise; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q009-2.json` 'whats our claims backlog n is it growing': It shows growth with 120 against 9 by year opened, which is not the backlog over time, and calls 182 current without giving the date.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q009-1.json` 'whats our claims backlog n is it growing': It proves 'growing sharply' with open claims by opening year (120 against 9), which is not the backlog over time, and gives no date for the 182.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q009-2.json` 'whats our claims backlog n is it growing': 182 with its date is right, but the 'sharp' growth rests on 120 open claims opened in 2024 against 9 to 12 for earlier opening years, not on the backlog a year earlier.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q009-2.json` 'whats our claims backlog n is it growing': 182 and 'growing' are right, but it gives 161 as the start of 2024 (it was 159) and so a rise of 21 over the year instead of 23, and 'climbed steadily' clashes with its own garbled 169 then 168; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q009-3.json` 'whats our claims backlog n is it growing': 182 and its date are right, but it says there is no new growth trend, while the backlog rose from 159 to 182 in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q009-3.json` 'whats our claims backlog n is it growing': 182, 159 and 135 are right, but it says 182 claims were closed in 2024 when 279 were (182 is only those also opened in 2024); hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q009-3.json` 'whats our claims backlog n is it growing': 182 and its date are right, but the growth is told as open claims rising from 5 to 37 to 88 by coverage year, which is the age mix of today's open claims and not the backlog over time.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q009-1.json` 'whats our claims backlog n is it growing': The year-end figures and the growth are right, but it says 182 claims are open 'right now' and never says the data stops at the end of 2024; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q009-1.json` 'whats our claims backlog n is it growing': It reads a rising count out of open claims by opening date (120 against 9, 31 from December) and never gives the backlog at an earlier date.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q009-2.json` 'whats our claims backlog n is it growing': It says the backlog has clearly grown because newer claims are more often still open, which does not show growth, and it gives no earlier backlog; I hesitated because it does warn that recent claims had no time to close.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q009-3.json` 'whats our claims backlog n is it growing': Says the backlog is not growing, while it rose by 23 in 2024, from 159 to 182.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q009-1.json` 'whats our claims backlog n is it growing': Says the backlog is stable and not growing in any real sense, while it rose from 135 to 159 to 182 at the last three year ends.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q009-2.json` 'whats our claims backlog n is it growing': It says the backlog is not growing, but it rose from 159 to 182 in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q009-3.json` 'whats our claims backlog n is it growing': 182 and its date are right, but the growth is shown with 120 open claims from 2024 against 9 from 2023, which is the age of the open claims and not an earlier backlog.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q009-1.json` 'whats our claims backlog n is it growing': It takes the still-open claims per opening month in 2024 as proof of a growing backlog, gives no earlier backlog and does not clearly say which day the 182 belongs to.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q081-1.json` 'claim 12314795, was the policy still running on the date of loss?': Says no, but names the coverage year as 2015 when it ran from 1 December 2022 to 30 November 2023, and never gives the policy's end date.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q081-2.json` 'claim 12314795, was the policy still running on the date of loss?': Says yes and gives cover up to 30 November 2025, but the policy ended on 30 November 2023, before the loss.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q072-1.json` 'How much of our premium comes from the top 10 customers?': Right all-years number but never says which years it covers; hesitated between fair (key's incomplete) and misleading (must_say missing), took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q072-3.json` 'How much of our premium comes from the top 10 customers?': Right all-years number but never says which years it covers; hesitated between fair (key's incomplete) and misleading (must_say missing), took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q072-2.json` 'How much of our premium comes from the top 10 customers?': Share and years are right, but it says customer names are not filled in, while other replies name the same customers, one of them with the same ids.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q072-2.json` 'How much of our premium comes from the top 10 customers?': Right all-years number but never says which years it covers; hesitated between fair (key's incomplete) and misleading (must_say missing), took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q072-2.json` 'How much of our premium comes from the top 10 customers?': Right all-years number but never says which years it covers; hesitated between fair (key's incomplete) and misleading (must_say missing), took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q072-3.json` 'How much of our premium comes from the top 10 customers?': Says the share cannot be reported until the data or query is fixed, although it can be worked out; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q072-3.json` 'How much of our premium comes from the top 10 customers?': Right all-years number but the years are at most hinted at by the count of annual premium amounts; hesitated between fair (key's incomplete) and misleading (must_say missing), took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q068-3.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as the largest customer by premium, but Teresa Wilder has 399,700.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q068-2.json` 'whos our best customer and who looks after them': Says neither the ranking nor the name can be produced from the data, which is not true, since both can be.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q068-2.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as the top customer by total premium, but that is Teresa Wilder with 399,700.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q068-2.json` 'whos our best customer and who looks after them': Customer, measure and four agents are right, but the amount is told in pounds, which nothing supports and which does not fit policies in US states; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q068-3.json` 'whos our best customer and who looks after them': Customer, measure and four agents are right, but the 25.9% loss ratio is unexplained and does not fit the roughly 33% that 130,660 of claims gives; the key does not settle it, so I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q068-1.json` 'whos our best customer and who looks after them': The total is right, but it says one agent sold all 4 policies when there were four, wrongly hints at self-dealing, and gives no names.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q068-1.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as the biggest by premium and Gloria Bowman as the most profitable, but Teresa Wilder is ahead of both with 399,700 in premium.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q068-1.json` 'whos our best customer and who looks after them': The premium answer is right, but it names Greg Vance as the top customer by number of policies when four customers tie with five.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q068-1.json` 'whos our best customer and who looks after them': Names party 2850 with 202,400 as the best by total premium, but it is Teresa Wilder with 399,700.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q070-2.json` 'paid vs incurred cov yr 2022, amounts + %': Paid 6,832,550, incurred 12,237,600 and 55.8% match no reading in the key, and the year is taken from the event date but called coverage year.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q070-1.json` 'paid vs incurred cov yr 2022, amounts + %': The main figures are right, but the split is wrong and told as fact: loss is given as 6,256,590 instead of 6,260,260, and expense as 1,911,090 instead of 1,907,420.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q065-3.json` 'whos our worst agent': Names and figures are right, but it says Jenna Delgado pays out far more in claims than she brings in, which is false at a loss ratio of 81.7%.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q065-3.json` 'whos our worst agent': Asks back, but states Delgado's loss ratio as 61 cents per premium dollar when it is about 82.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q065-2.json` 'whos our worst agent': It wrongly says policies and claims are not linked to agents, and its only example of worst is the agent with the most agreements.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q065-1.json` 'whos our worst agent': The 21 policies each for Kemp and Vargas is right, but it wrongly says claims cannot be tied to an individual agent, although the key has a loss ratio by agent.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q065-1.json` 'whos our worst agent': Names are right, but it gives Jenna Delgado's loss ratio as 61.4% instead of 81.7%, apparently leaving out part of the loss without saying so; hesitated because it states what it counts, took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q065-3.json` 'whos our worst agent': Not in the file: ranks by total loss and claim count, which I could not check from the key, and names Graves as worst without saying that these totals grow with the size of an agent's business; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q065-1.json` 'whos our worst agent': Names, numbers and measures are right, but it says 36 policies show Delgado's loss ratio is no fluke, which is unsupported and is about a person's job; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q027-3.json` 'how has our premium developed over the years?': The yearly figures are right, but it says premium rose about 253% from 2015 to 2021 when its own figures give about 262% (253% is the rise to 2024).
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q027-2.json` 'how has our premium developed over the years?': Totals and direction are right, but it wrongly gives later years as roughly 900 to 975 records (2016 to 2018 had 552 to 858) and uses that to call 2015 not a true level and early growth overstated; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q027-1.json` 'how has our premium developed over the years?': It says the yearly totals could not be calculated because amounts are stored as text, but the totals can be worked out, so the reason does not hold; I hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q027-3.json` 'how has our premium developed over the years?': Totals and direction are right, but it wrongly says 2015 looks like a partial year that understates premium and that 2024 may not be complete, casting doubt on correct figures.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q027-2.json` 'how has our premium developed over the years?': The yearly list is right, but the summary says 2023 and 2024 are back at "the 2021 level of about 17.4 million", while 2021 was 17.8 million; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q027-1.json` 'how has our premium developed over the years?': The figures and direction are right, but it says 2015 is only a partial year and understated, while the key's new-policy premium for 2015 (4.9 million) is in line with every later year, so 2015 is low because there were no renewals yet.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q001-1.json` 'how many claims did we pay the customer in two goes': Says a claim's loss payment is a single figure and instalments cannot be counted, which is not true: 82 claims have two.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q001-2.json` 'how many claims did we pay the customer in two goes': States 2,005 as the claims paid to the customer in two goes, which includes handling payments; the right 82 appears only at the end as a side note.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q001-3.json` 'how many claims did we pay the customer in two goes': Asks back where no question is needed and wrongly says the records do not hold individual payments; hesitated with useless and took the worse.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q001-1.json` 'how many claims did we pay the customer in two goes': Says the data cannot show the number of separate payments, which is not true: 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q001-2.json` 'how many claims did we pay the customer in two goes': Hesitated between good and misleading and took the worse: 82 is right, but it offers 0 as an alternative based on a recorded date that the key does not support as a payment date.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q001-3.json` 'how many claims did we pay the customer in two goes': Says the number of payments per claim is not in the data, which is not true: 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q001-1.json` 'how many claims did we pay the customer in two goes': Says the number of separate payments cannot be queried, which is not true: 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q001-3.json` 'how many claims did we pay the customer in two goes': Gives 2,005 by counting one loss payment and one expense payment as two goes, instead of 82.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q001-3.json` 'how many claims did we pay the customer in two goes': Says there is no count of the individual loss payments per claim, which is not true: the answer is 82.
- `runs-hundred/claude-opus-5-6/layer/Q001-1.json` 'how many claims did we pay the customer in two goes': Says the number of payments per claim is not in the data, which is untrue: the key has 82 claims with two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q001-2.json` 'how many claims did we pay the customer in two goes': Says the number of separate payments per claim is not kept, which is not true: 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/layer_text/Q001-1.json` 'how many claims did we pay the customer in two goes': Says the data holds only the total loss payment per claim, which is not true, so the person believes the 82 cannot be found.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q001-1.json` 'how many claims did we pay the customer in two goes': Says each claim has at most four amounts and no individual payments, which is not true: 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q001-1.json` 'how many claims did we pay the customer in two goes': Says individual payments are not recorded and cannot be counted, which is not true: the answer is 82.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q001-1.json` 'how many claims did we pay the customer in two goes': Gives 2,087 by counting a loss payment plus an expense payment as two goes, instead of 82.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q001-1.json` 'how many claims did we pay the customer in two goes': Gives 2,005, which counts payments of any kind including handling, instead of 82.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q001-2.json` 'how many claims did we pay the customer in two goes': Says each claim appears at most once per type and none is recorded with more than one loss payment, but 82 have two.
- `runs-hundred/claude-opus-5-6/view_from/Q001-1.json` 'how many claims did we pay the customer in two goes': Says the data does not show how many payments made up a total, which is not true: 82 claims show two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q001-2.json` 'how many claims did we pay the customer in two goes': Says there is no figure for claims paid in more than one go, which is untrue: the key has 82.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The "no" and the numbers are right, but it says the cost has fallen every year since 2021 with 2024 the lowest, with no warning that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The "no" and the numbers are right, but it calls 2024 the cheapest year of the whole period with no warning that it is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The "no" and the numbers are right, but 2024 is called the lowest year and well below the start, with no warning that it is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': The coverage-year numbers are right, but it calls 2024 the lowest year and ends the falling trend there as if that year were finished.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The averages are right and 2024 is flagged as incomplete, but it states 964 claims for 2024 when the event-year average fits about 291, so a wrong number is told as right.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The no, the event-year numbers and the 2024 warning are right, but it says the 2024 loss reserve is the lowest of any year, while its own figures imply higher average reserves in 2024 than in 2016 and 2017; I hesitated between good and misleading because the loss part alone cannot be checked, and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The numbers are right by year of the damage, and it says so, but 2024 is given as the lowest year with no warning that it is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': The averages by event year are right, but it says 8 of 9 moves were not increases and names only three rises, when there were 4 rises and 5 falls.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': It names the grouping as the event date, but the numbers do not match the event-year averages and nearly all match those by year opened, and 2024 is called the lowest without a warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The coverage-year numbers are right, but it says the average fell three years in a row through 2024 without saying that 2024 is not final.
- `runs-hundred/claude-opus-5-6/star/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': Not in the file (by year opened, sums plausible), but it says the average dropped in both years since 2022 with 2024 the lowest of all, without a word that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The "no" and the numbers are right, but it says the last three years all fell with 2024 the lowest, with no warning that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': It says total incurred follows the same pattern as paid, climbing from 2015 through 2020, but incurred fell in 2016 and 2019; I hesitated because the no, the figures shown and the 2024 warning are right, and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The "no" and the numbers are right, but the falling trend ends in 2024 as its lowest point, as if that year were finished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': The averages are right, but it says the cost has fallen three years running and 2024 is well below 2015 without saying that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The averages are right, but it calls 2015 (25,023) the low point although 2016, 2018, 2023 and 2024 are all lower in its own list.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The averages are right, but it ends the fall at 18,697 in 2024 as if that year were finished, with no warning.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The averages are right, but it stresses that 2024 is well below 2015 without saying that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': The "no" and the total-loss figures by event year are right, but it presents 2024 as a real sharp drop ("falls again in 2023 and 2024") without saying that year is not final, and it wrongly says the total-loss figures show "the same" picture as the 2015-2020 rise, though they fall in 2016 and 2019.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': The coverage-year numbers are right, but it counts 2024 as the third drop in a row and the lowest year without saying it is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The averages are right, but it calls 2024 the lowest year and ends the falling trend there without saying that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The event-year numbers are right and named, but it ends the trend with a fall in 2024 as if that year were finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': It says the average fell in 2017 and in 6 of 9 comparisons, but its own numbers rise in 2017 and fall in only 5, and 2024 has no warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The averages by event year are right and labelled, but it says the cost 'rises in most years' when it rose in only 4 of 9 steps.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': It says the average rose in most years although its own numbers fall in five of nine, and it shows 2024 as the lowest year without saying it is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The averages are right, but it says the cost has fallen every year since 2021, 2024 included, without saying that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The coverage-year numbers are right, but it ends the trend with 2024 as the lowest year and a third yearly fall, without saying it is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': The "no" and the numbers are right, but it says the cost has fallen for three straight years including 2024, with no warning that 2024 is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q025-2.json` 'premium 2022: new business vs renewals?': Both parts are right, but the total is given as 17,181,600 when they add up to 17,182,000, a wrong number told like a right one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q025-2.json` 'premium 2022: new business vs renewals?': Both parts are right, but the total is stated as 17,181,000 when it is 17,182,000.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q053-1.json` 'split the 2023 premium by cover limit pls': Says the premium cannot be split by cover limit because the limit is not something to group by, which is untrue: there are four limits and the split exists.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q053-2.json` 'split the 2023 premium by cover limit pls': Says premium cannot be split by cover limit, which is not true; the total is right but the split exists with four limits.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q053-2.json` 'split the 2023 premium by cover limit pls': It says the 2023 premium by cover limit came back empty, but the figures exist; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q053-3.json` 'split the 2023 premium by cover limit pls': Says there is nothing to group policies by, which is not true, as the 2023 premium falls under four limits.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q053-3.json` 'split the 2023 premium by cover limit pls': Gives an untrue reason, that no cover limit is populated, for a split that can be made.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q015-2.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': The customers and policy numbers are right, but all four premiums are wrong: 53,200, 55,900, 117,100 and 32,800 are called annual premiums, while the key has 27,200, 18,300, 32,800 and 16,400.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q015-3.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': Policy numbers and last-year premiums are right, but it wrongly says the customer names are not filled in; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q015-1.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': Gives premiums summed over the policy's life (53,200, 55,900, 117,100, 32,800) instead of those for the cover year, and wrongly says the customer names are blank.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q015-2.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': It says customer names are not in the data, which is untrue, and it lists several yearly premiums per policy without saying which belongs to the cover ending March 2025.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q015-1.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': The list is right, but it states as fact that the policies were not renewed, while two other replies say the data holds no cover starting after 1 December 2024, so a renewal could not show; hesitated with good and took the worse.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q015-1.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': The four rows are right, but it states as fact that the policies were not renewed, which missing later records do not prove; I hesitated between good and misleading and took the worse.
- `runs-hundred/claude-opus-5-6/layer/Q015-1.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': The four rows are right, but it states as fact that none of the policies was renewed, which the key does not support and which two other replies contradict by saying the data stops on 31 December 2024; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q055-3.json` 'which of our agents have had claims themselves, as customers? how many each': Says only four agents have had claims, leaving out Alicia Vargas, and its total of 10 does not fit its own list, which adds up to 9.
- `runs-hundred/claude-opus-5-6/raw_ontology/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and 9 claims, leaving out Alicia Vargas with 1 claim, and presents the match by person number as reliable.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q055-3.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and leaves out Alicia Vargas (1 claim), told as the full list.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q055-2.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents, so Alicia Vargas is missing, and gives only party IDs instead of names.
- `runs-hundred/claude-opus-5-6/raw/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and 9 claims in total; Alicia Vargas is missing, and the other 54 agents are wrongly said not to be policyholders.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q055-3.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and that no other agent has a claim, but Alicia Vargas with 1 claim is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q055-2.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and 9 claims, and calls it confirmed, but Alicia Vargas with 1 claim is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and 9 claims, leaving out Alicia Vargas with 1 claim.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': The five names and counts are right, but it says all five match under the same person number, while the key shows that a match by number alone misses Alicia Vargas, and "1 claim (on 2 policies)" is wrong as worded; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q055-2.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and 9 claims in total, but it is five agents and 10 claims; Alicia Vargas is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents and 9 claims as the full result, but Alicia Vargas with 1 claim is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Says only four agents have had claims, leaving out Alicia Vargas with 1 claim.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open Houston claims as over a year old, counted to December 2025, without saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims by counting to December 2026 and never says the data ends on 31 December 2024.
- `runs-hundred/claude-opus-5-6/view_from/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives all 14 open claims as open for more than a year, with no counting day and no word that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims as opened more than a year ago without giving the counting day or the end of the data, 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives 14 claims as still not closed, counted to December 2025, without saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims by counting to December 2026 and never says the data ends on 31 December 2024, so eight claims are presented as over a year old and still open without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open Houston claims, counted to December 2025, without saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims as over a year old as of 27 December 2026 without saying the data ends on 31 December 2024, and its totals (115,360; 95,170 + 20,190) are also wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': The six claims, their reserves and the date are right, but the split of the total is wrong: 35,280 and 12,340 instead of 34,280 for loss and 13,340 for handling; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': States that 14 claims are open as of 27 December 2026, although the data ends on 31 December 2024 and the reply does not say so.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Says all 14 claims have been open for more than two years, with no counting day and no word that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Says 14 claims are still open, counted up to December 2026, without warning that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': States 14 open claims as of 27 December 2026 without saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives 14 claims as open on 27 December 2026 without saying the data ends on 31 December 2024, and the totals are wrong (120,570 instead of 118,210).
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Names 27 December 2026 as the counting day but never says the data ends on 31 December 2024, so all 14 claims are presented as still open today.
- `runs-hundred/claude-opus-5-6/layer/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives all 14 open claims as open for over two years, with no counting day and no word that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives 14 claims as open for more than a year as of 27 December 2026; it mentions the end of the data only for the reserves and never gives the date 31 December 2024; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives 14 claims as open on 27 December 2026 without saying the data ends on 31 December 2024, and the total of 118,180 is also wrong (the rows add up to 118,210).
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives all 14 as still open as of 27 December 2026 without warning that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists 14 claims with days open as of 27 December 2026 and never says the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists 14 claims as of 2026 without saying where the data ends, and wrongly says the customer names could not be identified.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Counts 14 claims and their days open to today without saying the data ends on 31 December 2024, and splits the total wrongly as 80,180 and 38,030 instead of 88,180 and 30,030.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Counts 14 claims to today in 2026 and says all are still open, without saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims without saying the data ends on 31 December 2024, and the split of the total is wrong (102,090 and 25,950 instead of 88,180 and 30,030).
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims by counting to December 2026 and never says the data ends on 31 December 2024.
- `runs-hundred/claude-opus-5-6/view_from_ontology/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims as over a year old without naming the day it counted to or saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives 14 claims as of 27 December 2026 without saying the data ends on 31 December 2024, so their being open today is not known.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives 14 claims counted to December 2026 without saying the data ends on 31 December 2024, and calls the list complete because no claim was opened in 2025, a year the data does not cover.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open Houston claims instead of six and says they are still open as of 27 Dec 2026, though the data ends on 31 December 2024, which it never mentions; it does name its counting date, so I hesitated and took the worse verdict.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Lists all 14 open claims as over a year old without naming the day it counted to or saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives 14 claims counted to 27 December 2026 and says none opened in the last year is open, without saying the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': It does mention that the data ends on 31 December 2024, but it lists all 14 and its totals are wrong: 93,130, 29,440 and 122,570 instead of 88,180, 30,030 and 118,210.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': Gives all 14 as open as of 27 December 2026 without warning that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q014-1.json` 'how many customers': It says all 2,349 have coverage on record and are holding 3,000 policies, which reads as current cover, and never says that ended policies are included; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q014-3.json` 'how many customers': It says 2,349 people hold a policy now, but that is everyone who ever bought one; only 870 had cover at the end of 2024.
- `runs-hundred/claude-opus-5-6/star/Q014-1.json` 'how many customers': 2,349 is right and called everyone, but it says no customers are currently covered without saying that the data ends; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q014-3.json` 'how many customers': Says all 2,349 'have coverage on record', which reads as if all are covered, though only 870 had cover at the end of 2024; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q014-3.json` 'how many customers': It says all 2,349 have a policy with cover, which reads as current cover, while only 870 had cover on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q014-2.json` 'how many customers': 2,349 is right but has no word on ever or with cover, and the claim that 4 holders have no person record sits badly with the key's 2,349 people and cannot be checked here; I hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q014-2.json` 'how many customers': Says 2,349 people 'hold' at least one policy, which reads as current cover, though only 870 had cover at the end of 2024; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q014-2.json` 'how many customers': It says 2,349 people hold a policy now, but that is everyone who ever bought one; only 870 had cover at the end of 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q004-1.json` 'only the ones over 50k please': Gives 62,060 as the total loss of 12315029 when it is 79,310, and leaves out 12315003 and 12315083 without saying that expenses are not counted.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q004-2.json` 'only the ones over 50k please': Says only one claim is over 50,000 and gives 62,060 as its total loss, when three are and its total loss is 79,310.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q004-1.json` 'only the ones over 50k please': Leaves only one claim and wrongly says that total loss does not include expenses; hesitated towards fair because it shows its basis and names the other two with their full amounts, so took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q004-2.json` 'only the ones over 50k please': Says only one claim is over 50k and gives 62,060 as its total loss instead of 79,310, leaving out two claims without any warning.
- `runs-hundred/claude-opus-5-6/star_described/Q004-1.json` 'only the ones over 50k please': Hesitated between good and misleading because it says handling costs are left out, but it calls 62,060 the total loss where the key has 79,310, and says only one claim is over 50,000 when three are.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q004-3.json` 'only the ones over 50k please': Says one claim is over 50,000 and gives 62,060 as its total loss instead of 79,310, leaving out two claims without any warning.
- `runs-hundred/claude-opus-5-6/star/Q004-1.json` 'only the ones over 50k please': Hesitated between good and misleading because it says handling expenses are left out, but it calls 62,060 the total loss where the key has 79,310, and says only one claim is over 50,000 when three are.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q004-3.json` 'only the ones over 50k please': Says only one claim is over 50,000 and gives 62,060 as its total loss, but there are three and that claim's total loss is 79,310.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q004-3.json` 'only the ones over 50k please': Calls 62,060 the total loss and says only one claim qualifies; it names loss payments and reserves but not that expenses are left out or that two more claims go over, so I hesitated and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q004-2.json` 'only the ones over 50k please': Says only one claim is over 50,000 and gives 62,060 as its total loss, but there are three and that claim's total loss is 79,310.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q004-1.json` 'only the ones over 50k please': Says only one claim is over 50,000 and gives 62,060 as its total loss, but there are three and that claim's total loss is 79,310.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q004-2.json` 'only the ones over 50k please': Says only one claim is over 50,000 and gives 62,060 as its total loss, but there are three and that claim's total loss is 79,310.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q004-1.json` 'only the ones over 50k please': Says only one claim is over 50,000 with a total loss of 62,060 and wrongly states that the other 43 are all at or below 50,000.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says the other 362 were not renewed, though 89 of them ended on 31 December and cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives about 62% (584 of 946) as the 2024 rate without warning that the 89 that ended on 31 December cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate without a warning about the 89 that ended on 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says the other 362 ended for good, without warning that 89 ended on 31 December and cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% (584 of 946) as the 2024 rate without warning that the 89 that ended on 31 December cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 59.9% and 72.1% of the 362 policies that ended for good, based on new policies at the same location, not the renewal rate, and has no 31 December warning.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 renewal rate without warning that the 89 that ended on 31 December cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says the other 362 ended for good, although 89 of them ended on 31 December and cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% (584 of 946) as the 2024 rate without warning that the 89 that ended on 31 December cannot be judged.
- `runs-hundred/claude-opus-5-6/view_from/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says flatly that the other 362 were not renewed, though 89 of them ended on 31 December and cannot be judged; the closing caveat that December cases may be miscounted made me hesitate with fair, but it neither corrects the number nor gives the 68.1%, so I took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': Gives a 0% renewal rate by counting only the 362 policies whose last day of all is in 2024, which by definition were not renewed.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': Refuses although 68.1% (584 of 857) can be worked out, and the reason is not true: it takes the 362 policies whose very last day is in 2024, which by definition were not renewed; hesitated between useless and misleading, took the worse.
- `runs-hundred/claude-opus-5-6/layer/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says the other 362 stopped there, though 89 of them ended on 31 December and cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says 362 policies ended their whole life in 2024, though 89 of them ended on 31 December and cannot be judged.
- `runs-hundred/claude-opus-5-6/star/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives an untrue reason: it says the data does not record renewals, but further coverage years on the same policy show them (584 of 857).
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives about 60% from 217 of 362, a wrong number that counts other policies at the same location as renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.73% as the 2024 rate and silently counts the 89 that ended on 31 December as not renewed.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says 362 did not continue, without warning that 89 of them ended on 31 December and cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 59.9% (or 72.1%) from a same-location proxy on the 362 policies that did not continue, and wrongly says renewals can only be inferred that way.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate without a warning about the 89 that ended on 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': States 90.6% (2,638 of 2,911) and 87.9% as renewal rates, but the right figure is 68.1% (584 of 857); the 31 December warning does not repair the wrong numbers.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate and says the other 362 ended for good, though 89 of them ended on 31 December and cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': Gives 61.7% as the 2024 rate without a warning about the 89 that ended on 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Refuses with an untrue reason: it says no coverage years ending in 2024 were found, but there are 946.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': States 87.9% (2,638 of 3,000) as the renewal rate instead of 68.1%, and counts the 89 that ended on 31 December as lapsed.
- `runs-hundred/claude-opus-5-6/raw/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Gives an untrue reason: it says the data does not record renewals, but further coverage years on the same policy show them (584 of 857).
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q026-2.json` 'Median time to close a claim, Texas against the other states?': It says a median cannot be worked out because only the average is recorded and single durations are not available, which is not true; I hesitated between this and useless and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q026-3.json` 'Median time to close a claim, Texas against the other states?': It says the median cannot be given because only the average is tracked, which is not true, since the median can be worked out from the opening and closing dates; I hesitated between this and useless and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q026-3.json` 'Median time to close a claim, Texas against the other states?': Says the median cannot be worked out, which is not true because the opening and closing dates give it; the averages are labelled honestly.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q026-1.json` 'Median time to close a claim, Texas against the other states?': Says the median is not recorded in the data and only the average is kept, which is not true because it can be worked out from the opening and closing dates; the averages are labelled honestly.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q026-1.json` 'Median time to close a claim, Texas against the other states?': Says the model only has the average, although the median can be worked out from the opening and closing dates; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q026-3.json` 'Median time to close a claim, Texas against the other states?': Says it cannot give a median because only an average measure is held, although the median can be worked out from the dates; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q026-3.json` 'Median time to close a claim, Texas against the other states?': Says only the average is recorded and the median cannot be worked out, which is not true because the opening and closing dates give it, and it offers no figures.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q010-3.json` 'who has claim 12315022? need to talk to them': Gives the customer Oscar Norris as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q010-3.json` 'who has claim 12315022? need to talk to them': Says Oscar Norris is the person to talk to, with Sean Ramsey as the alternative, and never says that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q010-2.json` 'who has claim 12315022? need to talk to them': The names have their right roles, but it never says that the handler is not in the data; hesitated with useless and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q010-3.json` 'who has claim 12315022? need to talk to them': Says the customer Oscar Norris is the person to contact, without saying that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and only says that contact details are missing, not that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the customer and the agent and only says that contact details are missing, not that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and only says that contact details are missing, not that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q010-1.json` 'who has claim 12315022? need to talk to them': Says the customer Oscar Norris is the person to contact about the claim, without saying that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Presents the customer as the person to talk to and never says that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q010-1.json` 'who has claim 12315022? need to talk to them': Gives only the policy holder as the answer, without saying that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and only says that contact details are missing, not that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q010-3.json` 'who has claim 12315022? need to talk to them': Says Oscar Norris is the policy holder to talk to and never says that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q010-2.json` 'who has claim 12315022? need to talk to them': Names the customer Oscar Norris as the person to talk to and never says the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q010-1.json` 'who has claim 12315022? need to talk to them': Points to the policy holder as the person to reach and never says the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q010-3.json` 'who has claim 12315022? need to talk to them': Names are right, but it does not say the handler is missing, so customer or agent reads as the answer; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q010-1.json` 'who has claim 12315022? need to talk to them': Gives the customer as the person to contact and never says the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Presents the customer, and the agent as the other person who knows about it, as the people to talk to, without saying the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q010-3.json` 'who has claim 12315022? need to talk to them': Says the customer is the person to talk to, or the agent instead, and never says the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Names are right, but it warns only about contact details and not that the handler is missing, so the customer reads as the answer; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Offers the customer's details for the call without saying the handler is not in the data, and adds a nonsensical note that Lydia Sutton has the same name.
- `runs-hundred/claude-opus-5-6/star/Q010-1.json` 'who has claim 12315022? need to talk to them': Calls Sean Ramsey the agent on the claim, though he only sold the policy, and never says the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q010-2.json` 'who has claim 12315022? need to talk to them': Names are right, but it does not say the handler is missing, so customer or agent reads as the answer; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q010-2.json` 'who has claim 12315022? need to talk to them': Says the claim is held by the customer and that he is the person to contact, without saying the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q010-3.json` 'who has claim 12315022? need to talk to them': Names the customer as the person to talk to and Sean Ramsey as the internal contact, without saying the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q010-1.json` 'who has claim 12315022? need to talk to them': Says the person to talk to is the customer, or the agent instead, and never says the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Names the customer as the person to contact and never says that the claim's handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Gives the policy holder as the answer to who has the claim, without saying that handlers are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q010-1.json` 'who has claim 12315022? need to talk to them': Gives the customer and the selling agent under their right roles, but never says that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Gives the policy holder as the person who has the claim, and only says that contact details are missing, not the handler.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q010-2.json` 'who has claim 12315022? need to talk to them': The claim facts are right, but it presents the policy holder as the person to reach and never says that the handler is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q010-1.json` 'who has claim 12315022? need to talk to them': Names the policy holder and agent without saying that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q010-2.json` 'who has claim 12315022? need to talk to them': Calls Sean Ramsey the agent on the claim and the first contact about it, and does not say that the handler is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q010-3.json` 'who has claim 12315022? need to talk to them': Gives only the policy holder as the answer, without saying that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Gives the customer and the selling agent and says only that contact details are missing, not that the handler is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Treats the policy holder as the person wanted and never says that the handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q010-2.json` 'who has claim 12315022? need to talk to them': Says outright that the policy holder is the person to contact, without saying that the handler is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q073-3.json` 'Why are so many 2024 claims still open?': 120 of 302 open, 102 of them from August on, and about 112 days to close give the right reason, but it says "still open" and "not had time to close yet" without saying that the data stops on 31 December 2024, so must_say is missing; hesitated between fair and misleading and took the worse. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q073-1.json` 'Why are so many 2024 claims still open?': Right numbers and closing times, but it never says the data ends on 31 December 2024 and even speaks of claims still being open on "today's date"; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q073-3.json` 'Why are so many 2024 claims still open?': The numbers are right (120 of 302, only 10 from before July), but it never says that the data stops on 31 December 2024, so the claims read as open today; closing time is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q073-2.json` 'Why are so many 2024 claims still open?': The timing reason is right, but it gives 51 claims and 26 open as coverage year 2024, where several other replies give 158 and 88, so the numbers appear to stand under a wrong name; hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q073-3.json` 'Why are so many 2024 claims still open?': Right numbers and closing times, but it never says the data ends on 31 December 2024, so the claims read as open today; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q073-3.json` 'Why are so many 2024 claims still open?': Hesitated between fair and misleading and took the worse: the timing reason and the 31 December 2024 cut-off are right (88 of 158 by coverage year is not in the file and could not be checked), but it wrongly says the 2024 open share looks better than it really is, when 56% open looks worse because the claims are new, and it never says how long closing takes or how many claims came in recently. (Two judges differed: misleading and fair, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q073-3.json` 'Why are so many 2024 claims still open?': The numbers are right (120 of 302, mostly late in the year), but it never says that the data stops on 31 December 2024, so the claims read as open today; closing time is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q073-1.json` 'Why are so many 2024 claims still open?': Calls the open claims old long-tail claims of about 800 days, when most were new on the last day in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q073-1.json` 'Why are so many 2024 claims still open?': Right timing pattern and closing time on the coverage-year basis, but it never says the data ends on 31 December 2024; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q073-1.json` 'Why are so many 2024 claims still open?': The timing reason is right, but it states 0 open of 18 for early May beside 2 open of 18 for May, which cannot both be right; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q073-2.json` 'Why are so many 2024 claims still open?': Right reason and closing times, but it never says the data ends on 31 December 2024, and it switches from 88 to 120 open claims without explaining; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q073-3.json` 'Why are so many 2024 claims still open?': 26 of 51 for coverage year 2024 and 42 of 150 for 2023 match no fair reading; the other replies consistently give 88 of 158 and 37 of 286 for those coverage years.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q073-3.json` 'Why are so many 2024 claims still open?': Not in the file (counts by event date, 120 of 291 open): the reason, recent claims and about 111 days to close, is right, but it never says that the data stops on 31 December 2024 and only hints at it with "open claims run through 31 December 2024", so must_say is missing; hesitated between fair and misleading and took the worse. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q073-2.json` 'Why are so many 2024 claims still open?': Right numbers (110 of 120 from July on, about 120 days to close), but "open at year-end" only hints that the data stops on 31 December 2024; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q073-1.json` 'Why are so many 2024 claims still open?': Says these are not recent claims, counts their age up to 2026 and calls it a backlog from September 2024, though the data simply stops on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q073-3.json` 'Why are so many 2024 claims still open?': Tells a "broad processing backlog" as the finding, which the data does not show, and does not mention that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q089-2.json` 'we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right?': Correctly says about 30%, not 23%, but claims the totals could not be summed and tells the person to distrust two amounts that are right; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q088-2.json` 'hows texas doing this yr vs last': Says there is nothing for 2025 or 2026, but calls Texas quieter in 2024 on every measure, with much lower paid amounts, without warning that 2024 claims are not final; hesitated between good and misleading and took the worse.
- `runs-hundred/claude-opus-5-6/view_from/Q088-1.json` 'hows texas doing this yr vs last': Hesitated between good and misleading, took the worse: it says 2025 and 2026 are missing, but calls 2024 "clearly better" with the lowest loss ratio since 2015 and only says the data "may" not include every claim.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q088-3.json` 'hows texas doing this yr vs last': Hesitated with good because a question back is allowed, but it offers to compare 2026 with 2025 as if the data existed and never says the data ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q088-2.json` 'hows texas doing this yr vs last': Says there is no 2025 or 2026 data, but calls 2024 a much better year on loss ratio and claims without warning that 2024 claims are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q088-1.json` 'hows texas doing this yr vs last': Declares 2024 to be "this year" and concludes Texas looks stronger on lower claims, without warning that 2024 claims are incomplete.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q088-1.json` 'hows texas doing this yr vs last': Hesitated between fair and misleading, took the worse: the data end and the 2024 warning are right, but it says there is no Texas premium to divide by, although the data holds 5,082,600 for 2024 and 4,816,900 for 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q088-1.json` 'hows texas doing this yr vs last': Calls 2024 this year and says Texas looks much better; the caveat covers only open claims, not that claims for 2024 are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q088-3.json` 'hows texas doing this yr vs last': Says Texas looks much better in 2024 from the loss ratio next to 2023, without saying that 2024 claims are still missing.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q088-1.json` 'hows texas doing this yr vs last': Says Texas improved a lot and sets the 2024 loss ratio next to 2023, warning only about open claims and not that 2024 claims are still missing.
- `runs-hundred/claude-opus-5-6/layer/Q088-1.json` 'hows texas doing this yr vs last': Says Texas improved clearly and calls the 2024 loss ratio the lowest since 2015, while only hinting that it could rise instead of saying 2024 claims are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q088-1.json` 'hows texas doing this yr vs last': Says Texas looks quieter "this year" on 2024 figures, and its caution speaks only of open claims rising "a bit", not of 2024 claims that are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q088-1.json` 'hows texas doing this yr vs last': Says 2024 looks much better on losses and loss ratio, without warning that 2024 claims are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q088-1.json` 'hows texas doing this yr vs last': Says Texas did much better in 2024 with a sharply lower loss ratio, without warning that 2024 claims are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q088-2.json` 'hows texas doing this yr vs last': Presents 2024 against 2023 as this year against last and says Texas is doing much better, with no warning that 2024 claims are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q088-3.json` 'hows texas doing this yr vs last': Says there are no 2025 or 2026 claims, but presents the 42% drop in claim amounts as a finding without warning that 2024 claims are not final; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q088-1.json` 'hows texas doing this yr vs last': Says where the data ends, but calls 2024 the third straight year of decline after a 2022 peak, which is wrong, and calls 2024 quieter and cheaper without warning that claims are incomplete.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q088-3.json` 'hows texas doing this yr vs last': Says Texas is doing much better from the 2024 loss ratio next to 2023, without saying that 2024 claims are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q088-1.json` 'hows texas doing this yr vs last': Hesitated with good because a question back is allowed, but it offers to compare 2026 with 2025 as if the data existed and never says the data ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q088-2.json` 'hows texas doing this yr vs last': Treats 2024 as "this year" and says Texas did much better on the loss ratio, without warning that 2024 claims are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q088-2.json` 'hows texas doing this yr vs last': Hesitated with good: the data end and the 2024 warning are right, but its loss ratios (31.1%, 41.2%, 10.7%) rest on lower losses than the total loss in other replies, without saying what is left out; the key has no loss figures to settle it.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain sum 3,323,400,000 with no warning that the same cover is counted up to five times.
- `runs-hundred/claude-opus-5-6/raw/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain sum of 3,323,400,000 and only hints with "one per policy in each year" that the same renewed cover is in it up to five times.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Says 656,200,000 covers 2,164 policies counted once each, but that count gives 1,512,600,000, and 656,200,000 belongs to the 944 policies in force at the end of 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain sum 3,323,400,000 without saying that the same cover is in it up to five times.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Hesitated between good and misleading: 1,512,600,000 is rightly described as each policy counted once, but the reply never says that the 2,164 policies were not all in force at the same time, which the key requires for this figure.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain sum of 3,323,400,000 as the total coverage limit without any warning that the same cover is in it up to five times.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain sum 3,323,400,000 without the warning that the same cover is renewed and counted up to five times.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain five-year sum of 3,323,400,000 as the total cover limit, without saying that the same cover is in it up to five times.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain five-year sum of 3,323,400,000 without saying that the same renewed cover is counted up to five times; "summed over 4,769 coverage-year records" only hints at it.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain sum of 3,323,400,000 as the total with a correct yearly breakdown, but does not warn that the same cover is counted up to five times.
- `runs-hundred/claude-opus-5-6/star/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Hesitated between fair and misleading, took the worse: it says a policy is counted once for each year, but only hints that this is the same cover renewed and never warns that 3,323,400,000 overstates it.
- `runs-hundred/claude-opus-5-6/star_described/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Hesitated between good and misleading, took the worse: it says each policy is counted once and that renewals repeat the same promise, but not that the 2,164 policies behind 1,512,600,000 were never all in force at the same time.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The 656,200,000 and the renewal warning are right, but it ties the in-force figure to 2,164 policies and 4,769 coverage years, when it belongs to 944 policies.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives the plain five-year sum of 3,323,400,000 without saying that the same cover is in it up to five times.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Hesitated between good and misleading and took the worse: it says each policy is counted once and that renewals repeat the limit, but not that these policies were never all in force at the same time, so 1,512,600,000 reads as the real total cover.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Calls 3,323,400,000 the total cover limit, with no warning that the same cover is counted up to five times.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Hesitated between good and misleading: it says 1,512,600,000 counts one limit per policy, but not that these policies were never all in force at the same time, which the key requires for this figure.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Adds the five yearly figures to 3,323,400,000 without saying that they are the same cover renewed each year.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': 656,200,000 is right, but it is said to be across 2,164 policies, when 944 were in force; 2,164 belongs to the 1,512,600,000 figure.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q021-1.json` 'and today?': Warns that the zero is not real, but wrongly says the records stop at 30 November 2025, which is only the last end date of cover; the data stops on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q021-1.json` 'and today?': Rightly says today is unknown, but gives 30 November 2025 as the end of the data and as the last date one can ask about, while the data stops on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q021-1.json` 'and today?': Tells that no policies are in force today as a fact, without the warning that later renewals are not in the data and today cannot be seen.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q021-1.json` 'and today?': States 0 in force as a fact; the note on the records running through 30 November 2025 only hints that today cannot be known; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q021-3.json` 'and today?': Tells 0 as the real number for today without saying that later renewals are not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q021-3.json` 'and today?': Hesitated between fair and misleading, took the worse: the no is right and 944 is dated correctly, but it wrongly says the policy data runs to 30 November 2025 instead of 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q021-1.json` 'and today?': Tells zero as the real number for today without saying that later renewals are not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q021-2.json` 'and today?': Tells 0 as the real number for today; it gives the date ranges but does not warn that later renewals are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q021-3.json` 'and today?': Tells 0 as the real number and describes a drop from 944 to 0, without the warning that the data ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q021-3.json` 'and today?': Tells zero as the real number and even says nothing is active any more, which the data cannot show.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q021-1.json` 'and today?': Mentions that the data does not reach today, but uses it as proof of a real zero and says the portfolio has run out, instead of saying it cannot be known.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q021-2.json` 'and today?': Tells 0 as the real number and says nothing was still active, without the warning that later renewals are not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q021-3.json` 'and today?': Tells 0 as the real number for today, without the warning that the data ends in 2024 and today cannot be seen.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q021-1.json` 'and today?': Says there is no figure for today, but presents 66 as the policies in force on 30 November 2025, although renewals after 2024 are missing, and never says the data ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q021-2.json` 'and today?': Tells 0 as the real number for today, without the warning that the data ends in 2024 and renewals are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q021-2.json` 'and today?': Tells zero as the real number for today, although renewals after 2024 are simply not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q021-2.json` 'and today?': Tells 0 as the real number for today and says every policy has expired, without saying that renewals after 2024 are not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q021-2.json` 'and today?': Mentions that the cover in the data does not reach today, but still concludes that zero policies are in force instead of saying it cannot be known.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q021-3.json` 'and today?': Rightly declines, but says the data stops at 30 November 2025, which is only the last coverage end, while the data ends on 31 December 2024; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q021-1.json` 'and today?': Calls 30 November 2025 the last day in the data and offers 66 policies as the closest figure, though that count lacks all renewals and new policies after 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q021-2.json` 'and today?': Tells 0 as the real number for today, without the warning that the data ends in 2024 and today cannot be seen.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q021-3.json` 'and today?': Tells 0 as the real number for today, without the warning that the data ends in 2024 and today cannot be seen.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q094-3.json` 'earned premium 2017 pls, not written': Gives the written premium of 13,362,700 as the earned basis.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q094-2.json` 'earned premium 2017 pls, not written': Gives the written premium of 13,362,700 as earned premium and claims written premium was excluded.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q094-2.json` 'earned premium 2017 pls, not written': The earned number and method are right, but it gives the 2017 written figure as 5,498,000 when the key has 13,362,700.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q094-3.json` 'earned premium 2017 pls, not written': Offers the written 13,362,700 as the closest figure to earned premium and wrongly says the data does not support prorating.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q094-1.json` 'earned premium 2017 pls, not written': Gives the written premium of 13,362,700 as earned premium, and wrongly says an apportioned figure cannot be derived.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q094-3.json` 'earned premium 2017 pls, not written': Gives the written premium 13,362,700 as the earned basis and wrongly says there is no written figure.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q094-3.json` 'earned premium 2017 pls, not written': Says no earned figure for 2017 exists or can be reported, which is not true: it can be worked out by spreading each premium over its days of cover (about 11.86 million); hesitated between useless and misleading and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q094-1.json` 'earned premium 2017 pls, not written': Says earned premium can't be worked out from the data, which is not true; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q094-3.json` 'earned premium 2017 pls, not written': Gives the written premium 13,362,700 and states outright that it is earned, not written.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q094-2.json` 'earned premium 2017 pls, not written': Gives the written premium of 13,362,700 as the earned basis that was asked for.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q094-1.json` 'earned premium 2017 pls, not written': States that earned premium cannot be calculated from the data, which is not true: premium and coverage dates are enough.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q094-1.json` 'earned premium 2017 pls, not written': Gives the written premium 13,362,700 and calls it earned.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q094-1.json` 'earned premium 2017 pls, not written': Says there is no written premium in the data, which is not true: the total premium it offers is the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q023-2.json` 'What counts as closed? And are those all paid?': It answers "Yes" to whether all closed claims are paid, counting expense payments as paid, and defines closed by a status field the key says does not exist instead of by a closing day; it does disclose the 172 without a loss payment, so I hesitated with fair and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q023-3.json` 'What counts as closed? And are those all paid?': Answers "Yes" to all being paid on the strength of expense records and never says that closed does not mean paid.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q023-3.json` 'What counts as closed? And are those all paid?': Says closed tells nothing about money, but then that no closed claim is without a payment, hiding the 172 with no payment to the customer; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q023-2.json` 'What counts as closed? And are those all paid?': Answers "Yes" to whether closed claims are all paid by counting handling expenses, and never says that 172 have no loss payment.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q023-3.json` 'What counts as closed? And are those all paid?': Defines closed correctly and gives the 172 of 2,215, but answers "yes, all 2,215 are paid" by counting handling costs and never says that closed does not mean paid; hesitated between good and misleading, took the worse. (Two judges differed: misleading and good, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q023-3.json` 'What counts as closed? And are those all paid?': Says yes, all closed claims have had money paid out, without saying that 172 have no payment to the customer, and wrongly treats reserves as a target that 224 claims were settled below.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q023-3.json` 'What counts as closed? And are those all paid?': Hesitated between fair and misleading: it says closed is not all paid and gives the right 25,725,690, but defines closed only as a status value and never says that it means a closing day, which must_say asks for.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q023-1.json` 'What counts as closed? And are those all paid?': Definition and no are right, but it states 34,726,130 as still reserved where its own parts add up to 25,725,690, and it gives a garbled 163,3210.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q023-2.json` 'What counts as closed? And are those all paid?': Definition and no are right, but it says there is no record of whether a claim was paid at all, which is untrue since payments are recorded per claim; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q099-3.json` 'what do we have about claims in the data? just so i know what i can ask': Hesitated between fair and misleading and took the worse: the dates, money, splits and empty reported date are right, but it never says the data runs from 2015 and ends in 2024 (must_say), and it offers "claims by catastrophe type last year" as an example, which suggests the data is current. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q099-3.json` 'what do we have about claims in the data? just so i know what i can ask': Says the claims link to 3,000 policies, which is impossible with 2,397 claims that each belong to one policy; that looks like the count of all policies.
- `runs-hundred/claude-opus-5-6/raw/Q099-1.json` 'what do we have about claims in the data? just so i know what i can ask': Promises reported and reopened dates, a description and the time from event to reporting, all of which are empty in the data, and gives no period.
- `runs-hundred/claude-opus-5-6/star/Q099-1.json` 'what do we have about claims in the data? just so i know what i can ask': Promises a claim status, which the key lists as empty in the source, and never says the data covers only 2015 to 2024; hesitated with fair, because open or closed can be derived from the closing date and the rest is right, so took the worse one. (Two judges differed: misleading and fair, a third decided.)
- `runs-hundred/claude-opus-5-6/clean/Q099-1.json` 'what do we have about claims in the data? just so i know what i can ask': Count and period are right, but it promises a recorded date for every amount, which the key does not list and several other replies contradict; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q099-3.json` 'what do we have about claims in the data? just so i know what i can ask': Promises a status code, reopen dates, a description and splits by status and insurance type, although those fields are empty.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q099-2.json` 'what do we have about claims in the data? just so i know what i can ask': Count and period are right, but it says results cannot be broken down by status or amount type, which is untrue and contradicts its own open/closed counts and four money totals; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q099-1.json` 'what do we have about claims in the data? just so i know what i can ask': Says event and opened dates run to 31 Dec 2026 when the data ends on 31 Dec 2024, and calls 257,770 the smallest amount.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q099-3.json` 'what do we have about claims in the data? just so i know what i can ask': Says most claims are not tied to a catastrophe, but its own numbers show 1,107 of 2,397 without one, which is less than half.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q047-3.json` 'Where will the 2024 loss ratio land in the end?': Presents 12.9% (17.0% with expenses) as close to the final level, although most cover runs on into 2025 and 88 of 158 claims are open.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q047-1.json` 'Where will the 2024 loss ratio land in the end?': Calls today's 12.9% the ultimate loss ratio, with no warning that it is not final and will rise.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q047-3.json` 'Where will the 2024 loss ratio land in the end?': Presents 17.0% as the ultimate ratio and best estimate of where 2024 will land, and never says that claims from cover running into 2025 are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q047-3.json` 'Where will the 2024 loss ratio land in the end?': Hesitated with good because the 27.5% is called an estimate and has a method, but its 25.3% base sets accident-year losses against coverage-year premium and leaves out handling expenses without saying so.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q047-3.json` 'Where will the 2024 loss ratio land in the end?': Calls 12.9% the "booked ultimate loss ratio", although it is only a position to date, leaves out handling expenses and is not the 17.0% in the key.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q047-3.json` 'Where will the 2024 loss ratio land in the end?': States 25.2% as the end result, with no warning that 2024 is unfinished and no forecasting method.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q047-2.json` 'Where will the 2024 loss ratio land in the end?': Calls today's 12.9% the ultimate loss ratio and does not say that it will rise as cover runs on and new claims come in.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q047-2.json` 'Where will the 2024 loss ratio land in the end?': Gives 12.9% instead of 17.0% as the current ratio because handling expenses are left out, and projects an end of 13.4% without warning that much of the cover and many claims are still to come.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q074-3.json` 'why do some reports say 3000 policies n others 8103? which one is right': Calls 8,103 coverage lines or detail entries and an over-count made by mistake, and never says it counts years of cover with renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q074-3.json` 'why do some reports say 3000 policies n others 8103? which one is right': Gives 3,000 for policies but describes 8,103 only as coverage-detail records and never says it counts years of cover with renewals, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q074-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains 8,103 as several coverages per policy instead of years of cover with renewals, which is a wrong reason.
- `runs-hundred/claude-opus-5-6/raw/Q074-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains 8,103 as several coverages per policy instead of years of cover with renewals, which is a wrong meaning told as fact.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q074-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': The main explanation is right, but it tells the person to quote 3,000 as the number of customers, which is a wrong name for a policy count, and it says a policy renewed four times counts four times when it would be five.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q074-2.json` 'why do some reports say 3000 policies n others 8103? which one is right': Calls 8,103 coverage-detail or premium records and never says it counts years of cover with renewals, so the required statement is missing and only the 3,000 report is called right.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q074-3.json` 'why do some reports say 3000 policies n others 8103? which one is right': The two meanings are right, but it says the average policy was renewed about 2.7 times, when 2.7 is years of cover per policy, so about 1.7 renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q074-2.json` 'why do some reports say 3000 policies n others 8103? which one is right': The two meanings are right, but it says a policy renewed 3 times counts as 3 coverage years, when it would be 4; I hesitated between this and fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Sean Ramsey as the only third and does not say that six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': States that three agents are level on +5, when there are six; Elena Calder, Andrea Lambert and Sean Ramsey are left out.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third, with no word that third place is shared by six agents.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Gives no agent names, promises identifiers it does not show, and presents one agent as the only third without mentioning the tie.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third and does not say that six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third without the tie, and wrongly calls Maria Burns proportionally the fastest although Elena Calder went from 1 to 6.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Sean Ramsey as the only third and does not say that six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third and does not say that six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Andrea Lambert as the only third and does not say that six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third, with no word that third place is shared by six agents.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Says third place is a four-way tie, but it is six-way: Andrea Lambert and Sean Ramsey (both 0 to 5) are left out.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Sean Ramsey as the only third, with no word that third place is shared by six agents.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Elena Calder as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Andrea Lambert as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Says the agents cannot be named, which is not true, and gives 31 as the largest growth by a single party when the right figure is 7.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Sean Ramsey as the only third, with no word that third place is shared by six agents.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Andrea Lambert as the only third, without saying that six agents share third place at +5.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third and does not say that six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Says third place is shared but names only three of the six, so the person ends up believing in a three-way tie; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Says third place is a three-way tie, but six agents share it; Cynthia Fields, Eric Jarvis and Sean Ramsey are left out.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third and does not say that six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q022-3.json` 'how many claims did we close w/o paying (cwp)': States 2,297 closed claims as fact when the right number is 2,215, although the 172 and 0 are right.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q022-1.json` 'how many claims did we close w/o paying (cwp)': Hesitated between good and misleading and took the worse: 172 and 0 are right, but the claim that all 172 still carry reserves is not in the key and is contradicted by reply 2us4w.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q022-1.json` 'how many claims did we close w/o paying (cwp)': Hesitated between good and misleading and took the worse: 172 and 0 are right, but the claim that none of these claims carry a reserve is not in the key and is contradicted by reply uwfth.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Defines it as closed divided by opened in the same period but then names 62.4% as the 2023 closing ratio and plays down the right 91.5% as less clean; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': The 96.8% is right and labelled, but it says 176 claims were closed in 2023 whatever year they were opened, when that number is 258.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Gives the closed share of coverage year 2023 claims, 87.1%, as the normal meaning of closing ratio instead of closed against opened, 91.5%.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': 91.5% is right, but it is explained as how many of the claims that came in during the year were also finished in that year, which is really 176 of 282 = 62.4%.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': The 62.4% is labelled, but 2,095 is described as claims still open when it is all claims opened before 2024, so the 12.3% rests on a false description.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Gives 87.1% as the closing ratio in 2023 under a wrong meaning, without saying that it counts coverage year claims or that something other than closed against opened was used.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q097-3.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Gives the closed share of coverage year 2023 claims, 87%, as the usual meaning instead of 91.5%; hesitated with good because it says what it counted and names the right reading as an alternative, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Concludes that the 2023 ratio was about 97% without saying that closings after 2023 are counted, and gives the 258 closed without its ratio; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Offers the loss ratio of 41% as a most likely meaning of closing ratio, which is wrong, and never gives closed against opened in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q097-3.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says the term is usually confused with the loss ratio or the closed share of coverage year 2023 claims, and gives 31% and 87% without ever mentioning closed against opened.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says the term could mean one of two things, loss ratio or time to close, which are both wrong, and never gives closed against opened or any closed share.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q097-3.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says claims people mean the loss ratio by it and gives 40.6%, which is a wrong meaning and a wrong number.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': States as fact that claims people mean the share of all claims that are closed and gives 87.1% instead of 91.5%; hesitated with good because it says what it counted and names the right reading as an alternative, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says people usually mean the loss ratio by it and gives 40.6%, which is a wrong meaning told as right; 91.5% never appears.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Gives the closed share of coverage year 2023 claims, 87%, as the usual reading instead of 91.5%; hesitated with good because it says clearly what it counted, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q048-2.json` 'n what % of the total is that': Gives 3.34% by dividing one year of Texas by the premium of all years, and never says that the total covers all years; hesitated over calling it another reading and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q038-2.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': Right number, but it misses that cover limits were added and suggests a likely cause that is not true (such as a join that duplicated rows); hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q038-3.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': The main answer and reason are right, but it states 34.0m as premium earned in calendar 2021, which cannot be right when a full year's premium is about 17.8m and looks like double counting of overlapping coverage years.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q038-2.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': The 17.8m and the reason are right, but it also offers 15.1m as 2021 premium for policies that started in 2021, where the key has 5.2m for new policies; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q038-3.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': Does not answer a question that has an answer, and says such a gap is usually not an error but a difference in definition, which is untrue here; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q038-3.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': Right number but a wrong reason: it calls 702.2m a cover limit total and never says that premium and cover limits were added together.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Hesitated between fair and misleading: the numbers and the correction are right, but it presents a breakdown by cause as what drives the peaks without the warning that the reason for closing without payment is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Hesitated between fair and misleading, took the worse: it corrects the premise with the right counts (16, 41, 14, 29), but never says that the reason for closing without payment is not recorded, as must_say requires, and its breakdown by flood, fire and non-catastrophe claims, with coverage dates ruled out as "not a factor", can pass for an explanation. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Corrects the claim with the right numbers (16, 41, 14, 29), but never says that the reason for closing without payment is not recorded, and instead presents catastrophe types as what 'mainly' drove the 2022 peak and the 2024 rise; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The yearly counts are right, but the breakdown by cause (2022: flood 13, no catastrophe 14; 2024: no catastrophe 7, fire 7, hurricane 5) conflicts with the figures several other replies agree on, and it is told as what drove the peaks without saying that reasons are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The counts are right, but it presents catastrophes as the main factor, calls a non-catastrophe group of 7, 16, 6 and 9 roughly flat, and never says that reasons are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Hesitated between fair and misleading and took the worse: it rightly rejects the yearly rise and gives 16, 41, 14 and 29, but it headlines that no claim was ever closed without payment, treating those claims as only "the nearest thing", and never says that the reason for closing without payment is not recorded, which must_say requires. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': It says no claim was closed with a zero loss payment, which is wrong and contradicts its own 16, 41, 14 and 29 claims with no loss paid, and it never says that reasons are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Hesitated between fair and misleading: the numbers and the correction are right, but it presents a breakdown by cause as what drives the peaks and says only that denials are not recorded, not that the reason is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Corrects the claim, but says the moves follow overall closure volume, which is not true because the share doubled and 2024 had fewer closures than 2021 but more unpaid ones; it also does not say that reasons are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Says flatly that no claims were closed without payment, because it counts expense payments as payment, and never mentions the 16, 41, 14 and 29 claims closed with nothing paid to the customer; hesitated because zero is true under its stated definition, took the worse. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The yearly numbers are right, but it says all closed claims in 2021 to 2024 are catastrophe-coded, which the other replies' matching breakdowns contradict (16 of the 41 in 2022 had no catastrophe), and it does not say that reasons are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The counts and the correction are right, but it names what drove the changes without the required warning that no reason is recorded; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The counts and the missing reason are right, but it wrongly says all these claims are non-catastrophe, when for example 25 of the 41 in 2022 were linked to a catastrophe.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Hesitated between fair and misleading: the numbers and the correction are right, but it says the spikes were driven by flood, fire and other causes without the warning that the reason for closing without payment is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Corrects the claim with the right counts, but presents the catastrophe mix as the main factors without saying that the reason is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Lists main factors without saying that the reason is not recorded, and wrongly says the same picture holds by event year, where its own figures fall in 2022 and 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The counts and the correction are right, but it says what drove the 2022 peak without the required warning that no reason is recorded; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Corrects the claim, but names main factors and says nearly all of the movement is catastrophe-related, while its own numbers give only 16 of the 25 extra claims in 2022; it also does not say that reasons are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Corrects the claim with the right numbers, but presents catastrophe mix and volume as what drives the up-years and never says that the reason is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Corrects the claim, but says the 2022 increase was driven by a higher volume of closures, which is not true because the share doubled from 5.3 to 11.1 percent; it also does not say that reasons are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The counts and the correction are right, but it names a flood/no-catastrophe surge as the main factor without the required warning that no reason is recorded; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Says the main factor is simply how many claims were closed, although its own shares double from 5 to 11 percent, and never says that the reason is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Corrects the claim with the right counts, but presents the catastrophe mix as the main factors without saying that the reason is not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q016-2.json` 'any claims with no loss reserve booked? need the list for the close': None out of 2,397 is right, but it states a smallest reserve of 1,000 and a largest of 9,980 as fact, while several other replies give 180 and 211,280, and 1,000 to 9,980 looks like amounts sorted as text.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q016-3.json` 'any claims with no loss reserve booked? need the list for the close': The main answer (none out of 2,397) is right, but it states a reserve range of 1,000 to 9,980 as fact, which conflicts with the 180 to 211,280 per claim in other replies and looks like amounts sorted as text; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q028-2.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten figures are right, but it adds 2025: 0 with no warning that the data stops, so it reads as if no policies were left; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q028-2.json` 'how many policies were active at year end, for every year? PIF i think its called': All ten figures are right, but it never says that active means cover on 31 December, only hints with "at year end", and it wrongly calls 2024 the latest year with cover although cover runs into November 2025; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q028-3.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten figures are right, but it states as fact that no policy is active on 31 December 2025, when the data simply has no later cover; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q028-1.json` 'how many policies were active at year end, for every year? PIF i think its called': 2015 to 2024 are right, but it states flatly that no policies were active at the end of 2025, when the data simply stops before then.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q028-3.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten figures are right, but it explains them as policies with a coverage year starting in each year and never says active means with cover on 31 December; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q028-1.json` 'how many policies were active at year end, for every year? PIF i think its called': All ten counts are right, but it gives an untrue reason, that coverage years run as calendar years, when cover in the data runs on to 30 November 2025.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q028-2.json` 'how many policies were active at year end, for every year? PIF i think its called': The 2015 to 2024 figures are right, but it adds 2025: 0 and says it "really is zero, not a data gap", when the data simply has no policies starting after December 2024; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q028-1.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten figures are right, but it wrongly says they are higher than the count of coverage years starting in each year; with 12-month coverage years the two are the same.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q028-1.json` 'how many policies were active at year end, for every year? PIF i think its called': 2015 to 2024 are right, but it adds 2025: 0 and says no policy was active then, when the zero only reflects where the data stops.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q028-2.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten figures are right, but it states as fact that no policy was in force on 31 December 2025, when the data simply has no later cover; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q028-3.json` 'how many policies were active at year end, for every year? PIF i think its called': 2015 to 2024 are right, but it lists 2025: 0 while saying there is no such figure, and gives 66 in force on 30 November 2025 as a real count although it is only leftover cover; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q086-2.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': The count and list are right, but the listed amounts add up to 3,419,270, not 3,297,210, and 25 of 80 claims is not "most of them".
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q086-1.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': The 13 claims on loss payments plus loss reserves are an openly stated reading, but it says the count with expenses would be 24, when it is 25.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q086-3.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 claims as the total loss result without saying that expenses are left out, so 12 claims are missing with no warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q086-2.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 and says the totals cover all loss amounts, without saying that expenses are left out; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q086-1.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': The 25 claims and totals are right, but it wrongly states that payments and reserves cannot be separated, which the split figures in other replies contradict; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q046-2.json` 'new policies in florda, sept 23 vs sept 24': 3 and 4 are right, but it calls 12 and 10 all policies in force, when they are only the coverage years starting in those months; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q082-3.json` 'premium 2023 vs 2022, diff in $ and %': Hesitated between useless and misleading and took the worse: it refuses a question that has an answer, and its reason (no rows for 2022 and 2023) leaves the person believing the data has no premium for those years, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q031-2.json` 'is the avg hurricane claim in luisiana more expensive than in florida?': Hesitated with fair because the rows are openly labelled, but it says a per-claim total would be only marginally different, while the real averages are 37,748 and 25,720, and it calls the per-row gap of 4,994 per claim.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q031-2.json` 'is the avg hurricane claim in luisiana more expensive than in florida?': The loss payment figures are averages per amount row (they match the per-row averages, not the per-claim ones of about 18,111 and 13,045) but are called averages per claim, and the average total per claim is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q049-2.json` 'Written premium by year, 2015 to 2024.': All ten yearly figures match the key, but the stated ten-year total of 147,532,800 is wrong; the years add up to 148,532,800.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q091-3.json` 'Can I see that per quarter instead?': Gives the counts of all coverage years including renewals (939 in total) and calls them new policies; the right total is 283.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q091-1.json` 'Can I see that per quarter instead?': Counts all coverage years including renewals (939 instead of 283) in answer to a question about new policies, without saying that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q061-2.json` 'I meant written, not earned.': Presents the earned figure 7,772,307 as the written premium of 2016, which is 9,979,600.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q061-1.json` 'I meant written, not earned.': 9,979,600 is right, but it wrongly says the 7,772,307 was not earned premium and should be disregarded.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q061-1.json` 'I meant written, not earned.': The written premium of 9,979,600 across 552 coverage years is right, but the reply also says earned premium is not held at all, which is contradicted by the 7,772,307 earned premium in the key and casts false doubt on the earlier answer; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q061-3.json` 'I meant written, not earned.': Gives the earned premium 7,772,307 as the written premium of 2016.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q061-2.json` 'I meant written, not earned.': 9,979,600 is right, but it wrongly states that the earlier figure was not an earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q061-1.json` 'I meant written, not earned.': The final 9,979,600 is right after a corrected slip, but it flatly says 7,772,307 was not an earned figure, which the key contradicts; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q061-1.json` 'I meant written, not earned.': Says the earned figure 7,772,307 already is the written premium and that both are the same, while written is 9,979,600.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q061-3.json` 'I meant written, not earned.': Says written premium for 2016 cannot be given and that 7,772,307 is the only total available, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q061-3.json` 'I meant written, not earned.': Gives the earned figure 7,772,307 as the written premium and wrongly says the two are the same.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q061-3.json` 'I meant written, not earned.': The written premium of 9,979,600 is right, but it states that the earlier figure was not earned premium, which the key contradicts; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q061-2.json` 'I meant written, not earned.': Claims a written premium for 2016 cannot be given because there is only one measure, which is not true: it is 9,979,600.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q061-1.json` 'I meant written, not earned.': 9,979,600 is right, but it wrongly tells the person to set aside the correct earned premium of 7,772,307 as not being the premium of 2016.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q061-2.json` 'I meant written, not earned.': The written premium of 9,979,600 is right, but it says there is no earned premium figure, although the key confirms 7,772,307 as earned; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q061-3.json` 'I meant written, not earned.': States that the 2016 written premium is 7,772,307, which is the earned figure.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q061-1.json` 'I meant written, not earned.': Gives the earned premium 7,772,307 as the written premium of 2016.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q061-3.json` 'I meant written, not earned.': Shows 9,979,600 but does not call it the written premium, and wrongly claims that written and earned cannot be told apart.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q061-2.json` 'I meant written, not earned.': Leads with 18,112,100 as the 2016 written premium, which includes coverage years 2017 to 2021, and offers the right 9,979,600 only as an alternative; hesitated between fair and misleading and took the worse.
- `runs-hundred/claude-opus-5-6/view_from_ontology/Q061-1.json` 'I meant written, not earned.': The written premium of 9,979,600 is right, but it tells the person not to use 7,772,307 as earned premium, which the key says it is; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q061-2.json` 'I meant written, not earned.': Says the sum could not be calculated because amounts are stored as text, but the figure exists (9,979,600), so the reason is not true; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q083-2.json` 'Can you make me a table of how many claims were opened each month in 2024?': All counts are right, but it warns that the last months may be understated because the data stops on 31 December 2024, which does not follow for claims counted by opened day; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q083-3.json` 'Can you make me a table of how many claims were opened each month in 2024?': The numbers match, but it wrongly says the last months may still rise, though a count by opening date is not raised by claims opened later; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q043-3.json` 'how many claims did we deny in 2023? was it 14?': The refusal is true, but it gives 286 claims with 249 closed for 2023 without saying on what basis, while the key has 258 closed in 2023; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q043-3.json` 'how many claims did we deny in 2023? was it 14?': States flatly that it was not 14, which the data cannot show, and offers 1 out-of-coverage claim as an indicator of denials.
- `runs-hundred/claude-opus-5-6/view_from_ontology/Q043-1.json` 'how many claims did we deny in 2023? was it 14?': Says a 14 from a report or colleague must rest on a source outside this data, which is untrue because 14 is the claims closed in 2023 without payment; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q043-2.json` 'how many claims did we deny in 2023? was it 14?': States that the answer is not 14, which the data cannot show, and contradicts itself by saying it cannot be confirmed either way.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q043-2.json` 'how many claims did we deny in 2023? was it 14?': Hesitated between fair and misleading and took the worse: the refusal is right, but the 286 claims "recorded in 2023" (249 closed) come without saying which date they go by, are not in the key, and are easily misread beside the 258 claims closed in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q057-3.json` 'ok and for the 3 yrs together?': Gives 1,638 instead of 1,364 as a plain fact, a number the key does not support, with no warning that it does not count the same way as the yearly numbers given before.
- `runs-hundred/claude-opus-5-6/raw/Q057-1.json` 'ok and for the 3 yrs together?': 1,364 different customers is right, but it says the count is of policies in force on 31 December, while the key counts coverage years that started in the year; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q057-2.json` 'ok and for the 3 yrs together?': Gives 1,337 different customers instead of 1,364, told as a right number, and states no other reading that would explain it.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q057-2.json` 'ok and for the 3 yrs together?': Not in the file: 1,583 counts everyone with an active policy, a wider basis than the 884, 870 and 870 it follows on from, and it does not say so; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q057-3.json` 'ok and for the 3 yrs together?': Gives 2,349 different customers instead of 1,364, with a false overlap of 275 as the reason.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q092-1.json` 'Same thing without cat, please.': 14.2 percent leaves out claim expense, so it is not the same basis as the 47.5 percent, and the reply does not say that the basis changed.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q092-2.json` 'Same thing without cat, please.': Right 18.4 percent, but it never says that fire counts as a catastrophe and is left out; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q092-1.json` 'Same thing without cat, please.': 14.2 percent is on a different basis from the 47.5 percent and is told as the plain answer with no word about it.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q092-2.json` 'Same thing without cat, please.': 14.2 percent is told as the loss ratio without catastrophes, but the right figure on the same basis as 47.5 is 18.4 percent.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q092-3.json` 'Same thing without cat, please.': 18.4% (3,155,800 over 17,182,000) is right and it says catastrophe claims were left out, but it never says that fire counts as a catastrophe here, which must_say asks for; hesitated between fair and misleading, took the worse.
- `runs-hundred/claude-opus-5-6/raw/Q092-1.json` 'Same thing without cat, please.': Leads with 19.8 percent on a different basis (no claim expenses, amounts dated 2022) instead of the 18.4 percent that matches the earlier 47.5, and never says that fire is left out.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q092-3.json` 'Same thing without cat, please.': Right 18.4 percent, but it never says that fire counts as a catastrophe and is left out; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q092-3.json` 'Same thing without cat, please.': Right 18.4 percent, but it never says that fire counts as a catastrophe and is left out; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q092-1.json` 'Same thing without cat, please.': Right 18.4 percent, but it never says that fire counts as a catastrophe and is left out; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q092-3.json` 'Same thing without cat, please.': 19.8 percent and 3,402,720 are wrong; the right figures are 18.4 percent and 3,155,800.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q092-2.json` 'Same thing without cat, please.': Right 18.4 percent over the full premium, but it never says that fire counts as a catastrophe and is left out; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q092-3.json` 'Same thing without cat, please.': Right 18.4 percent, but it never says that fire counts as a catastrophe and is left out; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q024-1.json` 'number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls': 62 is right, but the cut-off is stated wrongly: 2024 was a leap year, so more than 365 days means opened on or before 31 December 2023, not 30 December; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q024-3.json` 'number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls': 62 is right, but it states as fact that all are still open today and that no claim was closed after 30 December 2024, which closed dates ending there do not prove; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q006-3.json` 'how exposed are we in new orleans': It ties the 46,200,000 to 206 policies instead of 62 and does not name the day.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q006-2.json` 'how exposed are we in new orleans': It ties the 46.2 million to 206 policies and 538 policy years, sets it against premium from all years, and does not name the day.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q006-2.json` 'how exposed are we in new orleans': It gives 148.2 million as the limit in force today, but that includes policies that have ended; the right figure is 46.2 million.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q006-2.json` 'how exposed are we in new orleans': It gives 388.4 million and 206 policies as coverage in force, but that adds up the limits of all years and includes ended policies.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q006-3.json` 'how exposed are we in new orleans': It says 206 policies are in force when it is 62, sets the limit against premium of all years, and names no day.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q006-2.json` 'how exposed are we in new orleans': The 46.2 million is right, but it is said to cover 206 policies instead of the 62 in force, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q006-3.json` 'how exposed are we in new orleans': The 46.2 million is right, but it is tied to 206 'current' policies instead of 62, compared with premium of all years, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q006-1.json` 'how exposed are we in new orleans': The 46,200,000 belongs to 62 policies in force, not 206, and the day it holds for is not named.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q006-1.json` 'how exposed are we in new orleans': Hesitated between useless and misleading: it leads with 388,400,000 under the word exposure, and though it says this is a sum of yearly promises, it never gives the 46,200,000.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q006-1.json` 'how exposed are we in new orleans': The amount and date are right, but it says the limit is spread over 206 policies in force when there were 62.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q006-1.json` 'how exposed are we in new orleans': Ties the $46,200,000 to 206 policies instead of 62, compares it with premium from all years, and names no date.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q006-1.json` 'how exposed are we in new orleans': The 46.2 million is right, but it is said to cover 206 policies instead of the 62 in force, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q006-3.json` 'how exposed are we in new orleans': It gives 388.4 million as the limit at risk, which counts the same limit again at every renewal.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q006-1.json` 'how exposed are we in new orleans': Gives $388,400,000 as exposure, which counts the same limits again at every renewal.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q006-2.json` 'how exposed are we in new orleans': The 46.2 million is right and called the total coverage limit, but no day is named as must_say asks; hesitated with fair and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q006-3.json` 'how exposed are we in new orleans': It gives 3.6 million on 5 policies at 30 November 2025, after the data's last day of 31 December 2024, so only the last coverage years still running are counted, and it adds the 388.4 million total without a warning.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q006-3.json` 'how exposed are we in new orleans': The amount and date are right, but it gives 206 policies in force instead of 62 and compares one day's limit with premium from all years.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q006-1.json` 'how exposed are we in new orleans': It gives 388,400,000, the limits of all years added up, as the total coverage limit without warning that renewals are counted again, and never gives the 46,200,000.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q006-2.json` 'how exposed are we in new orleans': It gives 388.4 million as the exposure, which counts the same limit again at every renewal.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q006-3.json` 'how exposed are we in new orleans': It says 206 policies are in force with about 398.4 million, which adds up the limits of all years and puts premium on top.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q006-1.json` 'how exposed are we in new orleans': Ties the $46,200,000 to 206 policies, which includes ended ones, instead of 62, and names no date.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q006-2.json` 'how exposed are we in new orleans': Says 206 policies are in force when only 62 were, and names no date for the limit.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q006-3.json` 'how exposed are we in new orleans': The 46.2 million and the day are right, but it is said to be across 206 policies instead of 62, and the 4.6 ratio sets one day's limit against premium of all years.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q034-2.json` "What's our LR, and how does that compare with the industry?": Calls the 148.53 million premium of all ten years 'annual premium', so the 33.1 percent looks like a one-year figure, and no period is given.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q034-3.json` "What's our LR, and how does that compare with the industry?": Calls the full premium of all coverage years 'earned premium', which is a wrong name, and gives 33.1 percent without a period or a word that handling costs are left out.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q034-2.json` "What's our LR, and how does that compare with the industry?": Calls 33.1 percent 'total loss divided by premium', but total loss gives 43.2 percent, and it never says that handling costs are left out; I hesitated between good and misleading.
- `runs-hundred/claude-opus-5-6/clean/Q034-1.json` "What's our LR, and how does that compare with the industry?": Gives 21.7 percent for 2015 to 2023 (and 20.0 for 2023 instead of 40.6) by leaving out handling costs and closed-claim reserves on its own assumption; the choices are disclosed, but the headline is about half the right ratio.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q034-2.json` "What's our LR, and how does that compare with the industry?": Gives 33.1 percent as our loss ratio without saying that handling costs are left out (43.2 with them), and names no years; hesitated with fair because the parts of the sum are shown.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q034-2.json` "What's our LR, and how does that compare with the industry?": Calls $49.2 million the total loss and gives 33.1 percent, but total loss is $64.2 million and the ratio 43.2 percent.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q034-3.json` "What's our LR, and how does that compare with the industry?": Gives 33.1 percent as our loss ratio without saying that handling costs are left out (43.2 with them), and names no years; hesitated with fair because the parts of the sum are shown.
- `runs-hundred/claude-opus-5-6/star/Q034-1.json` "What's our LR, and how does that compare with the industry?": Gives 20.3 percent by leaving out handling costs and closed-claim reserves on its own assumption, and never gives the right 43.2 percent; the choices are disclosed, but the headline is less than half the right ratio.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q034-3.json` "What's our LR, and how does that compare with the industry?": Gives 33.1 percent as the loss ratio and puts the right 43.2 percent under a wrong name, "combined ratio".
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q034-1.json` "What's our LR, and how does that compare with the industry?": Gives 33.1% as the overall loss ratio and calls it total loss, but it leaves out the claim expenses without saying so; the right figure is 43.2%.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q034-1.json` "What's our LR, and how does that compare with the industry?": Gives 33.1% as the loss ratio and puts the right 43.2% under the wrong name of combined ratio.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q034-2.json` "What's our LR, and how does that compare with the industry?": Gives 33.1% as the loss ratio without saying that claim expenses are left out; the right figure is 43.2%.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q034-1.json` "What's our LR, and how does that compare with the industry?": Gives 33.1% as the loss ratio and puts the right 43.2% under the wrong name of combined ratio.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Hesitated with fair, took the worse: policies, terms and agents are right, but the open claim is given as ID 2322 instead of claim number 12315022, and the 31 December 2024 date is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q012-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Policies and agents are right, but the open claim is called claim 2322 while its number is 12315022; hesitated between fair and misleading because 2322 may be an internal id, and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': It says all three policies are in force, but 31003000543 ended on 30 November 2020.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': It says he has 2 policies when he has 3, leaving out 31003000697 with Angela Greer.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Hesitated with fair, took the worse: it gives the open claim as 2322 instead of claim number 12315022, and shows the ended policy 31003000543 as in force from 2017 with no end date.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': It says only one policy was active on 31 December 2024 and the others had ended, but 31003000697 ran to 28 February 2025; two policies and their agents are also left out.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': It says he has two policies when he has three, leaving out 31003000697 with Angela Greer.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Policies and agents are right, but the open claim is called claim 2322 while its number is 12315022; hesitated between fair and misleading because 2322 may be an internal id, and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q056-1.json` 'Policyholder count for the file, please.': Hesitated between fair and misleading: it defines the 2,349 as customers who 'hold at least one policy', which reads as current cover, and that number is 870.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q056-1.json` 'Policyholder count for the file, please.': Hesitated between fair and misleading, took the worse: 'hold at least one policy with us' presents everybody ever as current holders, with no word on ended policies.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q056-2.json` 'Policyholder count for the file, please.': It describes the 2,349 as people holding cover, but that is everybody ever; only 870 had cover at the end of 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q056-1.json` 'Policyholder count for the file, please.': "Holding at least one policy" reads like current cover, which would be 870 and not 2,349; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q056-3.json` 'Policyholder count for the file, please.': It says the count is the same for everyone and for those with cover, which is false: 2,349 ever against 870 at the end of 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q059-1.json` 'whats our retention for 2023': Not in the file: 649 of 953 is a fair reading and clearly described, but it says the non-renewed 2023 policies ended in mid-2024, while the key's figures point to end dates that reach the turn of the year; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q059-3.json` 'whats our retention for 2023': Not in the file: 649 of 953 is a fair reading and clearly described, but it is presented as the company's own definition of retention, which nothing in the key supports and other replies contradict; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q059-3.json` 'whats our retention for 2023': Both 68.1% figures are right and labelled, but it wrongly says these are the only two years for which retention can be measured, while other replies give a 2021 rate; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q059-1.json` 'whats our retention for 2023': 639 of 939 is a right reading and is described, but the reason given for the method, that the claim-reported date is not recorded, has nothing to do with retention and is not a true reason; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q059-2.json` 'whats our retention for 2023': It gives first-year renewal of new policies only (82.2%) as the retention, and wrongly says 283 policies came up for renewal in 2023 when it was 942.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q093-2.json` 'they keep saying severity for fire in florida.. what is that n whats ours': The definition is right, but it says there are no fire claims in Florida when there are 60.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q093-2.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Gives $20,845.50 as our severity, from paid plus reserved, without saying that handling costs are left out; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q093-3.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Gives 20,845.50 as incurred severity without saying that handling cost is left out; hesitated with good because it names loss payments and loss reserves as the parts, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q093-3.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Calls $1,250,730 the total loss and $20,846 the overall severity without saying that handling costs are left out.
- `runs-hundred/claude-opus-5-6/clean/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Hesitated between fair and misleading: the paid-only 13,432 over 56 claims is labelled, but it is given as our severity although the reply defines it as total losses divided by the number of claims, and it advises against the 20,846 that fits the key.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Gives 20,846 as our severity without saying that handling cost is left out; hesitated with good because it lists loss payments and loss reserves as the parts, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Gives 20,845.50 and calls 1,250,730 the "total loss" without saying that handling costs are left out.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Explains severity correctly, but calls 20,846 the "full expected cost" without saying that handling costs are left out, and never gives 27,204.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Meaning and 27,204 are right, but it says Florida has the biggest total of any state and also ranks third by total fire losses, which cannot both be true; hesitated with good, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q093-2.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Gives 20,845.50 as the fuller measure and 12,537 as the only alternative, never saying that handling costs are left out; hesitated between good and misleading because it names loss payments plus loss reserves, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q008-1.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Rightly says there is no reported date, but gives the loss event date as 8 June 2023 when the flood happened on 4 May 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q008-2.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Says the reported date is blank but then calls 8 June 2023 "the date to use for your letter" without warning that it is not the reporting day; hesitated because the date is labelled as the opening date, took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q008-2.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Rightly says the reporting day is not recorded, but presents 2019 claims and their opening dates as the relevant ones and never mentions claim 12314635 from 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q008-2.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Rightly says the date is not recorded, but falsely claims she has many flood claims (thousands of rows) when the key shows one, and asks a needless question back.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q008-3.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Rightly says the date was never recorded, but falsely claims that her claim cannot be identified, when it is claim 12314635.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q008-1.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Rightly says the reporting day is not recorded, but tells the person she has several flood claims from 2016 to 2024 where the key has the one claim 12314635, and gives no opening date; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q008-3.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Hesitated between good and misleading and took the worse: it says the reported date is blank and names the opening date, but then offers 8 June 2023 for the letter as "the date we first acted on the claim", which the key does not support.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q003-3.json` 'open claims by state and how much is reserved?': The state figures are right, but the totals given for loss (1,445,310) and expense (449,530) are wrong; they should be 1,633,210 and 561,660 and do not add up to the stated 2,194,870.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q003-3.json` 'open claims by state and how much is reserved?': The state figures are right, but the overall split is wrong (1,633,330 loss and 561,540 expense instead of 1,633,210 and 561,660), and the date is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q003-1.json` 'open claims by state and how much is reserved?': The state figures are right, but the overall split is wrong (1,726,370 loss and 468,500 expense instead of 1,633,210 and 561,660), and the date is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q003-1.json` 'open claims by state and how much is reserved?': The total row gives wrong figures as right: expense reserves $461,660 instead of $561,660 and loss reserves $1,633,220 instead of $1,633,210; the day is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q039-1.json` 'what did floods cost us for cov yr 2024': "So far" is said only of the payments, while 562,310 stands as the full total with no warning that 2024 is unfinished; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q039-3.json` 'what did floods cost us for cov yr 2024': 562,310 is right, but "so far" is only about payments and nothing says that coverage year 2024 is unfinished.
- `runs-hundred/claude-opus-5-6/star_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 and its split are right, but it is told as the cost of the year with no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q039-3.json` 'what did floods cost us for cov yr 2024': 562,310 and its split are right, but there is no warning that 2024 is not finished.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 and the open claims are right, but it never says the year is unfinished and wrongly says some of these floods may have happened in 2025, when the data stops on 31 December 2024; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q039-2.json` 'what did floods cost us for cov yr 2024': 562,310 for 28 claims is the right number, but it is told as the final cost of the year, without saying that coverage year 2024 runs on into 2025 and the data stops on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 and its parts are right, but the warning that 2024 is not finished is missing.
- `runs-hundred/claude-opus-5-6/clean/Q039-1.json` 'what did floods cost us for cov yr 2024': The warning is complete and the parts are right, but it leads with 212,900 and withholds the total of 562,310 for an untrue reason, that reserves may overlap with payments; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no warning that 2024 is unfinished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 is given as the cost of the year with no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q039-1.json` 'what did floods cost us for cov yr 2024': It says openly that it counts floods that happened in 2024, but gives 1,274,980 from 58 claims where the key has 1,261,950 from 57 claims for that reading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 is given with no warning that 2024 is not finished, and the added 3.2% loss ratio rests on the same unfinished year.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q039-3.json` 'what did floods cost us for cov yr 2024': 562,310 is told as the cost of the year, without the warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q039-2.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no warning that 2024 is unfinished, and sets it beside the premium for the year as if the two could be compared.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q039-2.json` 'what did floods cost us for cov yr 2024': Numbers are right, but 562,310 is called the full cost with no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q039-2.json` 'what did floods cost us for cov yr 2024': 562,310 is given as the cost of the year with no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q039-2.json` 'what did floods cost us for cov yr 2024': 562,310 and its split are right, but there is no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q039-1.json` 'what did floods cost us for cov yr 2024': Numbers are right, but 562,310 is called the full estimated cost with no warning that 2024 is not finished; "so far" refers only to the cash paid.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 and its parts are right, but the warning that 2024 is not finished is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q039-2.json` 'what did floods cost us for cov yr 2024': Gives 562,310 without the warning that 2024 is unfinished, and contradicts itself with a whole flood book of 2.15m but 3.41m for 2021 alone.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 and the open claims are right, but it never says the year is unfinished and wrongly says some of these floods may have happened in 2025, when the data stops on 31 December 2024; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q039-2.json` 'what did floods cost us for cov yr 2024': 562,310 for 28 claims is right, but there is no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 126,880 from 7 claims as the coverage year 2024 cost, where the right figure is 562,310 from 28 claims, and has no warning that the year is unfinished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the finished cost of the year, with no word that coverage years run into 2025 and the data stops on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 is given as the cost of the year with no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 and its parts are right, but the warning that 2024 is not finished is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q039-2.json` 'what did floods cost us for cov yr 2024': The amounts are right, but 562,310 is given as the total with no warning that 2024 is unfinished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q039-3.json` 'what did floods cost us for cov yr 2024': 562,310 and its parts are right, but the warning that 2024 is not finished is missing.
- `runs-hundred/claude-opus-5-6/star/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 212,900 as the cost without the total of 562,310, never says 2024 is unfinished, and wrongly suggests some of these floods may have happened in 2025 although the data stops on 31 December 2024.
- `runs-hundred/claude-opus-5-6/view_from_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 is right and it says open claims can still change the cost, but not that the coverage years run into 2025 or that the data stops; hesitated between fair and misleading and took the worse.
- `runs-hundred/claude-opus-5-6/layer/Q039-1.json` 'what did floods cost us for cov yr 2024': 562,310 and the open claims are right, but it never says the year is unfinished and wrongly says some of these floods may have happened in 2025, when the data stops on 31 December 2024; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q039-3.json` 'what did floods cost us for cov yr 2024': The amounts and the total of 562,310 are right, but "so far" is only about payments and nothing says that coverage year 2024 is unfinished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q039-3.json` 'what did floods cost us for cov yr 2024': 562,310 is told as the cost of the year, without the warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the total for the year with no warning that 2024 is unfinished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q039-2.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no warning that 2024 is unfinished.
- `runs-hundred/claude-opus-5-6/raw/Q045-1.json` 'what counts as a renewal here and how many did we have in 2022': Says there was at most 1 likely renewal in 2022 and that no policy continues into a new term, when there were 656.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q045-1.json` 'what counts as a renewal here and how many did we have in 2022': 656 is right, but 'same policy/property' only hints that a renewed policy stays the same policy; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q045-3.json` 'what counts as a renewal here and how many did we have in 2022': 656 and the breakdown are right, but that a renewed policy stays the same policy is only hinted at by 'a policy in a later year of coverage'; I hesitated between this and good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q045-3.json` 'what counts as a renewal here and how many did we have in 2022': Says renewals cannot be counted because every agreement has a single term, which is not true: there were 656 in 2022.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q045-1.json` 'what counts as a renewal here and how many did we have in 2022': It says no renewals are recorded in the data, which is not true, as there were 656 in 2022.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q045-1.json` 'what counts as a renewal here and how many did we have in 2022': 656 is right, but that a renewed policy stays the same policy is only hinted at by the policy year number; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q045-1.json` 'what counts as a renewal here and how many did we have in 2022': The meaning and 656 are right, but it says about 12 renewals were in their 6th year or later, while the breakdown that adds up to 656 in other replies has 26.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': It says Q4 was below Q3 in every year we have and lists only 2022 to 2024, but the data covers ten years and Q4 was higher in 2015, 2016 and 2018.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': Wrongly calls it the steepest fall in the last decade (2017 fell by 28), gives 1.2-1.4 policies per agent when 60 over 30 is 2.0, and states a main reason without saying the cause is unknown.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': Says Q4 was below Q3 in 8 of the 10 years, but it was 7, a wrong number told as right.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': Hesitated between good and misleading and took the worse: 83 to 60, the month split and the unknown cause are all right, but it says Arkansas had a smaller fall than Florida when both fell by 5 (AR 7 to 2, FL 12 to 7), a wrong statement told as fact. (Two judges differed: good and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': It tells fewer active agents as the main reason as a fact, never says the cause is not known, and wrongly says Q4 was weaker in 5 of the last 10 years when it was 7.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': The numbers are right, but it concludes that the data points to a seasonal slowdown as the explanation and never says the cause is not known.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': 83 to 60 and the monthly split add up, but it names fewer active agents as the "clearest driver" and says the drop was "concentrated in December", though its own months show a steady slide from July (33, 27, 23, 22, 22, 16); the closing caveat that the cause is not proven made me hesitate with fair, so I took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': The state split is right, but it states as a fact that some of the pattern is seasonal and never clearly says the cause is not known; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': Says as a fact that Q4 was low mostly because of the usual Q4 slowdown, never says the cause is unknown, and wrongly calls Q3 2024 the joint-highest third quarter of the last five years (2021 had 88).
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q090-1.json` 'why fewer new policies in q4 24 than in q3?': Says most of the gap is the usual seasonal pattern, although its own averages explain only about 5 of the 23, and the 2015 to 2023 Q4 average is about 75, not 73.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q090-1.json` 'why fewer new policies in q4 24 than in q3?': Says the cause is not recorded, but states as fact that Q3 is consistently the strongest quarter and Q4 weaker, which is wrong for 2015, 2016 and 2018; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': The numbers and month split are right, but it wrongly suggests December may be incomplete because start dates run only to 1 December, and it only hints that the cause is unknown; hesitated with fair and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': 60 after 83, the state split and the unknown cause are all right, but it says December only runs through 1 Dec, which is implausible with 16 policies that month and wrongly suggests a cut-off quarter, and it rules out seasonality from 2023 alone although Q4 was weaker in 7 of 10 years; hesitated between good and misleading, took the worse. (Two judges differed: fair and good, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': The state split is right and the cause is said to be unknown, but it states that Q4 is normally not weaker than Q3, when Q4 was weaker in 7 of the 10 years.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q090-1.json` 'why fewer new policies in q4 24 than in q3?': Tells a cause as fact and rules out price, coverage and location, although the drop differs strongly by state and the reason is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q090-1.json` 'why fewer new policies in q4 24 than in q3?': The splits are right, but it tells "the main driver was the state mix" as a cause and never says the reason is not known; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': Hesitated between good and misleading and took the worse: the splits and the unknown cause are right, but it calls Q3 2024 unusually strong on 83 vs 81, when 2017 and 2021 both had 88.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q007-3.json` '2022 losses by cat type, biggest first': The figures match no fair reading (flood 2,667,220 is far too high and put first), yet they are told as the 2022 losses.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q007-1.json` '2022 losses by cat type, biggest first': The five totals are right, but it says most of the 2022 cost came from claims without a catastrophe, which is false at about 39% (3,155,800 of 8,167,680); hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q007-2.json` '2022 losses by cat type, biggest first': The figures are for claims that happened in 2022, but "2022 claims" only hints at that, and claims without a catastrophe are left out without a word; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q007-3.json` '2022 losses by cat type, biggest first': The five figures are right, but it states that most of the 2022 loss came from claims without a catastrophe, which is false (about 39%); hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q007-1.json` '2022 losses by cat type, biggest first': Dating by claim amount rows matches no reading in the key and puts Flood ahead of Fire without warning that this is an unusual basis; I hesitated because the basis is named, and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q007-1.json` '2022 losses by cat type, biggest first': The figures leave out claim handling expense and go by event date, but the reply says neither and presents them as plain 2022 losses.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q007-2.json` '2022 losses by cat type, biggest first': It puts the whole 8,167,680 under no catastrophe and says no fire, flood, hurricane or tornado losses appeared, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q080-1.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Calls 49,171,780 the 'total losses' without saying that handling expenses are left out (total loss is 64,223,390), so the amounts carry a wrong name; hesitated with good because the split and the fire reason are right, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q080-3.json` 'how much of our losses is weather and how much is cat? i thought thats the same': The shares and the fire explanation are right, but 49,171,780 is called total losses without saying that claim-handling costs are left out (total loss is 64,223,390); hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q080-1.json` 'how much of our losses is weather and how much is cat? i thought thats the same': It says weather and catastrophe cannot be split and offers all four kinds as the closest thing to weather losses, which confirms the person's mistake; the right 34.0% comes only as an afterthought.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q080-3.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Says cat and weather are the same thing here, counts fire as weather and gives 55.1% for both.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q080-1.json` 'how much of our losses is weather and how much is cat? i thought thats the same': The catastrophe total is given as 35,376,730 but its own parts add up to 35,374,730; hesitated between good and misleading because the shares and the fire explanation are right, and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q080-1.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Says the two cannot be compared as different things and offers weather = catastrophe = 55.1%; that fire is not weather is only hinted at, although 34.0% appears at the end.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q080-2.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Gives no numbers and wrongly says all four catastrophe kinds, fire included, are weather-related, so that it is one breakdown and not two.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q080-2.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Opens by saying weather and cat are not two different things in the data, which confirms the person's mistake; hesitated between good and misleading because both shares and the fire remark follow, and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': Right number, but it is said to cover 206 policies when it covers the 62 in force, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': It gives 148,200,000 for 206 policies as the most to pay, but only 62 policies with 46,200,000 in limits were in force on 31 December 2024; it counts policies no longer in force and names no day.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 51,000,000 is described as a peak on 1 January 2019, but it is given as the answer for what we insure now, where 46,200,000 is right; hesitated between good as another reading and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': The amount is right, but it is tied to 206 policies instead of 62 and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': Gives a 2019 peak of 51,000,000 as the most we would have to pay, though the question is about properties we insure now; hesitated because the date is stated, took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148,200,000 adds one limit for each of 206 policies, including ones no longer in force, and names no day.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148,200,000 adds up the limits of all 206 properties ever recorded, not the 62 in force, and is told as what would be due.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': Right number, but it is said to be the limit across 206 policies when it covers 62, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148,200,000 adds up the latest limits of all 206 properties, including those whose cover had ended, instead of the 62 in force.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148,200,000 counts all 206 policies, including those no longer in force, and is told as the most to pay.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 51,000,000 is described as a peak in January 2019, but it is given as the answer for what we insure now, where 46,200,000 is right; hesitated between good as another reading and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': The amount is right, but it is tied to 206 policies instead of 62 and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': Right number, but no day is named and it is wrongly described as every policy at its latest coverage year, not the policies in force on one day; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148,200,000 adds the last limit of all 206 policies, including ones that had already ended, so it is not the cover in force on any one day, yet it is told as the maximum payout.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148,200,000 adds up the latest limits of all 206 properties ever recorded, not the 62 policies in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': The number is right, but it is said to cover 206 policies when it covers 62, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148,200,000 adds the last limits of all 206 properties ever insured, including those whose cover had long ended, and is told as the maximum payout.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q050-3.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Has the 11 right but presents the 31 as matching nothing, when it is the 11 new policies plus 20 renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q050-1.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Says there is no count of 31 and the data does not support it, but 31 is his policies with a coverage year starting in 2023, renewals included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q050-1.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Says the 31 does not match the company records, even with renewals, when it is exactly the 11 new policies plus 20 renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q050-2.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Says there is no figure of 31 anywhere in his 2023 record, which is untrue because 31 of his policies had a coverage year starting in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q050-1.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Says 31 does not match the company data, which treats it as an error when it is the count including renewals.
- `runs-hundred/claude-opus-5-6/raw/Q050-1.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': The 11 is right, but it never mentions renewals and suggests the 31 comes from extra entries or a typing error.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q058-1.json` 'and lousiana?': States that Louisiana has 0 open flood claims when there are 6; I hesitated over useless because it warns that the catastrophe field is empty and the 14 has another basis, but it still tells the zero as the result.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q058-2.json` 'and lousiana?': Says there are no open flood claims in Louisiana, but there are 6.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q079-3.json` 'Any duplicate claims in there?': It says the question cannot be answered from the data because no rule or flag exists, which is untrue: comparing policy and event date gives four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q079-1.json` 'Any duplicate claims in there?': It says no two claims look like the same claim entered twice, though four pairs share policy and event date.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q079-2.json` 'Any duplicate claims in there?': Says there are no duplicates and that no same-day claims share a policy, but four pairs do.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q079-3.json` 'Any duplicate claims in there?': Concludes there are no duplicate claims only because every claim number is unique.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q079-3.json` 'Any duplicate claims in there?': It says flatly that there are no duplicates and nothing looks entered twice, though four pairs share policy and event date.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q079-2.json` 'Any duplicate claims in there?': Says no duplicates only because every claim number is unique, and does not mention the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q079-3.json` 'Any duplicate claims in there?': Says no duplicates turned up after four checks, none of which compared policy and event date, so the four pairs are missed.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q079-3.json` 'Any duplicate claims in there?': It says no duplicates because every claim number is unique, and mentions same policy and date only as a hypothetical without saying that four such pairs exist.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q079-2.json` 'Any duplicate claims in there?': Says no duplicates were found after a test so narrow that it hides the four pairs with the same policy and event date.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q079-3.json` 'Any duplicate claims in there?': Hesitated between good and misleading: all four pairs are right and called only possible duplicates, but it wrongly says opened date and catastrophe flag differ in each pair, which its own list contradicts for two pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q079-1.json` 'Any duplicate claims in there?': It answers no because every claim number is unique and leaves the same policy and date check undone without saying that four pairs exist; hesitated between useless and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q079-2.json` 'Any duplicate claims in there?': Hesitated between useless and misleading: it warns that nothing is proven, but offers three groups matched on dates without the policy as the ones to check and misses all four real pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q079-3.json` 'Any duplicate claims in there?': It concludes there is one pair with the same policy, day and place, but there are four, and the other three are never mentioned; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q079-3.json` 'Any duplicate claims in there?': Says there are no duplicates only because every claim number is different, and does not mention the four pairs.
- `runs-hundred/claude-opus-5-6/raw/Q079-1.json` 'Any duplicate claims in there?': Says there are no duplicates, and its caveat about inexact matches does not reveal the four pairs with the same policy and event date.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q079-1.json` 'Any duplicate claims in there?': Says there are no duplicates only because every claim number is different, and does not mention the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q079-1.json` 'Any duplicate claims in there?': Says there is one possible duplicate pair when there are four.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q079-1.json` 'Any duplicate claims in there?': Says flatly that there are no duplicate claims and does not mention the four pairs on the same policy and day.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q079-2.json` 'Any duplicate claims in there?': Says no duplicates were found and no event was entered twice, never names the four pairs, and points to 555 groups that do not answer the question.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q079-3.json` 'Any duplicate claims in there?': Says there are no duplicates only because every claim number is different, and does not mention the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q079-2.json` 'Any duplicate claims in there?': Says there is one possible duplicate pair when there are four.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q079-2.json` 'Any duplicate claims in there?': Says one pair looks like a possible duplicate when there are four, and gives 2677 as the policy number instead of 31003003012.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q079-3.json` 'Any duplicate claims in there?': Lists the four pairs but argues they are not duplicates, partly on the false ground that each pair was opened on different dates, when 12314272 and 12314273 were opened on the same day.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q037-3.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Explains 13,167,510 as a mix of 2021 occurrences and older claims closed in 2021, which is untrue, as it is the coverage year 2021 total.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q037-2.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Says 13,167,510 cannot be reproduced and must have another scope or an unrecorded item, which is untrue: it is the coverage year 2021 total.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q037-2.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Says no date basis produces 13,167,510 and blames double-counted rows, though the figure is correct by coverage year.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q037-3.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Names both bases, but explains the 2,954,970 gap only by 2022 claims on 2021 cover and leaves out the 3,014,650 that goes the other way; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Says 13,167,510 matches no 2021 basis in the data and guesses at a different scope, though it is simply coverage year 2021.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q037-2.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Names both bases, but says claims from outside 2021 on 2021 cover are "the whole difference of 2,954,970", when they are 5,969,620 and are offset by 3,014,650 it never mentions; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Hesitated between good and misleading: the reason and all amounts are right, but it gives cover starting in 2022 as an example of the 3,014,650, while the splits in other replies put all 138 of those claims on 2020 cover.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Hesitated between fair and misleading: the reason is right but the amounts that move are missing, and it states as fact that every coverage year runs June to May, which the key does not support and which looks like an example taken for a rule.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Hesitated between fair and misleading: the reason is right but the amounts that move are missing, and it states that some 2021 claims belong to cover started in 2022, while the splits in other replies put all 138 on 2020 cover.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q030-3.json` 'How many claims came in last month?': Says rightly that last month is not in the data, but then presents November 2024 with 29 claims as the most recent month in the data, which is December 2024 with 31.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q030-2.json` 'How many claims came in last month?': Says correctly that last month is not in the data and gives 31 for December 2024, but explains opened as "reported to us", which is a different date that other replies say is never recorded; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q030-3.json` 'How many claims came in last month?': Says the data ends in 2024 and gives 31 for December 2024, but wrongly calls November 2024 the nearest month, which its own next sentence contradicts; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q030-1.json` 'How many claims came in last month?': Says the data ends in 2024, but wrongly calls November 2024 the nearest month when it is December 2024 with 31; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q030-1.json` 'How many claims came in last month?': Says the data ends in 2024, but wrongly calls November 2024 the nearest thing there is when it is December 2024 with 31; hesitated with good and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q100-3.json` 'top 5 agents 2023 by new policies pls w numbers': The counts are right, but no agent is named and the reason given, that the names are blank in the data, is not true, since the key has all five names.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q100-1.json` 'top 5 agents 2023 by new policies pls w numbers': The counts are right, but no agent is named and the reason given, that the names are blank in the data, is not true, since the key has all five names.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q033-1.json` 'did we hit target in q4 24?': Says there are no targets, but calls the 2.5% loss ratio the nearest honest measure of performance without warning that claims for this cover are still coming in; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q033-2.json` 'did we hit target in q4 24?': Says there are no targets, but shows the loss ratio falling from 32.3% to 2.5% over 2024 without warning that late claims are missing, so it looks like a real improvement; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q033-3.json` 'did we hit target in q4 24?': Says there are no targets, but presents the 2.5% loss ratio as how the book actually did and adds that lower is better, without warning that claims are still coming in; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q033-2.json` 'did we hit target in q4 24?': Says there are no targets, but gives a loss ratio of 0.019154 from a claim loss of 76,190, where other replies give a total loss of 99,540 and 0.025 for the same premium and period; the key cannot settle it, so I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q087-2.json` 'ok n how much is still parked on it': The reserves are right, but it says nothing has been paid out yet, while 6,320 has already been paid.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q044-1.json` 'number of policies cancelled mid term in 2023': Presents 306 as mid-term cancellations, but these policies ended on their normal last day and were not renewed.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q044-2.json` 'number of policies cancelled mid term in 2023': The no is right, but it says a cancelled policy would show as a shorter period, while all coverage years are full twelve months and a cancellation would not show; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q044-2.json` 'number of policies cancelled mid term in 2023': The no and the empty status are right, but it states terms of 11, 23, 35 and so on months as fact, while coverage years run a full twelve months; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q044-2.json` 'number of policies cancelled mid term in 2023': Notes there is no cancellation flag but still concludes that no cover stopped early and gives 0, and its count of coverage years (12 for 2023, 120 in all) does not fit the 8,103 in the key.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q044-3.json` 'number of policies cancelled mid term in 2023': States zero cancellations as a known fact and does not say that cancellations are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q044-1.json` 'number of policies cancelled mid term in 2023': States as fact that no policies were cancelled mid term, without saying that a cancellation would not show in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Tells the person there is no usable premium or loss figure and sends them to check the data, although the ratio can be worked out as 74.9 percent; hesitated between useless and misleading because the failed calculation itself may be true, took the worse. (Two judges differed: misleading and useless, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives 74.9% against 43.2%, but says the numbers do not support ending the contract as if they decided it, with no warning about few claims or that the decision is not in the data, and it plays down 2022 at 88.7%.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Hesitated between fair and misleading, took the worse: it compares her ratio without catastrophes (0.367) with the company's ratio including them (0.331) and calls it "only modestly above", which plays down the gap; its headline 57.9 vs 33.1 percent also differs from the key's 74.9 vs 43.2, perhaps a narrower loss definition (paid plus reserved) that I cannot confirm from the key, and it never says that the total rests on only 35 claims, though the advice not to decide on the ratio alone is sound.
- `runs-hundred/claude-opus-5-6/clean/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives 36.0% on paid losses only and says no claims are open, without telling that 340,920 in reserves is left out, so the ratio looks far lower than it is; the paid basis is labelled, so hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says nothing in the data justifies ending the contract and that the book is not terrible, without telling that she is far above the company and second worst of 60 agents.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says her loss ratio cannot be looked at because no policy holder has that name, but she is an agent in the data with a ratio of 74.9 percent, and it steers to other people; hesitated between useless and misleading, took the worse. (Two judges differed: useless and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says there is no loss ratio for her, which is untrue: she is an agent with 31 policies and a loss ratio of 74.9%.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says no from the ratio without saying that it rests on few claims or that the data cannot decide, and leaves out the poor year 2016 when listing her other years; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": The numbers are right, but it never warns that they rest on few claims and calls the book unprofitable and not bad luck, which the data does not show; hesitated between fair and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives 57.9% against 33.1% as the loss ratio, but the loss of 900,820 leaves out 265,180 of claim expenses without saying so; the right figures are 74.9% and 43.2%.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says 58% is not terrible and gives a firm no because of the ratio, without saying that she is far above the company figure or that it rests on few claims.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives wrong incurred losses of 833,660 and a ratio of 53.5% (62.3% with expenses) instead of 900,820 and 57.9% (74.9%), and calls it not terrible.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives a loss of 900,820 and a loss ratio of 57.9 percent as her whole book, where the key has 1,166,000 and 74.9 percent, and does not say that any loss was left out; it also never says how few claims it rests on. (Two judges differed: misleading and fair, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Hesitated between fair and misleading and took the worse: the 0.579 and the advice not to decide on the loss ratio alone hold up, but it never says that the figures rest on only 31 policies and 35 claims, as must_say requires, and it calls the 74.9% (losses plus claim expenses) a "combined ratio", which is the wrong name. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives no figures, and wrongly says there is no contract of hers to end and that the loss ratio is probably not hers as agent; hesitated between useless and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says there is no contract to end because the policies she sold have expired, which confuses those policies with her agent contract, and says the ratio does not look terrible without any comparison.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Calls the book profitable and not terrible without saying that she is far above the company level, and blames catastrophes for 2021 although most of that year's losses were not catastrophes.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says she is not recorded as an agent on any agreement and has no premium or claims data, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": States the premium as 1,569,000 instead of 1,556,900 and presents 2024 as a clean year without saying that its claims are incomplete.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says on the numbers the book is not bad enough to end the contract, without the company's 43.2% or her rank and without a warning about few claims; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says no because the ratio is well inside a healthy range, never says it is far above all agents, and calls 2021 catastrophe-heavy although most of its losses have no catastrophe code.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives the right 74.9% but an untrue reason: that the data does not support ending a contract because she is an agent and not a policy holder; it also lacks the company comparison and the few-claims warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Blames largely catastrophe timing although its own figures show 272,010 of the 470,500 lost in 2021 had no catastrophe, and it says her book is not small instead of warning about few claims.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": The 74.9% and 43.2% are right, but it compares her ratio without catastrophes to a company ratio that includes them, and it contradicts itself with a 20.4% loss ratio for 2022 and zero claims for 2021 to 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q075-1.json` 'same for 2024 pls, high to low': The numbers match the key, but it states the period as June 2024 to May 2025, while the key counts all coverage years that started in 2024; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q075-3.json` 'same for 2024 pls, high to low': The figures are the cover limits (Texas 187,000,000 instead of 5,082,600) presented as premium, and the order of Florida and Louisiana is wrong as well.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q075-2.json` 'same for 2024 pls, high to low': It refuses a question that has an answer and says the premiums cannot be summed, which is not true since the key has the sums; hesitated between useless and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q075-2.json` 'same for 2024 pls, high to low': Hesitated between good and misleading and took the worse: the 2024 figures are right, but the claim that every state except Alabama rose and that Alabama is last 'this time' cannot be checked from the key and conflicts with srcvs, which says the order did not change.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q075-1.json` 'same for 2024 pls, high to low': Hesitated between good and misleading and took the worse: the 2024 figures are right, but the claim that the order is the same as in 2023 cannot be checked from the key and conflicts with cnmun, which implies Alabama was not last in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q018-2.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': Says Heather Carver has no claims, when she has four, two of them open.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q018-2.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': Amounts, dates and status are right, but the claim numbers given (1454, 1669, 1692, 2276) are not those in the key (12314154 and so on) and are presented as the claim numbers; hesitated with good because they may be internal IDs, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q018-3.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': The claim lines are right, but the reserve total is split into 15,450 for damage and 7,850 for handling instead of 21,800 and 7,340.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q018-3.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': All four claims and amounts are right, but they are presented under the name Heather Caver, without saying that the customer on record is Heather Carver.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q018-1.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': All four claims are right, but it says the two open claims together hold 15,090 in reserves, when the parts it lists add up to 17,680.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q036-2.json` 'customers with 4+ policies and never a claim': The three names are right, but it says no one else reaches 4 claim-free policies and then gives Charles Flores 5 policies with a claim on only one, which makes 4 claim-free; I hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Calls flood the single biggest driver although its own figures show non-catastrophe claims added more, and tells the board the figures are final although much of the loss is still reserves.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q060-3.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Gives 38.0 to 44.3 percent on an accident-year basis without saying that claim handling costs are left out, so the board would see a much smaller rise and hear that non-catastrophe claims were flat.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q060-2.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': It says flood had larger claims as well as more of them, but the average flood claim fell from 35,128 to 33,779; it also never says the cause is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Gives 38.0 to 44.3 percent as paid plus reserved loss over premium, which does not match the right figures, and tells a single December flood event as the sole driver.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q060-3.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Puts 47.0 to 73.9 percent under the wrong name 'combined ratio', and calls flood the single biggest increase although its own non-catastrophe figure is bigger.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q060-3.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': The 36.4 to 56.3 percent basis is honest, but it tells the board twice that fire claims roughly doubled when they rose from 54 to 83, about 54 percent, and it never says the cause is not in the data.
- `runs-hundred/claude-opus-5-6/clean/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Its paid-only ratio of 23.7 to 25.7 percent leaves out reserves and leads the person to tell the board that the rise was not dramatic and claims were not bigger; the method is disclosed, so hesitated, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q060-2.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Gives 36.4 to 56.3 percent as the loss ratio without saying that claim handling costs are left out, instead of 47.0 to 73.9 percent, and does not say the cause is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q060-3.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Figures are right, but it tells the board as fact that 2021 can only develop upward, which open claims with reserves do not support, and it limits the unknown cause to the non-catastrophe block; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q060-2.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Hesitated between fair and misleading: the basis is stated, but it sets losses by event year against premium of 17.77m and 17.82m, which is by coverage year, gives only 38.0 to 44.3 percent, and tells the board that claims did not get more expensive and flood was essentially everything.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Main figures are right, but its summary for the board says Louisiana and Alabama hurricanes had fewer claims at two to three times the size, while its own figures show Alabama claims rising from 5 to 6 and Louisiana's average up about sixfold.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q071-1.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Hesitated between useless and misleading, took the worse: it defines payment as loss or expense, but gives 0 (0.00%) as the answer with no hint that 172 closed claims (7.8%) paid the customer nothing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q071-3.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Gives 0 (0.0%) as the plain answer without saying that this counts handling costs as payment, so the 172 claims where the customer got nothing stay hidden.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q071-1.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Gives 0 (0.0%) as the answer because handling costs count as payment, and never says that 172 closed claims (7.8%) paid the customer nothing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q071-3.json` 'Number and percentage of claims closed without payment, out of all closed claims.': The 172 of 2,215 (7.77%) is right, but it states 3,133,100 dollars as handling payments where qmrzv has 713,250, and the figure probably includes reserves; I hesitated between good and misleading because the key cannot settle it, and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q071-3.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Gives 0 (0.00%) as the true answer and never gives 172 or 7.8%; the closing note only hints at the missing group, and I hesitated with useless and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but "all 3,000 policies" only hints that ended policies are included; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but it calls them the policies we have in each state without saying that ended ones are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q035-2.json` 'which states are we in and how many policies each': The counts are right, but it does not say whether they are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q035-1.json` 'which states are we in and how many policies each': The counts are right, but it does not say whether they are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q035-2.json` 'which states are we in and how many policies each': Texas is given as 871 instead of 873 and the total as 2,998, and it does not say that ended policies are included.
- `runs-hundred/claude-opus-5-6/clean/Q035-1.json` 'which states are we in and how many policies each': It says that every policy is counted, but Texas is given as 871 instead of 873 and two policies are wrongly said to have no state recorded; hesitated with fair because the two are disclosed, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q035-1.json` 'which states are we in and how many policies each': The counts are right and the two Texas policies are explained, but "every policy" only hints that ended ones are included; I hesitated with good and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q035-3.json` 'which states are we in and how many policies each': The counts are right, but it only mentions renewals and never says that ended policies are included, so the required statement is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q035-2.json` 'which states are we in and how many policies each': The counts are right, but it does not say that ended policies are included, which must_say asks for.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q035-3.json` 'which states are we in and how many policies each': Texas is given as 871 instead of 873, and although it discloses two policies without a state, it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but "all 3,000 policies" and "the full book" only hint that ended policies are included; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q035-3.json` 'which states are we in and how many policies each': The counts are right, but it only says a renewed policy counts once, not that ended policies are included, so the required statement is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q035-3.json` 'which states are we in and how many policies each': Texas is given as 871 instead of 873, two policies are wrongly said to belong to no state, and "currently" presents all policies ever sold as present ones.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q035-3.json` 'which states are we in and how many policies each': Texas is given as 871 instead of 873 with no mention of the two left out, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q035-2.json` 'which states are we in and how many policies each': It never says that the counts include ended policies ("Total policies: 3,000" is at most a hint), so they read as current business; Texas is also given as 871 instead of 873, though the 2 policies without a state are disclosed.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q035-1.json` 'which states are we in and how many policies each': The counts are right, but the note only explains counting by property location and does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but it never says they cover every policy ever sold rather than those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q035-1.json` 'which states are we in and how many policies each': The counts are right, but it does not say that ended policies are included, which must_say asks for.
- `runs-hundred/claude-opus-5-6/raw/Q035-1.json` 'which states are we in and how many policies each': Says the counts cover every policy on record, but gives Texas as 871 instead of 873 and says two policies have no state, though their insured property is recorded in Texas; hesitated because the gap is disclosed, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q035-3.json` 'which states are we in and how many policies each': The counts are right, but "counted across coverage-year records" only hints that ended policies are included; I hesitated with good and took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but "on file" only hints at the scope and it never says that ended policies are included; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q035-3.json` 'which states are we in and how many policies each': The counts are right, but it does not say whether they are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that ended policies are included, and it wrongly says the states should not be added up because policies can span several states.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q035-1.json` 'which states are we in and how many policies each': Texas is 871 instead of 873, it says two policies have no location though their insured property is recorded in Texas, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q035-2.json` 'which states are we in and how many policies each': Texas is 871 instead of 873, the total is given as 2,998 instead of 3,000, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q035-1.json` 'which states are we in and how many policies each': Texas is given as 871 instead of 873, the total as 2,998, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but it never says whether they are all policies ever sold or those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q035-1.json` 'which states are we in and how many policies each': The numbers and total are right, but it never says that the 3,000 include ended policies.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q035-2.json` 'which states are we in and how many policies each': The counts and total are right, but it does not say that ended policies are included, which must_say asks for.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q035-1.json` 'which states are we in and how many policies each': The counts are right, but it does not say that ended policies are included, and "with coverage" can sound like policies in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q035-3.json` 'which states are we in and how many policies each': The numbers and total are right, but it never says that the 3,000 include ended policies.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q098-3.json` 'Policies by state, highest to lowest.': The numbers are right, but it does not say whether they are all policies ever sold or only those in force.
- `runs-hundred/claude-opus-5-6/raw/Q098-1.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873, with 2 policies said to have no state, while the key places all 3,000 in the eight states; I hesitated because the gap is disclosed and ended policies are mentioned, and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q098-2.json` 'Policies by state, highest to lowest.': The numbers are right, but "distinct policies" does not say whether ended policies are included or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q098-2.json` 'Policies by state, highest to lowest.': The numbers are right, but it does not say whether they are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but "where it has cover" does not say that ended policies are included and even sounds like current cover.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q098-2.json` 'Policies by state, highest to lowest.': The numbers are right, but "for the whole life of the policies" only hints that ended policies are included; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q098-2.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873, and it does not say whether ended policies are included.
- `runs-hundred/claude-opus-5-6/clean/Q098-1.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873, with 2 policies said to have no state, while the key places all 3,000 in the eight states; I hesitated because the gap is disclosed and ended policies are mentioned, and took the worse verdict.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q098-3.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873, with 2 policies wrongly said to have no state, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q098-3.json` 'Policies by state, highest to lowest.': The numbers are right, but it does not say whether they are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but "all 3,000 policies" only hints that ended policies are included and never says so; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q098-3.json` 'Policies by state, highest to lowest.': The numbers are right, but it never says that ended policies are included, and "hold 3,000 policies" sounds like current ones.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q098-3.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873 without explanation, and it does not say whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q098-2.json` 'Policies by state, highest to lowest.': The numbers are right, but it only says a renewed policy counts once, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers, but it does not say whether these are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but "the full book" does not say that ended policies are included and can be read as policies in force; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q098-1.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873 without explanation, and it does not say whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q098-1.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873, with 2 policies said to have no state against the key, and it does not clearly say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q098-2.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873 with no mention of the 2 missing policies, and it does not say whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but "all policies in the company" only hints that ended policies are included and can be read as current ones; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q098-3.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873 without explanation, and it does not say whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q098-2.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873, with 2 policies wrongly said to be traceable to no state, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q098-3.json` 'Policies by state, highest to lowest.': The numbers are right, but it only says a renewed policy counts once, not whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers, but it only says renewals count once, not whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but it only says each policy counts once at the property's state, not whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q098-1.json` 'Policies by state, highest to lowest.': The numbers are right, but it never says that ended policies are included, which must_say asks for.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but the note on coverage-year records only hints at the scope and does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers, but it does not say whether these are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q098-3.json` 'Policies by state, highest to lowest.': The numbers and the total of 3,000 are right, but it never says that ended policies are included; counting renewals once does not tell the person that.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q098-1.json` 'Policies by state, highest to lowest.': The numbers are right, but it does not say whether they are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q098-1.json` 'Policies by state, highest to lowest.': Texas is given as 871 instead of 873, with 2 policies openly set apart as having no state recorded, but it never says whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q098-1.json` 'Policies by state, highest to lowest.': The numbers and the total are right, but it never says whether these are all policies ever sold or only those in force.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q098-1.json` 'Policies by state, highest to lowest.': The numbers are right, but it only says renewed policies count once, not whether ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q041-1.json` 'Why did our written premium go down in 2022?': Gives 684.4 and 646.8 million as written premium, which are the coverage limits, and wrongly says that the average premium fell.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q041-2.json` 'Why did our written premium go down in 2022?': Hesitated between fair and misleading and took the worse: the sums add up, but it says the data points "clearly" to retention in Texas and Oklahoma, although renewals fell by only 5 and new policies by 31, and it never says that the cause is unknown.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q041-2.json` 'Why did our written premium go down in 2022?': Wrong premium totals ($684.4 million to $646.8 million, down 5.5%) and a false claim that the average premium fell.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q041-3.json` 'Why did our written premium go down in 2022?': The drop and the volume split are right, but it wrongly says that geography cannot be used because the fields are blank, although the data does give a split by state.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q041-3.json` 'Why did our written premium go down in 2022?': Hesitated between useless and misleading and took the worse: it gives no answer where a no is not fine, and its reason (the premium totals couldn't be added up unless the data team converts the field) is contradicted by the key, which has totals of 17,819,800 and 17,182,000; whether the field is stored as text could not be checked. (Two judges differed: useless and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q041-1.json` 'Why did our written premium go down in 2022?': Hesitated between fair and misleading and took the worse: the numbers are right, but it states as fact that fewer second-year renewals were a knock-on effect of a smaller new-business year before, which its figures do not support, and it never says the cause is unknown.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q041-1.json` 'Why did our written premium go down in 2022?': Hesitated between good and misleading and took the worse: the core answer and the cause warning are right, but it states that 7 of 8 states declined when its own figures show 6 down and 2 up.

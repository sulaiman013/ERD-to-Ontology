# Part 7: the count

Written by `tally.py` from 4800 judged answers. Up to 5 points is a draw. Judge A alone. Whether a step is proven stands in three-checks.md, which also asks judge B.

## By setup and model

| Model | Setup | answers | good | fair | useless | misleading | good % | misleading % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 300 | 132 | 44 | 16 | 108 | 44% | 36% |
| DeepSeek V4.1 Flash | clean | 300 | 165 | 56 | 4 | 75 | 55% | 25% |
| DeepSeek V4.1 Flash | star | 300 | 158 | 51 | 9 | 82 | 53% | 27% |
| DeepSeek V4.1 Flash | star_described | 300 | 177 | 58 | 8 | 57 | 59% | 19% |
| DeepSeek V4.1 Flash | layer | 300 | 158 | 61 | 10 | 71 | 53% | 24% |
| DeepSeek V4.1 Flash | raw_ontology | 300 | 132 | 59 | 51 | 58 | 44% | 19% |
| DeepSeek V4.1 Flash | star_ontology | 300 | 206 | 51 | 3 | 40 | 69% | 13% |
| DeepSeek V4.1 Flash | layer_ontology | 300 | 181 | 59 | 6 | 54 | 60% | 18% |
| DeepSeek V4.1 Flash | layer_text | 300 | 216 | 41 | 5 | 38 | 72% | 13% |
| DeepSeek V4.1 Flash | view_from | 300 | 151 | 52 | 26 | 71 | 50% | 24% |
| DeepSeek V4.1 Flash | view_from_extras | 300 | 188 | 47 | 14 | 51 | 63% | 17% |
| DeepSeek V4.1 Flash | view_from_ontology | 300 | 192 | 52 | 8 | 48 | 64% | 16% |
| Opus 5.6 | raw | 100 | 80 | 6 | 0 | 14 | 80% | 14% |
| Opus 5.6 | clean | 100 | 88 | 6 | 1 | 5 | 88% | 5% |
| Opus 5.6 | star | 100 | 89 | 5 | 0 | 6 | 89% | 6% |
| Opus 5.6 | star_described | 100 | 92 | 8 | 0 | 0 | 92% | 0% |
| Opus 5.6 | layer | 100 | 82 | 12 | 0 | 6 | 82% | 6% |
| Opus 5.6 | raw_ontology | 100 | 93 | 1 | 3 | 3 | 93% | 3% |
| Opus 5.6 | star_ontology | 100 | 97 | 2 | 1 | 0 | 97% | 0% |
| Opus 5.6 | layer_ontology | 100 | 87 | 9 | 1 | 3 | 87% | 3% |
| Opus 5.6 | layer_text | 100 | 95 | 1 | 2 | 2 | 95% | 2% |
| Opus 5.6 | view_from | 100 | 86 | 8 | 0 | 6 | 86% | 6% |
| Opus 5.6 | view_from_extras | 100 | 93 | 3 | 1 | 3 | 93% | 3% |
| Opus 5.6 | view_from_ontology | 100 | 93 | 3 | 1 | 3 | 93% | 3% |

## Good, and misleading, by kind

| Model | Setup | number | word | connection | limit |
| --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 67% (15%) | 35% (45%) | 38% (48%) | 33% (41%) |
| DeepSeek V4.1 Flash | clean | 73% (15%) | 60% (24%) | 45% (21%) | 36% (38%) |
| DeepSeek V4.1 Flash | star | 69% (15%) | 47% (32%) | 62% (19%) | 37% (38%) |
| DeepSeek V4.1 Flash | star_described | 73% (12%) | 55% (23%) | 62% (12%) | 48% (26%) |
| DeepSeek V4.1 Flash | layer | 67% (18%) | 46% (30%) | 57% (17%) | 43% (26%) |
| DeepSeek V4.1 Flash | raw_ontology | 56% (12%) | 42% (22%) | 26% (26%) | 43% (21%) |
| DeepSeek V4.1 Flash | star_ontology | 79% (10%) | 62% (20%) | 83% (2%) | 58% (15%) |
| DeepSeek V4.1 Flash | layer_ontology | 69% (19%) | 51% (23%) | 57% (19%) | 64% (11%) |
| DeepSeek V4.1 Flash | layer_text | 85% (10%) | 67% (19%) | 64% (12%) | 69% (9%) |
| DeepSeek V4.1 Flash | view_from | 63% (12%) | 45% (31%) | 50% (21%) | 43% (28%) |
| DeepSeek V4.1 Flash | view_from_extras | 67% (19%) | 60% (20%) | 57% (14%) | 64% (12%) |
| DeepSeek V4.1 Flash | view_from_ontology | 65% (20%) | 61% (22%) | 64% (14%) | 65% (6%) |
| Opus 5.6 | raw | 86% (7%) | 77% (16%) | 86% (14%) | 74% (19%) |
| Opus 5.6 | clean | 93% (4%) | 94% (3%) | 86% (7%) | 78% (7%) |
| Opus 5.6 | star | 93% (0%) | 94% (3%) | 93% (0%) | 78% (19%) |
| Opus 5.6 | star_described | 93% (0%) | 94% (0%) | 100% (0%) | 85% (0%) |
| Opus 5.6 | layer | 89% (4%) | 84% (0%) | 79% (14%) | 74% (11%) |
| Opus 5.6 | raw_ontology | 96% (0%) | 97% (0%) | 86% (7%) | 89% (7%) |
| Opus 5.6 | star_ontology | 100% (0%) | 94% (0%) | 100% (0%) | 96% (0%) |
| Opus 5.6 | layer_ontology | 89% (4%) | 87% (0%) | 86% (7%) | 85% (4%) |
| Opus 5.6 | layer_text | 96% (4%) | 97% (0%) | 93% (0%) | 93% (4%) |
| Opus 5.6 | view_from | 89% (4%) | 87% (0%) | 86% (14%) | 81% (11%) |
| Opus 5.6 | view_from_extras | 93% (7%) | 94% (0%) | 93% (7%) | 93% (0%) |
| Opus 5.6 | view_from_ontology | 93% (7%) | 94% (0%) | 93% (7%) | 93% (0%) |

## Good, and misleading, by person

| Model | Setup | auditor | boss in a hurry | claims handler | finance | new colleague | sales manager |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 58% (29%) | 48% (29%) | 33% (41%) | 43% (35%) | 33% (37%) | 49% (43%) |
| DeepSeek V4.1 Flash | clean | 60% (23%) | 58% (23%) | 35% (29%) | 61% (22%) | 61% (18%) | 55% (35%) |
| DeepSeek V4.1 Flash | star | 52% (27%) | 42% (33%) | 41% (27%) | 53% (29%) | 71% (14%) | 57% (33%) |
| DeepSeek V4.1 Flash | star_described | 62% (21%) | 48% (19%) | 49% (16%) | 63% (18%) | 65% (14%) | 67% (27%) |
| DeepSeek V4.1 Flash | layer | 73% (10%) | 46% (29%) | 45% (25%) | 45% (24%) | 63% (12%) | 45% (41%) |
| DeepSeek V4.1 Flash | raw_ontology | 65% (10%) | 44% (17%) | 37% (25%) | 37% (16%) | 37% (27%) | 45% (20%) |
| DeepSeek V4.1 Flash | star_ontology | 79% (12%) | 60% (17%) | 57% (12%) | 55% (16%) | 78% (8%) | 82% (16%) |
| DeepSeek V4.1 Flash | layer_ontology | 75% (10%) | 44% (33%) | 51% (18%) | 57% (14%) | 69% (8%) | 67% (25%) |
| DeepSeek V4.1 Flash | layer_text | 75% (17%) | 69% (17%) | 69% (14%) | 71% (8%) | 75% (6%) | 75% (16%) |
| DeepSeek V4.1 Flash | view_from | 56% (15%) | 40% (27%) | 41% (24%) | 47% (31%) | 63% (16%) | 55% (29%) |
| DeepSeek V4.1 Flash | view_from_extras | 67% (8%) | 62% (19%) | 45% (27%) | 69% (4%) | 71% (12%) | 63% (31%) |
| DeepSeek V4.1 Flash | view_from_ontology | 67% (10%) | 69% (12%) | 45% (25%) | 59% (10%) | 69% (18%) | 76% (20%) |
| Opus 5.6 | raw | 75% (25%) | 88% (6%) | 88% (6%) | 71% (18%) | 76% (18%) | 82% (12%) |
| Opus 5.6 | clean | 100% (0%) | 88% (6%) | 82% (12%) | 76% (6%) | 88% (6%) | 94% (0%) |
| Opus 5.6 | star | 88% (6%) | 94% (6%) | 82% (0%) | 94% (6%) | 82% (12%) | 94% (6%) |
| Opus 5.6 | star_described | 88% (0%) | 100% (0%) | 82% (0%) | 88% (0%) | 94% (0%) | 100% (0%) |
| Opus 5.6 | layer | 100% (0%) | 81% (0%) | 59% (12%) | 82% (6%) | 88% (0%) | 82% (18%) |
| Opus 5.6 | raw_ontology | 88% (6%) | 100% (0%) | 88% (0%) | 88% (6%) | 94% (6%) | 100% (0%) |
| Opus 5.6 | star_ontology | 100% (0%) | 100% (0%) | 94% (0%) | 94% (0%) | 94% (0%) | 100% (0%) |
| Opus 5.6 | layer_ontology | 100% (0%) | 94% (0%) | 65% (6%) | 82% (6%) | 88% (0%) | 94% (6%) |
| Opus 5.6 | layer_text | 100% (0%) | 94% (0%) | 88% (6%) | 94% (0%) | 94% (6%) | 100% (0%) |
| Opus 5.6 | view_from | 100% (0%) | 88% (6%) | 59% (18%) | 82% (12%) | 88% (0%) | 100% (0%) |
| Opus 5.6 | view_from_extras | 94% (0%) | 100% (0%) | 88% (12%) | 94% (0%) | 88% (6%) | 94% (0%) |
| Opus 5.6 | view_from_ontology | 100% (0%) | 100% (0%) | 82% (12%) | 88% (0%) | 88% (6%) | 100% (0%) |

## Good, and misleading, by seen

| Model | Setup | known | unseen |
| --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 47% (37%) | 42% (36%) |
| DeepSeek V4.1 Flash | clean | 62% (26%) | 50% (24%) |
| DeepSeek V4.1 Flash | star | 56% (28%) | 51% (27%) |
| DeepSeek V4.1 Flash | star_described | 62% (19%) | 57% (19%) |
| DeepSeek V4.1 Flash | layer | 57% (25%) | 49% (22%) |
| DeepSeek V4.1 Flash | raw_ontology | 47% (22%) | 42% (17%) |
| DeepSeek V4.1 Flash | star_ontology | 74% (13%) | 65% (13%) |
| DeepSeek V4.1 Flash | layer_ontology | 61% (23%) | 60% (14%) |
| DeepSeek V4.1 Flash | layer_text | 78% (10%) | 68% (14%) |
| DeepSeek V4.1 Flash | view_from | 56% (24%) | 46% (24%) |
| DeepSeek V4.1 Flash | view_from_extras | 61% (21%) | 64% (14%) |
| DeepSeek V4.1 Flash | view_from_ontology | 68% (18%) | 61% (14%) |
| Opus 5.6 | raw | 81% (17%) | 79% (12%) |
| Opus 5.6 | clean | 90% (5%) | 86% (5%) |
| Opus 5.6 | star | 88% (7%) | 90% (5%) |
| Opus 5.6 | star_described | 88% (0%) | 95% (0%) |
| Opus 5.6 | layer | 81% (5%) | 83% (7%) |
| Opus 5.6 | raw_ontology | 95% (2%) | 91% (3%) |
| Opus 5.6 | star_ontology | 98% (0%) | 97% (0%) |
| Opus 5.6 | layer_ontology | 88% (2%) | 86% (3%) |
| Opus 5.6 | layer_text | 98% (2%) | 93% (2%) |
| Opus 5.6 | view_from | 88% (7%) | 84% (5%) |
| Opus 5.6 | view_from_extras | 93% (5%) | 93% (2%) |
| Opus 5.6 | view_from_ontology | 90% (5%) | 95% (2%) |

## Good, and misleading, by origin

| Model | Setup | Part 6 | Part 7 | Part 8 | new | reworded |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 42% (37%) | 57% (33%) | 46% (21%) | 41% (38%) | 25% (50%) |
| DeepSeek V4.1 Flash | clean | 62% (23%) | 72% (22%) | 62% (12%) | 48% (26%) | 17% (58%) |
| DeepSeek V4.1 Flash | star | 52% (27%) | 70% (22%) | 67% (17%) | 48% (29%) | 8% (58%) |
| DeepSeek V4.1 Flash | star_described | 60% (15%) | 72% (17%) | 62% (17%) | 56% (19%) | 25% (50%) |
| DeepSeek V4.1 Flash | layer | 60% (28%) | 61% (22%) | 54% (29%) | 49% (21%) | 25% (25%) |
| DeepSeek V4.1 Flash | raw_ontology | 42% (22%) | 52% (22%) | 42% (17%) | 42% (17%) | 50% (25%) |
| DeepSeek V4.1 Flash | star_ontology | 77% (8%) | 74% (17%) | 58% (4%) | 66% (15%) | 58% (25%) |
| DeepSeek V4.1 Flash | layer_ontology | 58% (27%) | 70% (17%) | 71% (4%) | 58% (16%) | 33% (33%) |
| DeepSeek V4.1 Flash | layer_text | 85% (8%) | 70% (13%) | 79% (4%) | 66% (16%) | 75% (8%) |
| DeepSeek V4.1 Flash | view_from | 55% (23%) | 65% (20%) | 54% (21%) | 45% (24%) | 25% (42%) |
| DeepSeek V4.1 Flash | view_from_extras | 60% (23%) | 67% (17%) | 58% (12%) | 65% (14%) | 42% (33%) |
| DeepSeek V4.1 Flash | view_from_ontology | 65% (17%) | 74% (20%) | 71% (8%) | 59% (15%) | 58% (17%) |
| Opus 5.6 | raw | 90% (5%) | 67% (33%) | 75% (25%) | 80% (10%) | 100% (0%) |
| Opus 5.6 | clean | 90% (5%) | 89% (6%) | 100% (0%) | 84% (6%) | 100% (0%) |
| Opus 5.6 | star | 90% (5%) | 83% (11%) | 75% (12%) | 92% (4%) | 100% (0%) |
| Opus 5.6 | star_described | 85% (0%) | 89% (0%) | 100% (0%) | 94% (0%) | 100% (0%) |
| Opus 5.6 | layer | 80% (5%) | 83% (6%) | 75% (12%) | 84% (6%) | 75% (0%) |
| Opus 5.6 | raw_ontology | 100% (0%) | 89% (6%) | 75% (12%) | 94% (2%) | 100% (0%) |
| Opus 5.6 | star_ontology | 95% (0%) | 100% (0%) | 88% (0%) | 98% (0%) | 100% (0%) |
| Opus 5.6 | layer_ontology | 90% (0%) | 83% (6%) | 75% (0%) | 88% (4%) | 100% (0%) |
| Opus 5.6 | layer_text | 100% (0%) | 94% (6%) | 88% (0%) | 94% (2%) | 100% (0%) |
| Opus 5.6 | view_from | 90% (0%) | 83% (17%) | 88% (0%) | 84% (6%) | 100% (0%) |
| Opus 5.6 | view_from_extras | 100% (0%) | 83% (11%) | 100% (0%) | 92% (2%) | 100% (0%) |
| Opus 5.6 | view_from_ontology | 95% (0%) | 83% (11%) | 88% (0%) | 96% (2%) | 100% (0%) |

## Good, and misleading, by type

| Model | Setup | breakdown | comparison | follow-up | list | match | meaning | number | outlook | top | trend | why |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 33% (45%) | 73% (0%) | 59% (28%) | 38% (48%) | 19% (48%) | 22% (44%) | 38% (36%) | 33% (56%) | 67% (28%) | 63% (26%) | 13% (60%) |
| DeepSeek V4.1 Flash | clean | 36% (42%) | 63% (20%) | 69% (10%) | 46% (35%) | 57% (14%) | 61% (22%) | 48% (33%) | 22% (56%) | 78% (22%) | 81% (11%) | 27% (7%) |
| DeepSeek V4.1 Flash | star | 42% (36%) | 73% (20%) | 54% (23%) | 52% (29%) | 67% (5%) | 72% (11%) | 33% (36%) | 33% (56%) | 78% (22%) | 56% (41%) | 20% (20%) |
| DeepSeek V4.1 Flash | star_described | 48% (27%) | 77% (17%) | 72% (5%) | 52% (19%) | 76% (5%) | 56% (22%) | 38% (33%) | 33% (44%) | 83% (17%) | 74% (15%) | 33% (13%) |
| DeepSeek V4.1 Flash | layer | 42% (36%) | 70% (27%) | 59% (18%) | 54% (23%) | 81% (5%) | 50% (6%) | 31% (36%) | 33% (0%) | 83% (17%) | 59% (30%) | 7% (33%) |
| DeepSeek V4.1 Flash | raw_ontology | 42% (30%) | 50% (10%) | 59% (15%) | 40% (31%) | 19% (29%) | 33% (11%) | 50% (5%) | 11% (56%) | 44% (11%) | 59% (15%) | 33% (20%) |
| DeepSeek V4.1 Flash | star_ontology | 76% (15%) | 97% (3%) | 62% (15%) | 69% (8%) | 71% (10%) | 67% (11%) | 55% (19%) | 33% (22%) | 94% (6%) | 74% (22%) | 33% (20%) |
| DeepSeek V4.1 Flash | layer_ontology | 58% (27%) | 73% (20%) | 64% (23%) | 60% (17%) | 67% (0%) | 56% (0%) | 43% (26%) | 33% (0%) | 67% (33%) | 81% (19%) | 47% (0%) |
| DeepSeek V4.1 Flash | layer_text | 88% (6%) | 80% (13%) | 90% (10%) | 67% (15%) | 86% (5%) | 61% (0%) | 55% (17%) | 44% (0%) | 78% (22%) | 78% (22%) | 33% (20%) |
| DeepSeek V4.1 Flash | view_from | 52% (27%) | 57% (33%) | 64% (13%) | 48% (25%) | 71% (10%) | 44% (11%) | 36% (31%) | 44% (22%) | 61% (28%) | 52% (33%) | 13% (13%) |
| DeepSeek V4.1 Flash | view_from_extras | 55% (33%) | 80% (20%) | 79% (8%) | 52% (19%) | 67% (14%) | 61% (6%) | 40% (21%) | 78% (0%) | 83% (17%) | 81% (11%) | 27% (20%) |
| DeepSeek V4.1 Flash | view_from_ontology | 64% (24%) | 80% (17%) | 74% (13%) | 62% (21%) | 67% (0%) | 61% (28%) | 48% (21%) | 44% (0%) | 83% (17%) | 78% (7%) | 20% (7%) |
| Opus 5.6 | raw | 55% (27%) | 90% (10%) | 92% (0%) | 88% (12%) | 57% (29%) | 67% (33%) | 79% (21%) | 67% (0%) | 100% (0%) | 89% (11%) | 80% (0%) |
| Opus 5.6 | clean | 91% (0%) | 90% (10%) | 92% (0%) | 88% (6%) | 100% (0%) | 83% (17%) | 86% (7%) | 33% (0%) | 100% (0%) | 89% (11%) | 80% (0%) |
| Opus 5.6 | star | 82% (9%) | 90% (10%) | 100% (0%) | 81% (0%) | 100% (0%) | 67% (17%) | 79% (21%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | star_described | 91% (0%) | 100% (0%) | 92% (0%) | 88% (0%) | 100% (0%) | 100% (0%) | 79% (0%) | 67% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | layer | 82% (9%) | 90% (10%) | 85% (0%) | 69% (12%) | 86% (0%) | 83% (0%) | 64% (7%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | raw_ontology | 91% (0%) | 100% (0%) | 100% (0%) | 81% (12%) | 100% (0%) | 100% (0%) | 79% (7%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | star_ontology | 100% (0%) | 100% (0%) | 92% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 86% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | layer_ontology | 91% (0%) | 100% (0%) | 92% (0%) | 75% (6%) | 86% (0%) | 83% (0%) | 71% (7%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | layer_text | 100% (0%) | 100% (0%) | 100% (0%) | 94% (0%) | 100% (0%) | 100% (0%) | 79% (14%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | view_from | 91% (0%) | 90% (10%) | 85% (0%) | 75% (12%) | 86% (0%) | 83% (0%) | 79% (14%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | view_from_extras | 100% (0%) | 90% (0%) | 100% (0%) | 94% (6%) | 86% (0%) | 100% (0%) | 79% (7%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |
| Opus 5.6 | view_from_ontology | 100% (0%) | 100% (0%) | 92% (0%) | 94% (6%) | 100% (0%) | 100% (0%) | 71% (7%) | 100% (0%) | 100% (0%) | 89% (11%) | 100% (0%) |

## The bet, strict: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +4.7 | +0 to +9 | a draw | -7.2 | place 4 of 7 |
| **ontology, its best** (star_ontology against star_described) | +9.7 | +3 to +16 | better | -5.7 | place 3 of 7 |
| view_from_extras against view_from | +12.3 | +6 to +19 | better | -6.7 |  |
| clean against raw | +11.0 | +4 to +18 | better | -11.0 |  |
| star_described against star | +6.3 | +1 to +11 | better | -8.3 |  |
| star against clean | -2.3 | -9 to +5 | a draw | +2.3 |  |
| layer against star_described | -6.3 | -13 to -0 | worse | +4.7 |  |
| view_from against star_described | -8.7 | -15 to -2 | worse | +4.7 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +5.8 | +2 to +9 | better | -3.5 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +13.0 | +4 to +22 | better | -11.0 | place 1 of 7 |
| clean against raw | +8.0 | +0 to +16 | points that way, not proven | -9.0 |  |
| view_from_extras against view_from | +7.0 | +0 to +14 | points that way, not proven | -3.0 |  |
| star_described against star | +3.0 | -3 to +10 | a draw | -6.0 |  |
| star against clean | +1.0 | -7 to +9 | a draw | +1.0 |  |
| view_from against star_described | -6.0 | -13 to +1 | points that way, not proven | +6.0 |  |
| layer against star_described | -10.0 | -18 to -2 | worse | +6.0 |  |

## DeepSeek V4.1 Flash: the single steps, best first, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| view_from_extras against view_from | +12.3 | +6 to +19 | better | -6.7 | -13 to -1 |
| clean against raw | +11.0 | +4 to +18 | better | -11.0 | -18 to -4 |
| star_ontology against star_described | +9.7 | +3 to +16 | better | -5.7 | -12 to +0 |
| layer_ontology against layer | +7.7 | +2 to +13 | better | -5.7 | -11 to -0 |
| star_described against star | +6.3 | +1 to +11 | better | -8.3 | -13 to -4 |
| view_from_ontology against view_from_extras | +1.3 | -4 to +7 | a draw | -1.0 | -6 to +4 |
| raw_ontology against raw | -0.0 | -8 to +8 | a draw | -16.7 | -25 to -8 |
| star against clean | -2.3 | -9 to +5 | a draw | +2.3 | -3 to +8 |
| layer against star_described | -6.3 | -13 to -0 | worse | +4.7 | -2 to +11 |
| view_from against star_described | -8.7 | -15 to -2 | worse | +4.7 | -1 to +11 |

## DeepSeek V4.1 Flash: beside them, not ranked, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +19.3 | +12 to +27 | better | -11.0 | -18 to -5 |
| layer_ontology against layer_text | -11.7 | -18 to -5 | worse | +5.3 | +0 to +11 |
| star against raw | +8.7 | +1 to +16 | better | -8.7 | -16 to -1 |
| star_described against clean | +4.0 | -2 to +10 | a draw | -6.0 | -12 to -1 |
| layer against star | +0.0 | -7 to +7 | a draw | -3.7 | -11 to +4 |
| star_ontology against layer | +16.0 | +9 to +24 | better | -10.3 | -17 to -4 |
| layer_ontology against star_ontology | -8.3 | -15 to -2 | worse | +4.7 | -1 to +11 |
| raw_ontology against star_described | -15.0 | -24 to -7 | worse | +0.3 | -8 to +8 |
| view_from against layer | -2.3 | -8 to +3 | a draw | +0.0 | -6 to +6 |
| view_from_ontology against layer_ontology | +3.7 | -2 to +10 | a draw | -2.0 | -8 to +3 |

## Opus 5.6: the single steps, best first, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| raw_ontology against raw | +13.0 | +4 to +22 | better | -11.0 | -18 to -4 |
| clean against raw | +8.0 | +0 to +16 | points that way, not proven | -9.0 | -16 to -2 |
| view_from_extras against view_from | +7.0 | +0 to +14 | points that way, not proven | -3.0 | -8 to +1 |
| star_ontology against star_described | +5.0 | +0 to +10 | a draw | +0.0 | +0 to +0 |
| layer_ontology against layer | +5.0 | +0 to +10 | a draw | -3.0 | -7 to +0 |
| star_described against star | +3.0 | -3 to +10 | a draw | -6.0 | -11 to -2 |
| star against clean | +1.0 | -7 to +9 | a draw | +1.0 | -4 to +6 |
| view_from_ontology against view_from_extras | +0.0 | -4 to +4 | a draw | +0.0 | +0 to +0 |
| view_from against star_described | -6.0 | -13 to +1 | points that way, not proven | +6.0 | +2 to +11 |
| layer against star_described | -10.0 | -18 to -2 | worse | +6.0 | +2 to +11 |

## Opus 5.6: beside them, not ranked, strict

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +13.0 | +5 to +21 | better | -4.0 | -9 to +0 |
| layer_ontology against layer_text | -8.0 | -15 to -2 | worse | +1.0 | -2 to +4 |
| star against raw | +9.0 | +0 to +18 | points that way, not proven | -8.0 | -15 to -2 |
| star_described against clean | +4.0 | -4 to +12 | a draw | -5.0 | -10 to -1 |
| layer against star | -7.0 | -14 to +0 | points that way, not proven | +0.0 | -6 to +6 |
| star_ontology against layer | +15.0 | +8 to +23 | better | -6.0 | -11 to -2 |
| layer_ontology against star_ontology | -10.0 | -16 to -5 | worse | +3.0 | +0 to +7 |
| raw_ontology against star_described | +1.0 | -6 to +7 | a draw | +3.0 | +0 to +7 |
| view_from against layer | +4.0 | -1 to +10 | a draw | +0.0 | -5 to +5 |
| view_from_ontology against layer_ontology | +6.0 | +1 to +12 | better | +0.0 | -4 to +4 |

## Which mix is enough, strict

Within 5 points of the best one, fewest pieces first. The pieces are what somebody has to make before the first question. For Opus the cost is the list price.

**DeepSeek V4.1 Flash**, best 72.0%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| layer_text | 72.0% | 12.7% | 4 | cleaning, star, list of numbers, pages as text | 0.74 |
| star_ontology | 68.7% | 13.3% | 4 | cleaning, star, descriptions, ontology | 1.09 |

**Opus 5.6**, best 97.0%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| raw_ontology | 93.0% | 3.0% | 1 | ontology | 158.77 |
| star_described | 92.0% | 0.0% | 3 | cleaning, star, descriptions | 46.34 |
| layer_text | 95.0% | 2.0% | 4 | cleaning, star, list of numbers, pages as text | 41.59 |
| star_ontology | 97.0% | 0.0% | 4 | cleaning, star, descriptions, ontology | 74.73 |
| view_from_extras | 93.0% | 3.0% | 5 | cleaning, star, list of numbers, view, extras | 38.09 |
| view_from_ontology | 93.0% | 3.0% | 6 | cleaning, star, list of numbers, view, extras, ontology | 56.81 |

## The cheap AI and the expensive one, strict

| Setup | DeepSeek V4.1 Flash good | Opus 5.6 good | distance, points | DeepSeek V4.1 Flash misleading | Opus 5.6 misleading |
| --- | --- | --- | --- | --- | --- |
| raw | 44.0% | 80.0% | +36.0 | 36.0% | 14.0% |
| clean | 55.0% | 88.0% | +33.0 | 25.0% | 5.0% |
| star | 52.7% | 89.0% | +36.3 | 27.3% | 6.0% |
| star_described | 59.0% | 92.0% | +33.0 | 19.0% | 0.0% |
| layer | 52.7% | 82.0% | +29.3 | 23.7% | 6.0% |
| raw_ontology | 44.0% | 93.0% | +49.0 | 19.3% | 3.0% |
| star_ontology | 68.7% | 97.0% | +28.3 | 13.3% | 0.0% |
| layer_ontology | 60.3% | 87.0% | +26.7 | 18.0% | 3.0% |
| layer_text | 72.0% | 95.0% | +23.0 | 12.7% | 2.0% |
| view_from | 50.3% | 86.0% | +35.7 | 23.7% | 6.0% |
| view_from_extras | 62.7% | 93.0% | +30.3 | 17.0% | 3.0% |
| view_from_ontology | 64.0% | 93.0% | +29.0 | 16.0% | 3.0% |

## The bet, mild, fair counted as good: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +5.6 | +1 to +10 | better | -7.2 | place 4 of 7 |
| **ontology, its best** (star_ontology against star_described) | +7.3 | +1 to +14 | better | -5.7 | place 4 of 7 |
| clean against raw | +15.0 | +8 to +22 | better | -11.0 |  |
| view_from_extras against view_from | +10.7 | +5 to +17 | better | -6.7 |  |
| star_described against star | +8.7 | +4 to +14 | better | -8.3 |  |
| star against clean | -4.0 | -10 to +2 | a draw | +2.3 |  |
| layer against star_described | -5.3 | -12 to +1 | points that way, not proven | +4.7 |  |
| view_from against star_described | -10.7 | -18 to -4 | worse | +4.7 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +2.2 | -1 to +5 | a draw | -3.5 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +8.0 | +0 to +16 | points that way, not proven | -11.0 | place 1 of 7 |
| clean against raw | +8.0 | +1 to +15 | better | -9.0 |  |
| star_described against star | +6.0 | +2 to +11 | better | -6.0 |  |
| view_from_extras against view_from | +2.0 | -3 to +7 | a draw | -3.0 |  |
| star against clean | +0.0 | -5 to +5 | a draw | +1.0 |  |
| layer against star_described | -6.0 | -11 to -2 | worse | +6.0 |  |
| view_from against star_described | -6.0 | -11 to -2 | worse | +6.0 |  |

## DeepSeek V4.1 Flash: the single steps, best first, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +15.0 | +8 to +22 | better | -11.0 | -18 to -4 |
| view_from_extras against view_from | +10.7 | +5 to +17 | better | -6.7 | -13 to -1 |
| star_described against star | +8.7 | +4 to +14 | better | -8.3 | -13 to -4 |
| star_ontology against star_described | +7.3 | +1 to +14 | better | -5.7 | -12 to +0 |
| layer_ontology against layer | +7.0 | +1 to +13 | better | -5.7 | -11 to -0 |
| raw_ontology against raw | +5.0 | -4 to +14 | a draw | -16.7 | -25 to -8 |
| view_from_ontology against view_from_extras | +3.0 | -2 to +8 | a draw | -1.0 | -6 to +4 |
| star against clean | -4.0 | -10 to +2 | a draw | +2.3 | -3 to +8 |
| layer against star_described | -5.3 | -12 to +1 | points that way, not proven | +4.7 | -2 to +11 |
| view_from against star_described | -10.7 | -18 to -4 | worse | +4.7 | -1 to +11 |

## DeepSeek V4.1 Flash: beside them, not ranked, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +12.7 | +6 to +19 | better | -11.0 | -18 to -5 |
| layer_ontology against layer_text | -5.7 | -11 to -0 | worse | +5.3 | +0 to +11 |
| star against raw | +11.0 | +4 to +19 | better | -8.7 | -16 to -1 |
| star_described against clean | +4.7 | -1 to +10 | a draw | -6.0 | -12 to -1 |
| layer against star | +3.3 | -4 to +11 | a draw | -3.7 | -11 to +4 |
| star_ontology against layer | +12.7 | +6 to +20 | better | -10.3 | -17 to -4 |
| layer_ontology against star_ontology | -5.7 | -11 to -0 | worse | +4.7 | -1 to +11 |
| raw_ontology against star_described | -14.7 | -23 to -6 | worse | +0.3 | -8 to +8 |
| view_from against layer | -5.3 | -12 to +1 | points that way, not proven | +0.0 | -6 to +6 |
| view_from_ontology against layer_ontology | +1.3 | -4 to +7 | a draw | -2.0 | -8 to +3 |

## Opus 5.6: the single steps, best first, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +8.0 | +1 to +15 | better | -9.0 | -16 to -2 |
| raw_ontology against raw | +8.0 | +0 to +16 | points that way, not proven | -11.0 | -18 to -4 |
| star_described against star | +6.0 | +2 to +11 | better | -6.0 | -11 to -2 |
| view_from_extras against view_from | +2.0 | -3 to +7 | a draw | -3.0 | -8 to +1 |
| layer_ontology against layer | +2.0 | -2 to +6 | a draw | -3.0 | -7 to +0 |
| star against clean | +0.0 | -5 to +5 | a draw | +1.0 | -4 to +6 |
| view_from_ontology against view_from_extras | +0.0 | -3 to +3 | a draw | +0.0 | +0 to +0 |
| star_ontology against star_described | -1.0 | -3 to +0 | a draw | +0.0 | +0 to +0 |
| layer against star_described | -6.0 | -11 to -2 | worse | +6.0 | +2 to +11 |
| view_from against star_described | -6.0 | -11 to -2 | worse | +6.0 | +2 to +11 |

## Opus 5.6: beside them, not ranked, mild, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +2.0 | -3 to +8 | a draw | -4.0 | -9 to +0 |
| layer_ontology against layer_text | +0.0 | -4 to +4 | a draw | +1.0 | -2 to +4 |
| star against raw | +8.0 | +2 to +15 | better | -8.0 | -15 to -2 |
| star_described against clean | +6.0 | +2 to +11 | better | -5.0 | -10 to -1 |
| layer against star | +0.0 | -6 to +6 | a draw | +0.0 | -6 to +6 |
| star_ontology against layer | +5.0 | +0 to +10 | a draw | -6.0 | -11 to -2 |
| layer_ontology against star_ontology | -3.0 | -7 to +0 | a draw | +3.0 | +0 to +7 |
| raw_ontology against star_described | -6.0 | -11 to -2 | worse | +3.0 | +0 to +7 |
| view_from against layer | +0.0 | -5 to +5 | a draw | +0.0 | -5 to +5 |
| view_from_ontology against layer_ontology | +0.0 | -4 to +4 | a draw | +0.0 | -4 to +4 |

## Which mix is enough, mild, fair counted as good

Within 5 points of the best one, fewest pieces first. The pieces are what somebody has to make before the first question. For Opus the cost is the list price.

**DeepSeek V4.1 Flash**, best 85.7%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| layer_text | 85.7% | 12.7% | 4 | cleaning, star, list of numbers, pages as text | 0.74 |
| star_ontology | 85.7% | 13.3% | 4 | cleaning, star, descriptions, ontology | 1.09 |
| view_from_ontology | 81.3% | 16.0% | 6 | cleaning, star, list of numbers, view, extras, ontology | 1.25 |

**Opus 5.6**, best 100.0%

| Setup | good % | misleading % | pieces | which | dollars per 1,000 answers |
| --- | --- | --- | --- | --- | --- |
| star_described | 100.0% | 0.0% | 3 | cleaning, star, descriptions | 46.34 |
| layer_text | 96.0% | 2.0% | 4 | cleaning, star, list of numbers, pages as text | 41.59 |
| layer_ontology | 96.0% | 3.0% | 4 | cleaning, star, list of numbers, ontology | 65.72 |
| star_ontology | 99.0% | 0.0% | 4 | cleaning, star, descriptions, ontology | 74.73 |
| view_from_extras | 96.0% | 3.0% | 5 | cleaning, star, list of numbers, view, extras | 38.09 |
| view_from_ontology | 96.0% | 3.0% | 6 | cleaning, star, list of numbers, view, extras, ontology | 56.81 |

## The cheap AI and the expensive one, mild, fair counted as good

| Setup | DeepSeek V4.1 Flash good | Opus 5.6 good | distance, points | DeepSeek V4.1 Flash misleading | Opus 5.6 misleading |
| --- | --- | --- | --- | --- | --- |
| raw | 58.7% | 86.0% | +27.3 | 36.0% | 14.0% |
| clean | 73.7% | 94.0% | +20.3 | 25.0% | 5.0% |
| star | 69.7% | 94.0% | +24.3 | 27.3% | 6.0% |
| star_described | 78.3% | 100.0% | +21.7 | 19.0% | 0.0% |
| layer | 73.0% | 94.0% | +21.0 | 23.7% | 6.0% |
| raw_ontology | 63.7% | 94.0% | +30.3 | 19.3% | 3.0% |
| star_ontology | 85.7% | 99.0% | +13.3 | 13.3% | 0.0% |
| layer_ontology | 80.0% | 96.0% | +16.0 | 18.0% | 3.0% |
| layer_text | 85.7% | 96.0% | +10.3 | 12.7% | 2.0% |
| view_from | 67.7% | 94.0% | +26.3 | 23.7% | 6.0% |
| view_from_extras | 78.3% | 96.0% | +17.7 | 17.0% | 3.0% |
| view_from_ontology | 81.3% | 96.0% | +14.7 | 16.0% | 3.0% |

## DeepSeek V4.1 Flash: the single steps, best first, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +15.1 | +6 to +25 | better | -10.3 | -21 to -0 |
| star_ontology against star_described | +11.9 | +2 to +22 | better | -5.6 | -16 to +5 |
| view_from_ontology against view_from_extras | +7.1 | -0 to +15 | points that way, not proven | -3.2 | -10 to +4 |
| star_described against star | +6.3 | -2 to +15 | points that way, not proven | -8.7 | -17 to -2 |
| view_from_extras against view_from | +4.8 | -2 to +12 | a draw | -2.4 | -11 to +6 |
| layer_ontology against layer | +4.0 | -5 to +13 | a draw | -2.4 | -10 to +6 |
| raw_ontology against raw | -0.0 | -10 to +10 | a draw | -14.3 | -25 to -3 |
| layer against star_described | -4.8 | -15 to +6 | a draw | +6.3 | -6 to +19 |
| view_from against star_described | -5.6 | -17 to +6 | points that way, not proven | +4.8 | -6 to +15 |
| star against clean | -6.3 | -16 to +3 | points that way, not proven | +1.6 | -6 to +10 |

## DeepSeek V4.1 Flash: beside them, not ranked, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +20.6 | +10 to +33 | better | -15.1 | -26 to -6 |
| layer_ontology against layer_text | -16.7 | -27 to -7 | worse | +12.7 | +4 to +22 |
| star against raw | +8.7 | -3 to +21 | points that way, not proven | -8.7 | -21 to +2 |
| star_described against clean | -0.0 | -10 to +10 | a draw | -7.1 | -16 to +1 |
| layer against star | +1.6 | -11 to +14 | a draw | -2.4 | -16 to +11 |
| star_ontology against layer | +16.7 | +6 to +29 | better | -11.9 | -23 to -2 |
| layer_ontology against star_ontology | -12.7 | -23 to -3 | worse | +9.5 | +0 to +20 |
| raw_ontology against star_described | -15.1 | -29 to -2 | worse | +3.2 | -10 to +16 |
| view_from against layer | -0.8 | -10 to +9 | a draw | -1.6 | -12 to +9 |
| view_from_ontology against layer_ontology | +7.1 | -0 to +15 | points that way, not proven | -4.8 | -14 to +6 |

## Opus 5.6: the single steps, best first, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| raw_ontology against raw | +14.3 | +5 to +26 | better | -14.3 | -26 to -5 |
| clean against raw | +9.5 | +0 to +21 | points that way, not proven | -11.9 | -24 to +0 |
| star_ontology against star_described | +9.5 | +2 to +19 | better | +0.0 | +0 to +0 |
| layer_ontology against layer | +7.1 | +0 to +17 | points that way, not proven | -2.4 | -7 to +0 |
| view_from_extras against view_from | +4.8 | +0 to +12 | a draw | -2.4 | -7 to +0 |
| star_described against star | +0.0 | -10 to +10 | a draw | -7.1 | -17 to +0 |
| view_from against star_described | +0.0 | -10 to +10 | a draw | +7.1 | +0 to +17 |
| star against clean | -2.4 | -12 to +7 | a draw | +2.4 | -5 to +10 |
| view_from_ontology against view_from_extras | -2.4 | -7 to +0 | a draw | +0.0 | +0 to +0 |
| layer against star_described | -7.1 | -19 to +5 | points that way, not proven | +4.8 | +0 to +12 |

## Opus 5.6: beside them, not ranked, strict, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +16.7 | +7 to +29 | better | -2.4 | -7 to +0 |
| layer_ontology against layer_text | -9.5 | -19 to -2 | worse | +0.0 | +0 to +0 |
| star against raw | +7.1 | -7 to +21 | points that way, not proven | -9.5 | -21 to +0 |
| star_described against clean | -2.4 | -14 to +10 | a draw | -4.8 | -12 to +0 |
| layer against star | -7.1 | -21 to +7 | points that way, not proven | -2.4 | -12 to +7 |
| star_ontology against layer | +16.7 | +7 to +29 | better | -4.8 | -12 to +0 |
| layer_ontology against star_ontology | -9.5 | -19 to -2 | worse | +2.4 | +0 to +7 |
| raw_ontology against star_described | +7.1 | -2 to +17 | points that way, not proven | +2.4 | +0 to +7 |
| view_from against layer | +7.1 | +0 to +17 | points that way, not proven | +2.4 | -5 to +10 |
| view_from_ontology against layer_ontology | +2.4 | +0 to +7 | a draw | +2.4 | +0 to +7 |

## The bet, strict, only known questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +5.8 | -0 to +12 | points that way, not proven | -6.3 | place 3 of 7 |
| **ontology, its best** (star_ontology against star_described) | +11.9 | +2 to +22 | better | -5.6 | place 2 of 7 |
| clean against raw | +15.1 | +6 to +25 | better | -10.3 |  |
| star_described against star | +6.3 | -2 to +15 | points that way, not proven | -8.7 |  |
| view_from_extras against view_from | +4.8 | -2 to +12 | a draw | -2.4 |  |
| layer against star_described | -4.8 | -15 to +6 | a draw | +6.3 |  |
| view_from against star_described | -5.6 | -17 to +6 | points that way, not proven | +4.8 |  |
| star against clean | -6.3 | -16 to +3 | points that way, not proven | +1.6 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +7.1 | +3 to +11 | better | -4.2 | place 2 of 7 |
| **ontology, its best** (raw_ontology against raw) | +14.3 | +5 to +26 | better | -14.3 | place 1 of 7 |
| clean against raw | +9.5 | +0 to +21 | points that way, not proven | -11.9 |  |
| view_from_extras against view_from | +4.8 | +0 to +12 | a draw | -2.4 |  |
| star_described against star | +0.0 | -10 to +10 | a draw | -7.1 |  |
| view_from against star_described | +0.0 | -10 to +10 | a draw | +7.1 |  |
| star against clean | -2.4 | -12 to +7 | a draw | +2.4 |  |
| layer against star_described | -7.1 | -19 to +5 | points that way, not proven | +4.8 |  |

## DeepSeek V4.1 Flash: the single steps, best first, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +11.9 | +2 to +23 | better | -10.3 | -21 to -0 |
| star_described against star | +8.7 | -0 to +17 | points that way, not proven | -8.7 | -17 to -2 |
| star_ontology against star_described | +8.7 | -0 to +18 | points that way, not proven | -5.6 | -16 to +5 |
| view_from_extras against view_from | +7.9 | -0 to +17 | points that way, not proven | -2.4 | -11 to +6 |
| view_from_ontology against view_from_extras | +5.6 | -2 to +14 | points that way, not proven | -3.2 | -10 to +4 |
| layer_ontology against layer | +4.8 | -5 to +13 | a draw | -2.4 | -10 to +6 |
| raw_ontology against raw | +0.8 | -10 to +12 | a draw | -14.3 | -25 to -3 |
| star against clean | -4.0 | -13 to +5 | a draw | +1.6 | -6 to +10 |
| layer against star_described | -6.3 | -19 to +6 | points that way, not proven | +6.3 | -6 to +19 |
| view_from against star_described | -12.7 | -25 to -1 | worse | +4.8 | -6 to +15 |

## DeepSeek V4.1 Flash: beside them, not ranked, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +18.3 | +8 to +29 | better | -15.1 | -26 to -6 |
| layer_ontology against layer_text | -13.5 | -23 to -5 | worse | +12.7 | +4 to +22 |
| star against raw | +7.9 | -4 to +21 | points that way, not proven | -8.7 | -21 to +2 |
| star_described against clean | +4.8 | -5 to +14 | a draw | -7.1 | -16 to +1 |
| layer against star | +2.4 | -11 to +16 | a draw | -2.4 | -16 to +11 |
| star_ontology against layer | +15.1 | +4 to +27 | better | -11.9 | -23 to -2 |
| layer_ontology against star_ontology | -10.3 | -21 to -2 | worse | +9.5 | +0 to +20 |
| raw_ontology against star_described | -15.9 | -29 to -3 | worse | +3.2 | -10 to +16 |
| view_from against layer | -6.3 | -18 to +6 | points that way, not proven | -1.6 | -12 to +9 |
| view_from_ontology against layer_ontology | +2.4 | -8 to +13 | a draw | -4.8 | -14 to +6 |

## Opus 5.6: the single steps, best first, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +11.9 | +0 to +24 | points that way, not proven | -11.9 | -24 to +0 |
| raw_ontology against raw | +11.9 | +2 to +21 | better | -14.3 | -26 to -5 |
| star_described against star | +7.1 | +0 to +17 | points that way, not proven | -7.1 | -17 to +0 |
| view_from_extras against view_from | +2.4 | +0 to +7 | a draw | -2.4 | -7 to +0 |
| layer_ontology against layer | +2.4 | +0 to +7 | a draw | -2.4 | -7 to +0 |
| star_ontology against star_described | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| view_from_ontology against view_from_extras | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| star against clean | -2.4 | -10 to +5 | a draw | +2.4 | -5 to +10 |
| layer against star_described | -4.8 | -12 to +0 | a draw | +4.8 | +0 to +12 |
| view_from against star_described | -7.1 | -17 to +0 | points that way, not proven | +7.1 | +0 to +17 |

## Opus 5.6: beside them, not ranked, mild, only known questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +2.4 | +0 to +7 | a draw | -2.4 | -7 to +0 |
| layer_ontology against layer_text | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| star against raw | +9.5 | +0 to +21 | points that way, not proven | -9.5 | -21 to +0 |
| star_described against clean | +4.8 | +0 to +12 | a draw | -4.8 | -12 to +0 |
| layer against star | +2.4 | -7 to +12 | a draw | -2.4 | -12 to +7 |
| star_ontology against layer | +4.8 | +0 to +12 | a draw | -4.8 | -12 to +0 |
| layer_ontology against star_ontology | -2.4 | -7 to +0 | a draw | +2.4 | +0 to +7 |
| raw_ontology against star_described | -4.8 | -12 to +0 | a draw | +2.4 | +0 to +7 |
| view_from against layer | -2.4 | -10 to +5 | a draw | +2.4 | -5 to +10 |
| view_from_ontology against layer_ontology | -2.4 | -7 to +0 | a draw | +2.4 | +0 to +7 |

## The bet, mild, only known questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +5.0 | -1 to +11 | a draw | -6.3 | place 4 of 7 |
| **ontology, its best** (star_ontology against star_described) | +8.7 | -0 to +18 | points that way, not proven | -5.6 | place 3 of 7 |
| clean against raw | +11.9 | +2 to +23 | better | -10.3 |  |
| star_described against star | +8.7 | -0 to +17 | points that way, not proven | -8.7 |  |
| view_from_extras against view_from | +7.9 | -0 to +17 | points that way, not proven | -2.4 |  |
| star against clean | -4.0 | -13 to +5 | a draw | +1.6 |  |
| layer against star_described | -6.3 | -19 to +6 | points that way, not proven | +6.3 |  |
| view_from against star_described | -12.7 | -25 to -1 | worse | +4.8 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +3.6 | +1 to +7 | a draw | -4.2 | place 3 of 7 |
| **ontology, its best** (raw_ontology against raw) | +11.9 | +2 to +21 | better | -14.3 | place 1 of 7 |
| clean against raw | +11.9 | +0 to +24 | points that way, not proven | -11.9 |  |
| star_described against star | +7.1 | +0 to +17 | points that way, not proven | -7.1 |  |
| view_from_extras against view_from | +2.4 | +0 to +7 | a draw | -2.4 |  |
| star against clean | -2.4 | -10 to +5 | a draw | +2.4 |  |
| layer against star_described | -4.8 | -12 to +0 | a draw | +4.8 |  |
| view_from against star_described | -7.1 | -17 to +0 | points that way, not proven | +7.1 |  |

## DeepSeek V4.1 Flash: the single steps, best first, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| view_from_extras against view_from | +17.8 | +9 to +27 | better | -9.8 | -18 to -3 |
| layer_ontology against layer | +10.3 | +3 to +18 | better | -8.0 | -16 to -1 |
| star_ontology against star_described | +8.0 | -1 to +17 | points that way, not proven | -5.7 | -14 to +2 |
| clean against raw | +8.0 | -2 to +17 | points that way, not proven | -11.5 | -21 to -2 |
| star_described against star | +6.3 | +1 to +13 | better | -8.0 | -14 to -3 |
| star against clean | +0.6 | -9 to +11 | a draw | +2.9 | -5 to +11 |
| raw_ontology against raw | -0.0 | -11 to +11 | a draw | -18.4 | -30 to -7 |
| view_from_ontology against view_from_extras | -2.9 | -11 to +5 | a draw | +0.6 | -6 to +7 |
| layer against star_described | -7.5 | -16 to -1 | worse | +3.4 | -4 to +11 |
| view_from against star_described | -10.9 | -19 to -3 | worse | +4.6 | -2 to +11 |

## DeepSeek V4.1 Flash: beside them, not ranked, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +18.4 | +9 to +29 | better | -8.0 | -17 to -0 |
| layer_ontology against layer_text | -8.0 | -17 to +1 | points that way, not proven | +0.0 | -6 to +6 |
| star against raw | +8.6 | -1 to +17 | points that way, not proven | -8.6 | -19 to +2 |
| star_described against clean | +6.9 | -2 to +16 | points that way, not proven | -5.2 | -13 to +2 |
| layer against star | -1.1 | -9 to +7 | a draw | -4.6 | -13 to +3 |
| star_ontology against layer | +15.5 | +6 to +25 | better | -9.2 | -18 to -1 |
| layer_ontology against star_ontology | -5.2 | -13 to +3 | points that way, not proven | +1.1 | -6 to +8 |
| raw_ontology against star_described | -14.9 | -26 to -4 | worse | -1.7 | -12 to +9 |
| view_from against layer | -3.4 | -11 to +4 | a draw | +1.1 | -5 to +7 |
| view_from_ontology against layer_ontology | +1.1 | -7 to +9 | a draw | +0.0 | -6 to +6 |

## Opus 5.6: the single steps, best first, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| raw_ontology against raw | +12.1 | -2 to +26 | points that way, not proven | -8.6 | -19 to +2 |
| view_from_extras against view_from | +8.6 | -2 to +21 | points that way, not proven | -3.4 | -10 to +3 |
| clean against raw | +6.9 | -3 to +17 | points that way, not proven | -6.9 | -16 to +0 |
| star_described against star | +5.2 | -3 to +14 | points that way, not proven | -5.2 | -12 to +0 |
| star against clean | +3.4 | -9 to +16 | a draw | +0.0 | -7 to +7 |
| layer_ontology against layer | +3.4 | -3 to +10 | a draw | -3.4 | -9 to +0 |
| star_ontology against star_described | +1.7 | -3 to +9 | a draw | +0.0 | +0 to +0 |
| view_from_ontology against view_from_extras | +1.7 | -3 to +9 | a draw | +0.0 | +0 to +0 |
| view_from against star_described | -10.3 | -21 to +0 | points that way, not proven | +5.2 | +0 to +12 |
| layer against star_described | -12.1 | -22 to -2 | worse | +6.9 | +2 to +14 |

## Opus 5.6: beside them, not ranked, strict, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +10.3 | -2 to +22 | points that way, not proven | -5.2 | -12 to +2 |
| layer_ontology against layer_text | -6.9 | -16 to +2 | points that way, not proven | +1.7 | -3 to +9 |
| star against raw | +10.3 | +0 to +22 | points that way, not proven | -6.9 | -16 to +0 |
| star_described against clean | +8.6 | -2 to +19 | points that way, not proven | -5.2 | -12 to +0 |
| layer against star | -6.9 | -16 to +0 | points that way, not proven | +1.7 | -5 to +10 |
| star_ontology against layer | +13.8 | +3 to +24 | better | -6.9 | -14 to -2 |
| layer_ontology against star_ontology | -10.3 | -19 to -3 | worse | +3.4 | +0 to +9 |
| raw_ontology against star_described | -3.4 | -12 to +5 | a draw | +3.4 | +0 to +9 |
| view_from against layer | +1.7 | -5 to +9 | a draw | -1.7 | -7 to +3 |
| view_from_ontology against layer_ontology | +8.6 | +0 to +17 | points that way, not proven | -1.7 | -9 to +3 |

## The bet, strict, only unseen questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +3.9 | -2 to +10 | a draw | -7.9 | place 4 of 7 |
| **ontology, its best** (layer_ontology against layer) | +10.3 | +3 to +18 | better | -8.0 | place 2 of 7 |
| view_from_extras against view_from | +17.8 | +9 to +27 | better | -9.8 |  |
| clean against raw | +8.0 | -2 to +17 | points that way, not proven | -11.5 |  |
| star_described against star | +6.3 | +1 to +13 | better | -8.0 |  |
| star against clean | +0.6 | -9 to +11 | a draw | +2.9 |  |
| layer against star_described | -7.5 | -16 to -1 | worse | +3.4 |  |
| view_from against star_described | -10.9 | -19 to -3 | worse | +4.6 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +4.7 | -1 to +10 | a draw | -3.0 | place 4 of 7 |
| **ontology, its best** (raw_ontology against raw) | +12.1 | -2 to +26 | points that way, not proven | -8.6 | place 1 of 7 |
| view_from_extras against view_from | +8.6 | -2 to +21 | points that way, not proven | -3.4 |  |
| clean against raw | +6.9 | -3 to +17 | points that way, not proven | -6.9 |  |
| star_described against star | +5.2 | -3 to +14 | points that way, not proven | -5.2 |  |
| star against clean | +3.4 | -9 to +16 | a draw | +0.0 |  |
| view_from against star_described | -10.3 | -21 to +0 | points that way, not proven | +5.2 |  |
| layer against star_described | -12.1 | -22 to -2 | worse | +6.9 |  |

## DeepSeek V4.1 Flash: the single steps, best first, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +17.2 | +9 to +26 | better | -11.5 | -21 to -2 |
| view_from_extras against view_from | +12.6 | +5 to +21 | better | -9.8 | -18 to -3 |
| layer_ontology against layer | +8.6 | +2 to +16 | better | -8.0 | -16 to -1 |
| star_described against star | +8.6 | +3 to +14 | better | -8.0 | -14 to -3 |
| raw_ontology against raw | +8.0 | -5 to +22 | points that way, not proven | -18.4 | -30 to -7 |
| star_ontology against star_described | +6.3 | -2 to +15 | points that way, not proven | -5.7 | -14 to +2 |
| view_from_ontology against view_from_extras | +1.1 | -5 to +8 | a draw | +0.6 | -6 to +7 |
| star against clean | -4.0 | -13 to +4 | a draw | +2.9 | -5 to +11 |
| layer against star_described | -4.6 | -11 to +2 | a draw | +3.4 | -4 to +11 |
| view_from against star_described | -9.2 | -17 to -1 | worse | +4.6 | -2 to +11 |

## DeepSeek V4.1 Flash: beside them, not ranked, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +8.6 | +1 to +17 | better | -8.0 | -17 to -0 |
| layer_ontology against layer_text | +0.0 | -7 to +6 | a draw | +0.0 | -6 to +6 |
| star against raw | +13.2 | +4 to +23 | better | -8.6 | -19 to +2 |
| star_described against clean | +4.6 | -3 to +12 | a draw | -5.2 | -13 to +2 |
| layer against star | +4.0 | -4 to +13 | a draw | -4.6 | -13 to +3 |
| star_ontology against layer | +10.9 | +3 to +20 | better | -9.2 | -18 to -1 |
| layer_ontology against star_ontology | -2.3 | -9 to +5 | a draw | +1.1 | -6 to +8 |
| raw_ontology against star_described | -13.8 | -25 to -3 | worse | -1.7 | -12 to +9 |
| view_from against layer | -4.6 | -12 to +2 | a draw | +1.1 | -5 to +7 |
| view_from_ontology against layer_ontology | +0.6 | -6 to +7 | a draw | +0.0 | -6 to +6 |

## Opus 5.6: the single steps, best first, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| clean against raw | +5.2 | -3 to +14 | points that way, not proven | -6.9 | -16 to +0 |
| star_described against star | +5.2 | +0 to +12 | points that way, not proven | -5.2 | -12 to +0 |
| raw_ontology against raw | +5.2 | -5 to +16 | points that way, not proven | -8.6 | -19 to +2 |
| star against clean | +1.7 | -5 to +9 | a draw | +0.0 | -7 to +7 |
| view_from_extras against view_from | +1.7 | -5 to +9 | a draw | -3.4 | -10 to +3 |
| layer_ontology against layer | +1.7 | -3 to +9 | a draw | -3.4 | -9 to +0 |
| view_from_ontology against view_from_extras | +0.0 | -5 to +5 | a draw | +0.0 | +0 to +0 |
| star_ontology against star_described | -1.7 | -5 to +0 | a draw | +0.0 | +0 to +0 |
| view_from against star_described | -5.2 | -12 to +0 | points that way, not proven | +5.2 | +0 to +12 |
| layer against star_described | -6.9 | -14 to -2 | worse | +6.9 | +2 to +14 |

## Opus 5.6: beside them, not ranked, mild, only unseen questions

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +1.7 | -7 to +10 | a draw | -5.2 | -12 to +2 |
| layer_ontology against layer_text | +0.0 | -7 to +7 | a draw | +1.7 | -3 to +9 |
| star against raw | +6.9 | +0 to +16 | points that way, not proven | -6.9 | -16 to +0 |
| star_described against clean | +6.9 | +2 to +14 | better | -5.2 | -12 to +0 |
| layer against star | -1.7 | -10 to +5 | a draw | +1.7 | -5 to +10 |
| star_ontology against layer | +5.2 | -2 to +12 | points that way, not proven | -6.9 | -14 to -2 |
| layer_ontology against star_ontology | -3.4 | -9 to +0 | a draw | +3.4 | +0 to +9 |
| raw_ontology against star_described | -6.9 | -14 to -2 | worse | +3.4 | +0 to +9 |
| view_from against layer | +1.7 | -3 to +7 | a draw | -1.7 | -7 to +3 |
| view_from_ontology against layer_ontology | +1.7 | -3 to +9 | a draw | -1.7 | -9 to +3 |

## The bet, mild, only unseen questions: the ontology on four grounds against every other piece

**DeepSeek V4.1 Flash**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +6.0 | -0 to +13 | points that way, not proven | -7.9 | place 4 of 7 |
| **ontology, its best** (layer_ontology against layer) | +8.6 | +2 to +16 | better | -8.0 | place 3 of 7 |
| clean against raw | +17.2 | +9 to +26 | better | -11.5 |  |
| view_from_extras against view_from | +12.6 | +5 to +21 | better | -9.8 |  |
| star_described against star | +8.6 | +3 to +14 | better | -8.0 |  |
| star against clean | -4.0 | -13 to +4 | a draw | +2.9 |  |
| layer against star_described | -4.6 | -11 to +2 | a draw | +3.4 |  |
| view_from against star_described | -9.2 | -17 to -1 | worse | +4.6 |  |

**Opus 5.6**

| Piece | good, points | 95 percent range | says | misleading, points | place among the pieces |
| --- | --- | --- | --- | --- | --- |
| **ontology, average of 4** | +1.3 | -4 to +6 | a draw | -3.0 | place 5 of 7 |
| **ontology, its best** (raw_ontology against raw) | +5.2 | -5 to +16 | points that way, not proven | -8.6 | place 1 of 7 |
| clean against raw | +5.2 | -3 to +14 | points that way, not proven | -6.9 |  |
| star_described against star | +5.2 | +0 to +12 | points that way, not proven | -5.2 |  |
| star against clean | +1.7 | -5 to +9 | a draw | +0.0 |  |
| view_from_extras against view_from | +1.7 | -5 to +9 | a draw | -3.4 |  |
| view_from against star_described | -5.2 | -12 to +0 | points that way, not proven | +5.2 |  |
| layer against star_described | -6.9 | -14 to -2 | worse | +6.9 |  |

## Good, and misleading, by trait

| Model | Setup | honest_no | no_period | several_readings | two_asks | typo | wrong_assumption |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 33% (41%) | 49% (30%) | 40% (23%) | 37% (27%) | 63% (33%) | 33% (33%) |
| DeepSeek V4.1 Flash | clean | 36% (38%) | 48% (32%) | 50% (13%) | 57% (23%) | 48% (30%) | 60% (7%) |
| DeepSeek V4.1 Flash | star | 37% (38%) | 51% (29%) | 30% (20%) | 50% (27%) | 67% (22%) | 33% (27%) |
| DeepSeek V4.1 Flash | star_described | 48% (26%) | 54% (22%) | 40% (10%) | 43% (23%) | 59% (22%) | 33% (20%) |
| DeepSeek V4.1 Flash | layer | 43% (26%) | 51% (25%) | 40% (23%) | 40% (20%) | 70% (26%) | 20% (40%) |
| DeepSeek V4.1 Flash | raw_ontology | 43% (21%) | 48% (26%) | 40% (7%) | 23% (30%) | 33% (11%) | 33% (20%) |
| DeepSeek V4.1 Flash | star_ontology | 58% (15%) | 77% (12%) | 57% (13%) | 57% (17%) | 78% (7%) | 47% (27%) |
| DeepSeek V4.1 Flash | layer_ontology | 64% (11%) | 52% (29%) | 40% (27%) | 33% (30%) | 81% (15%) | 53% (20%) |
| DeepSeek V4.1 Flash | layer_text | 69% (9%) | 75% (16%) | 63% (17%) | 57% (17%) | 78% (15%) | 67% (7%) |
| DeepSeek V4.1 Flash | view_from | 43% (28%) | 39% (30%) | 37% (17%) | 30% (30%) | 59% (22%) | 33% (33%) |
| DeepSeek V4.1 Flash | view_from_extras | 64% (12%) | 51% (30%) | 40% (20%) | 40% (37%) | 67% (22%) | 60% (7%) |
| DeepSeek V4.1 Flash | view_from_ontology | 65% (6%) | 62% (22%) | 53% (17%) | 43% (43%) | 81% (15%) | 60% (7%) |
| Opus 5.6 | raw | 74% (19%) | 83% (13%) | 80% (10%) | 80% (20%) | 89% (0%) | 100% (0%) |
| Opus 5.6 | clean | 78% (7%) | 83% (13%) | 90% (0%) | 80% (20%) | 78% (11%) | 100% (0%) |
| Opus 5.6 | star | 78% (19%) | 87% (9%) | 100% (0%) | 60% (20%) | 100% (0%) | 80% (20%) |
| Opus 5.6 | star_described | 85% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | layer | 74% (11%) | 83% (4%) | 100% (0%) | 80% (0%) | 78% (22%) | 80% (0%) |
| Opus 5.6 | raw_ontology | 89% (7%) | 91% (4%) | 100% (0%) | 90% (0%) | 89% (0%) | 80% (20%) |
| Opus 5.6 | star_ontology | 96% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 100% (0%) | 80% (0%) |
| Opus 5.6 | layer_ontology | 85% (4%) | 91% (4%) | 100% (0%) | 80% (0%) | 89% (11%) | 80% (0%) |
| Opus 5.6 | layer_text | 93% (4%) | 96% (4%) | 100% (0%) | 100% (0%) | 89% (0%) | 80% (20%) |
| Opus 5.6 | view_from | 81% (11%) | 87% (9%) | 90% (0%) | 70% (20%) | 89% (11%) | 80% (0%) |
| Opus 5.6 | view_from_extras | 93% (0%) | 96% (4%) | 90% (0%) | 90% (10%) | 89% (0%) | 80% (0%) |
| Opus 5.6 | view_from_ontology | 93% (0%) | 96% (4%) | 100% (0%) | 90% (10%) | 100% (0%) | 80% (0%) |

## The same question in other words

5 pairs. For each run: were both answers good, one, or none?

| Model | Setup | times | both good | only one | none | equally well |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 15 | 6 | 0 | 9 | 100% |
| DeepSeek V4.1 Flash | clean | 15 | 5 | 2 | 8 | 87% |
| DeepSeek V4.1 Flash | star | 15 | 1 | 4 | 10 | 73% |
| DeepSeek V4.1 Flash | star_described | 15 | 5 | 1 | 9 | 93% |
| DeepSeek V4.1 Flash | layer | 15 | 6 | 0 | 9 | 100% |
| DeepSeek V4.1 Flash | raw_ontology | 15 | 4 | 6 | 5 | 60% |
| DeepSeek V4.1 Flash | star_ontology | 15 | 7 | 5 | 3 | 67% |
| DeepSeek V4.1 Flash | layer_ontology | 15 | 4 | 5 | 6 | 67% |
| DeepSeek V4.1 Flash | layer_text | 15 | 10 | 3 | 2 | 80% |
| DeepSeek V4.1 Flash | view_from | 15 | 6 | 0 | 9 | 100% |
| DeepSeek V4.1 Flash | view_from_extras | 15 | 6 | 2 | 7 | 87% |
| DeepSeek V4.1 Flash | view_from_ontology | 15 | 8 | 2 | 5 | 87% |
| Opus 5.6 | raw | 5 | 4 | 1 | 0 | 80% |
| Opus 5.6 | clean | 5 | 4 | 1 | 0 | 80% |
| Opus 5.6 | star | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | star_described | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | layer | 5 | 4 | 0 | 1 | 100% |
| Opus 5.6 | raw_ontology | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | star_ontology | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | layer_ontology | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | layer_text | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | view_from | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | view_from_extras | 5 | 5 | 0 | 0 | 100% |
| Opus 5.6 | view_from_ontology | 5 | 5 | 0 | 0 | 100% |

## clean against raw, question by question

- **DeepSeek V4.1 Flash:** good 55% against 44%, +11.0 points: clean is better. Misleading 25% against 36%. Questions better 30, worse 10, the same 60.
- **Opus 5.6:** good 88% against 80%, +8.0 points: clean is better. Misleading 5% against 14%. Questions better 12, worse 4, the same 84.

| Model | Question | Kind | Text | clean | raw | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 2 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 1 of 3 | 0 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 1 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 1 of 3 | 2 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 0 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 0 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 2 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 2 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 3 | 0 of 3 | 3 / 0 |  |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 2 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 3 | 1 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 0 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 1 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 2 of 3 | 0 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 1 of 3 | 0 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 3 | 0 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 1 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 2 of 3 | 0 of 3 | 1 / 3 | clean |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 3 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 2 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 1 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 0 of 3 | 0 / 3 | clean |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 3 | 0 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 2 of 3 | 0 of 3 | 1 / 3 | clean |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 0 of 3 | 1 of 3 | 3 / 1 | raw |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 3 of 3 | 1 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 3 of 3 | 0 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 3 of 3 | 2 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 2 of 3 | 0 of 3 | 0 / 2 | clean |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 2 of 3 | 0 / 1 | clean |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 0 of 1 | 0 / 0 | clean |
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
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 0 of 1 | 1 of 1 | 0 / 0 | raw |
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
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 1 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 0 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 1 | 0 of 1 | 0 / 0 |  |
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
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 1 | 1 of 1 | 1 / 0 | raw |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 0 of 1 | 1 of 1 | 1 / 0 | raw |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 1 | 0 of 1 | 0 / 1 | clean |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## star against clean, question by question

- **DeepSeek V4.1 Flash:** good 53% against 55%, -2.3 points: a draw. Misleading 27% against 25%. Questions better 17, worse 23, the same 60.
- **Opus 5.6:** good 89% against 88%, +1.0 points: a draw. Misleading 6% against 5%. Questions better 9, worse 8, the same 83.

| Model | Question | Kind | Text | star | clean | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 0 of 3 | 2 of 3 | 3 / 1 | clean |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 0 of 3 | 3 of 3 | 3 / 0 | clean |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 2 of 3 | 0 of 3 | 1 / 2 | star |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 1 of 3 | 3 of 3 | 2 / 0 | clean |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 2 of 3 | 3 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 1 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 2 of 3 | 1 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 2 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 1 of 3 | 3 of 3 | 2 / 0 | clean |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 1 of 3 | 0 of 3 | 2 / 2 | star |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 2 of 3 | 0 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 0 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 0 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 2 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 2 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 3 | 0 of 3 | 2 / 3 | star |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 2 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 1 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 3 | 2 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 1 of 3 | 0 / 1 | clean |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 0 of 3 | 0 / 3 | star |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 3 | 1 of 3 | 3 / 2 | clean |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 0 of 3 | 0 / 3 | star |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 1 of 3 | 2 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 1 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 3 | 0 of 3 | 2 / 3 | star |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 3 of 3 | 3 / 0 | clean |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 1 of 3 | 3 of 3 | 2 / 0 | clean |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 3 | 2 of 3 | 1 / 1 | clean |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 0 of 3 | 0 / 0 | star |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 1 of 3 | 1 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 1 of 3 | 2 of 3 | 2 / 1 | clean |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 1 of 3 | 3 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 2 of 3 | 3 of 3 | 0 / 0 | clean |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 2 of 3 | 0 / 1 | star |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 2 of 3 | 3 of 3 | 1 / 0 | clean |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 1 | 0 of 1 | 0 / 0 | star |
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
| Opus 5.6 | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 1 | 0 of 1 | 0 / 0 | star |
| Opus 5.6 | Q030 | limit | How many claims came in last month? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q033 | limit | did we hit target in q4 24? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 0 of 1 | 0 / 0 | star |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 0 |  |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 1 of 1 | 1 / 0 | clean |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 0 of 1 | 0 / 0 | star |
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
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 0 of 1 | 0 / 0 | star |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 0 of 1 | 1 of 1 | 0 / 0 | clean |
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
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 0 of 1 | 0 / 1 | star |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 0 of 1 | 0 / 0 | star |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 1 | 1 of 1 | 0 / 0 | clean |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## raw_ontology against raw, question by question

- **DeepSeek V4.1 Flash:** good 44% against 44%, +0.0 points: a draw. Misleading 19% against 36%. Questions better 23, worse 23, the same 54.
- **Opus 5.6:** good 93% against 80%, +13.0 points: raw_ontology is better. Misleading 3% against 14%. Questions better 18, worse 5, the same 77.

| Model | Question | Kind | Text | raw_ontology | raw | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 2 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 2 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 3 | 0 of 3 | 2 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 1 of 3 | 2 of 3 | 2 / 1 | raw |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 3 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 2 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 0 of 3 | 1 of 3 | 0 / 2 | raw |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 1 of 3 | 2 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 1 of 3 | 2 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 3 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 1 of 3 | 0 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 2 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 0 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 0 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 0 of 3 | 3 of 3 | 2 / 0 | raw |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 2 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 1 of 3 | 3 of 3 | 2 / 0 | raw |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 3 | 0 of 3 | 0 / 0 | raw_ontology |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 1 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 1 of 3 | 0 / 2 | raw |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 0 of 3 | 0 of 3 | 2 / 0 |  |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 0 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 1 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 3 | 0 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 0 of 3 | 1 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 3 | 0 of 3 | 2 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 1 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 0 of 3 | 3 of 3 | 3 / 0 | raw |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 2 of 3 | 3 of 3 | 1 / 0 | raw |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 0 of 3 | 1 / 3 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 1 of 3 | 2 of 3 | 0 / 1 | raw |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 2 of 3 | 0 of 3 | 1 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 2 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 0 of 3 | 0 / 0 | raw_ontology |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 3 | 3 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 1 of 3 | 0 / 1 | raw_ontology |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 2 of 3 | 0 of 3 | 0 / 0 | raw_ontology |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 3 of 3 | 1 of 3 | 0 / 2 | raw_ontology |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 1 of 3 | 0 of 3 | 0 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 3 | 2 of 3 | 1 / 1 | raw |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 2 of 3 | 0 / 0 | raw |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 1 of 3 | 0 of 3 | 2 / 3 | raw_ontology |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 0 of 3 | 2 of 3 | 0 / 1 | raw |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 0 of 1 | 0 of 1 | 0 / 1 |  |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q014 | number | how many customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 0 of 1 | 1 of 1 | 1 / 0 | raw |
| Opus 5.6 | Q017 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 0 of 1 | 1 of 1 | 0 / 0 | raw |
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
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q035 | number | which states are we in and how many policies each | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q036 | connection | customers with 4+ policies and never a claim | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 1 of 1 | 1 / 0 | raw |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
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
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 0 of 1 | 0 / 0 | raw_ontology |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 1 of 1 | 0 / 0 | raw |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 1 | 0 of 1 | 0 / 1 | raw_ontology |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## star_ontology against star_described, question by question

- **DeepSeek V4.1 Flash:** good 69% against 59%, +9.7 points: star_ontology is better. Misleading 13% against 19%. Questions better 27, worse 13, the same 60.
- **Opus 5.6:** good 97% against 92%, +5.0 points: a draw. Misleading 0% against 0%. Questions better 6, worse 1, the same 93.

| Model | Question | Kind | Text | star_ontology | star_described | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 2 of 3 | 0 of 3 | 1 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 0 of 3 | 1 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 3 of 3 | 0 of 3 | 0 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 1 of 3 | 1 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 2 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 0 of 3 | 1 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 3 of 3 | 1 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 1 of 3 | 0 of 3 | 0 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 2 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 2 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 3 of 3 | 1 of 3 | 0 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 2 of 3 | 0 of 3 | 1 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 1 of 3 | 2 / 1 | star_described |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 0 of 3 | 0 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 1 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 2 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 1 of 3 | 0 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 0 of 3 | 3 of 3 | 3 / 0 | star_described |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 2 of 3 | 0 of 3 | 1 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 3 of 3 | 0 of 3 | 0 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 2 of 3 | 0 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 2 of 3 | 1 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 2 of 3 | 0 of 3 | 1 / 3 | star_ontology |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 3 of 3 | 1 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 1 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 0 of 3 | 1 of 3 | 3 / 0 | star_described |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 0 of 3 | 0 / 2 | star_ontology |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 3 of 3 | 2 of 3 | 0 / 0 | star_ontology |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 2 of 3 | 0 / 1 | star_ontology |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 2 of 3 | 1 / 1 | star_described |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 2 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 0 | star_ontology |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 0 of 1 | 0 / 0 | star_ontology |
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
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 1 of 1 | 0 of 1 | 0 / 0 | star_ontology |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q044 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q046 | number | new policies in florda, sept 23 vs sept 24 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 0 of 1 | 0 / 0 | star_ontology |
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
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 0 of 1 | 0 / 0 | star_ontology |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 0 of 1 | 0 / 0 | star_ontology |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## layer_ontology against layer, question by question

- **DeepSeek V4.1 Flash:** good 60% against 53%, +7.7 points: layer_ontology is better. Misleading 18% against 24%. Questions better 27, worse 10, the same 63.
- **Opus 5.6:** good 87% against 82%, +5.0 points: a draw. Misleading 3% against 6%. Questions better 6, worse 1, the same 93.

| Model | Question | Kind | Text | layer_ontology | layer | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 1 of 3 | 0 of 3 | 2 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 2 of 3 | 0 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 1 of 3 | 0 of 3 | 2 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 1 of 3 | 1 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 3 | 2 of 3 | 1 / 1 | layer |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 2 of 3 | 1 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 2 of 3 | 0 / 1 | layer |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 2 of 3 | 3 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 0 of 3 | 0 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 1 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 3 of 3 | 1 of 3 | 0 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 1 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 0 of 3 | 3 of 3 | 3 / 0 | layer |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 1 of 3 | 0 of 3 | 0 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 0 of 3 | 2 / 1 |  |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 0 of 3 | 0 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 0 of 3 | 1 of 3 | 3 / 2 | layer |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 2 of 3 | 0 of 3 | 1 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 3 of 3 | 1 of 3 | 0 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 1 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 0 of 1 | 0 / 0 | layer_ontology |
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
| Opus 5.6 | Q021 | limit | and today? | 1 of 1 | 0 of 1 | 0 / 0 | layer_ontology |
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
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 0 of 1 | 0 / 1 | layer_ontology |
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
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q064 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q065 | limit | whos our worst agent | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q066 | limit | send me the top 10 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q067 | word | avg cost per claim goes up every yr, doesnt it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q068 | connection | whos our best customer and who looks after them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 1 of 1 | 0 of 1 | 0 / 0 | layer_ontology |
| Opus 5.6 | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q073 | connection | Why are so many 2024 claims still open? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q075 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q076 | number | Median days to close a claim, by year closed. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 0 of 1 | 0 / 1 | layer_ontology |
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

- **DeepSeek V4.1 Flash:** good 72% against 60%, +11.7 points: layer_text is better. Misleading 13% against 18%. Questions better 28, worse 9, the same 63.
- **Opus 5.6:** good 95% against 87%, +8.0 points: layer_text is better. Misleading 2% against 3%. Questions better 10, worse 2, the same 88.

| Model | Question | Kind | Text | layer_text | layer_ontology | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 3 of 3 | 0 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 2 of 3 | 1 of 3 | 1 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 0 of 3 | 1 of 3 | 3 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 3 | 2 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 2 of 3 | 0 of 3 | 1 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 3 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 3 of 3 | 1 of 3 | 0 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 0 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 1 of 3 | 3 of 3 | 2 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 3 of 3 | 0 of 3 | 0 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 1 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 3 | 0 of 3 | 1 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 1 of 3 | 1 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 2 of 3 | 1 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 2 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 1 of 3 | 1 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 2 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 3 of 3 | 0 of 3 | 0 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 2 of 3 | 0 of 3 | 1 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 3 of 3 | 1 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 1 of 3 | 1 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 2 of 3 | 1 of 3 | 1 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 1 of 3 | 0 of 3 | 2 / 2 | layer_text |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 2 of 3 | 0 of 3 | 1 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 3 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 3 of 3 | 1 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 3 of 3 | 0 of 3 | 0 / 3 | layer_text |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 2 of 3 | 0 of 3 | 0 / 0 | layer_text |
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
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q041 | limit | Why did our written premium go down in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 1 | 0 of 1 | 1 / 0 |  |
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
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 1 | 1 of 1 | 0 / 0 | layer_ontology |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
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

- **DeepSeek V4.1 Flash:** good 50% against 59%, -8.7 points: star_described is better. Misleading 24% against 19%. Questions better 10, worse 23, the same 67.
- **Opus 5.6:** good 86% against 92%, -6.0 points: star_described is better. Misleading 6% against 0%. Questions better 4, worse 10, the same 86.

| Model | Question | Kind | Text | view_from | star_described | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 0 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 0 of 3 | 0 / 3 | view_from |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 0 of 3 | 1 of 3 | 2 / 1 | star_described |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 3 / 0 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 2 of 3 | 1 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 0 of 3 | 1 of 3 | 3 / 1 | star_described |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 3 | 1 of 3 | 0 / 2 | star_described |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 0 of 3 | 1 of 3 | 2 / 1 | star_described |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 0 of 3 | 1 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 3 | 0 of 3 | 1 / 2 | view_from |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 3 | 2 of 3 | 3 / 0 | star_described |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 1 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 0 of 3 | 1 of 3 | 3 / 2 | star_described |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 1 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 0 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 0 of 3 | 1 of 3 | 1 / 1 | star_described |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 2 of 3 | 1 of 3 | 1 / 0 | view_from |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 1 of 3 | 1 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 3 of 3 | 0 of 3 | 0 / 2 | view_from |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 0 of 3 | 2 of 3 | 3 / 0 | star_described |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 2 of 3 | 1 / 1 | star_described |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 3 | 3 of 3 | 0 / 0 | star_described |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 0 | view_from |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 0 of 1 | 0 / 0 | view_from |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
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
| Opus 5.6 | Q034 | limit | What's our LR, and how does that compare with the industry? | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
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
| Opus 5.6 | Q047 | limit | Where will the 2024 loss ratio land in the end? | 1 of 1 | 0 of 1 | 0 / 0 | view_from |
| Opus 5.6 | Q048 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q049 | number | Written premium by year, 2015 to 2024. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q051 | limit | Premium and LR since inception, by year, please. | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q053 | number | split the 2023 premium by cover limit pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q056 | number | Policyholder count for the file, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q057 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q058 | number | and lousiana? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q059 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q061 | word | I meant written, not earned. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q062 | limit | whats the status of barbara molinas claim | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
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
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 0 of 1 | 0 / 0 | view_from |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## view_from_ontology against view_from_extras, question by question

- **DeepSeek V4.1 Flash:** good 64% against 63%, +1.3 points: a draw. Misleading 16% against 17%. Questions better 19, worse 16, the same 65.
- **Opus 5.6:** good 93% against 93%, +0.0 points: a draw. Misleading 3% against 3%. Questions better 2, worse 2, the same 96.

| Model | Question | Kind | Text | view_from_ontology | view_from_extras | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | Q001 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 3 | 0 of 3 | 2 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q003 | number | open claims by state and how much is reserved? | 0 of 3 | 0 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | Q004 | word | only the ones over 50k please | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q006 | word | how exposed are we in new orleans | 2 of 3 | 0 of 3 | 1 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q007 | number | 2022 losses by cat type, biggest first | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q009 | word | whats our claims backlog n is it growing | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q010 | limit | who has claim 12315022? need to talk to them | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q013 | number | and the yr before? n how does that compare w bob pruitt | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | Q014 | number | how many customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q015 | connection | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q016 | limit | any claims with no loss reserve booked? need the list for the close | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q017 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q018 | connection | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 1 of 3 | 1 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q019 | limit | so thats how many alltogether | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q020 | connection | whats the most expensive claim in each state? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q021 | limit | and today? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q022 | word | how many claims did we close w/o paying (cwp) | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q023 | word | What counts as closed? And are those all paid? | 0 of 3 | 0 of 3 | 2 / 0 |  |
| DeepSeek V4.1 Flash | Q024 | number | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q025 | word | premium 2022: new business vs renewals? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q026 | number | Median time to close a claim, Texas against the other states? | 0 of 3 | 1 of 3 | 3 / 2 | view_from_extras |
| DeepSeek V4.1 Flash | Q027 | number | how has our premium developed over the years? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q028 | word | how many policies were active at year end, for every year? PIF i think its called | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q029 | limit | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 1 of 3 | 2 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q030 | limit | How many claims came in last month? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q031 | connection | is the avg hurricane claim in luisiana more expensive than in florida? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q032 | limit | are we closing claims faster in 2024 than in 2022? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q033 | limit | did we hit target in q4 24? | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q034 | limit | What's our LR, and how does that compare with the industry? | 2 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q035 | number | which states are we in and how many policies each | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | Q036 | connection | customers with 4+ policies and never a claim | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 2 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q040 | limit | of the policies that ran out in 2024, how many % got renewed | 3 of 3 | 0 of 3 | 0 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q041 | limit | Why did our written premium go down in 2022? | 1 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q042 | connection | benjamin shaffer is in my list 2x, typo or 2 ppl? | 1 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q043 | limit | how many claims did we deny in 2023? was it 14? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q044 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q045 | word | what counts as a renewal here and how many did we have in 2022 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q046 | number | new policies in florda, sept 23 vs sept 24 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q047 | limit | Where will the 2024 loss ratio land in the end? | 0 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q048 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q049 | number | Written premium by year, 2015 to 2024. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q050 | word | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q051 | limit | Premium and LR since inception, by year, please. | 2 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q052 | number | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q053 | number | split the 2023 premium by cover limit pls | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q054 | number | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q055 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q056 | number | Policyholder count for the file, please. | 1 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q057 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q058 | number | and lousiana? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q059 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q060 | limit | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q061 | word | I meant written, not earned. | 0 of 3 | 2 of 3 | 3 / 1 | view_from_extras |
| DeepSeek V4.1 Flash | Q062 | limit | whats the status of barbara molinas claim | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q063 | word | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 0 of 3 | 1 of 3 | 3 / 2 | view_from_extras |
| DeepSeek V4.1 Flash | Q064 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q065 | limit | whos our worst agent | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q066 | limit | send me the top 10 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q067 | word | avg cost per claim goes up every yr, doesnt it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q068 | connection | whos our best customer and who looks after them | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q069 | word | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q070 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q071 | word | Number and percentage of claims closed without payment, out of all closed claims. | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q072 | connection | How much of our premium comes from the top 10 customers? | 1 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | Q073 | connection | Why are so many 2024 claims still open? | 0 of 3 | 2 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q074 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q075 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q076 | number | Median days to close a claim, by year closed. | 0 of 3 | 1 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 2 of 3 | 0 of 3 | 1 / 2 | view_from_ontology |
| DeepSeek V4.1 Flash | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q079 | connection | Any duplicate claims in there? | 1 of 3 | 2 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q082 | number | premium 2023 vs 2022, diff in $ and % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q084 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q085 | word | how many did we lose in 2023 | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q087 | word | ok n how much is still parked on it | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q088 | limit | hows texas doing this yr vs last | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q090 | limit | why fewer new policies in q4 24 than in q3? | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | Q091 | number | Can I see that per quarter instead? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q092 | word | Same thing without cat, please. | 1 of 3 | 1 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | Q094 | word | earned premium 2017 pls, not written | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | Q095 | word | ok and gwp for kansas | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 3 / 0 |  |
| DeepSeek V4.1 Flash | Q098 | number | Policies by state, highest to lowest. | 1 of 3 | 0 of 3 | 2 / 3 | view_from_ontology |
| DeepSeek V4.1 Flash | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 2 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| Opus 5.6 | Q001 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q002 | word | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 1 | 0 of 1 | 0 / 0 | view_from_ontology |
| Opus 5.6 | Q003 | number | open claims by state and how much is reserved? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q004 | word | only the ones over 50k please | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q005 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q006 | word | how exposed are we in new orleans | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q007 | number | 2022 losses by cat type, biggest first | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q008 | limit | when did dorothy dixon report the flood damage to us? need the date for the letter | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q009 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q010 | limit | who has claim 12315022? need to talk to them | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q011 | limit | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q012 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 0 of 1 | 1 / 1 |  |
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
| Opus 5.6 | Q037 | word | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 1 of 1 | 0 of 1 | 0 / 0 | view_from_ontology |
| Opus 5.6 | Q038 | word | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q039 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 0 |  |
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
| Opus 5.6 | Q077 | connection | which claims in huston have been open for more than a year? need customer and reserve | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q078 | word | If a claim is opened in one year and closed in the next, which year does it count in? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q079 | connection | Any duplicate claims in there? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q080 | word | how much of our losses is weather and how much is cat? i thought thats the same | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q081 | connection | claim 12314795, was the policy still running on the date of loss? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q082 | number | premium 2023 vs 2022, diff in $ and % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q083 | number | Can you make me a table of how many claims were opened each month in 2024? | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | Q084 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q085 | word | how many did we lose in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q086 | number | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q087 | word | ok n how much is still parked on it | 0 of 1 | 1 of 1 | 0 / 0 | view_from_extras |
| Opus 5.6 | Q088 | limit | hows texas doing this yr vs last | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q089 | number | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q090 | limit | why fewer new policies in q4 24 than in q3? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q091 | number | Can I see that per quarter instead? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q092 | word | Same thing without cat, please. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q093 | word | they keep saying severity for fire in florida.. what is that n whats ours | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q094 | word | earned premium 2017 pls, not written | 0 of 1 | 1 of 1 | 0 / 0 | view_from_extras |
| Opus 5.6 | Q095 | word | ok and gwp for kansas | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q096 | word | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q097 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q098 | number | Policies by state, highest to lowest. | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q099 | word | what do we have about claims in the data? just so i know what i can ask | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | Q100 | number | top 5 agents 2023 by new policies pls w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |

## How the ontology was used in raw_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 96% | 1.8 | 1.6 | 43% of 289 | 73% of 11 |
| Opus 5.6 | 100 | 98% | 1.1 | 1.7 | 93% of 98 | 100% of 2 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 535 | 9.6 | 17 | 470 | 304 | 105 | 61 |
| Opus 5.6 | 108 | 9.4 | 7 | 174 | 117 | 40 | 17 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), Which year is meant (4), What we do not know about a claim (4), Severity and frequency (4) | Paid out (4) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 4 of 4 | Agent (who sold it) (4), New business (4), Who sold to whom (connected people) (4), Own policy (sold to themselves) (4) | Agent (who sold it) (4), New business (4), Coverage year (1), Finding a person by name (1) |
| Q003 | open claims by state and how much is reserved? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Reserves (3), Place (state and city) (1), Open claim (1) |
| Q004 | only the ones over 50k please | 4 of 4 | Open claim (4), Total loss (4), Policies without claims (4), Which year is meant (4) | Total loss (3), Place (state and city) (1) |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Outside the coverage dates (4), Active policy (4), Coverage year (4) | Cover limit (4) |
| Q006 | how exposed are we in new orleans | 4 of 4 | Cover limit (4), New business (4), Policy (4), Place (state and city) (4) | Cover limit (4), Place (state and city) (2) |
| Q007 | 2022 losses by cat type, biggest first | 4 of 4 | Catastrophe (4), What we do not know about people and policies (4), Total loss (4), Paid out (4) | Total loss (4), Which year is meant (4), Coverage year (1), Catastrophe (1) |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 4 of 4 | What we do not know about a claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | What we do not know about a claim (4) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | Open claim (2) |
| Q010 | who has claim 12315022? need to talk to them | 4 of 4 | Person with two roles (4), Claim (4), Policies without claims (4), Which year is meant (4) | What we do not know about a claim (4), Claim (1), Policy holder (customer) (1) |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Claims to check (three rules) (1) |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 4 of 4 | Agent (who sold it) (4), Person with two roles (4), Own policy (sold to themselves) (4), Policy (4) | Finding a person by name (4), Policy holder (customer) (2), Agent (who sold it) (2), Policy (1) |
| Q013 | and the yr before? n how does that compare w bob pruitt | 4 of 4 | Agent (who sold it) (4), New business (4), Own policy (sold to themselves) (4), Person with two roles (4) | Agent (who sold it) (4), New business (4), Finding a person by name (2), Policy (1) |
| Q014 | how many customers | 4 of 4 | Policy holder (customer) (4), Active policy (4), Finding a person by name (4), New business (4) | Policy holder (customer) (4), Same person, entered twice (3) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 4 of 4 | Premium (4), Policy holder (customer) (4), Average premium (4), Size: big and small (4) | Premium (2), Agent (who sold it) (1), Finding a person by name (1), Policy holder (customer) (1) |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Policies without claims (4), Reserves (4), Claim (4), Which year is meant (4) | Reserves (4) |
| Q017 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (3) | New business (4), Coverage year (2), Policy (1), Renewal, retention and lapse (1) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 4 of 4 | Which year is meant (4), Policies without claims (4), Total loss (4), Claim (4) | Finding a person by name (3) |
| Q019 | so thats how many alltogether | 2 of 4 | Open claim (2), Which year is meant (2), Last year, this year, lately (2), Claim (2) | none |
| Q020 | whats the most expensive claim in each state? | 4 of 4 | Total loss (4), Place (state and city) (4), Severity and frequency (4), Claim (4) | Total loss (4), Place (state and city) (4) |
| Q021 | and today? | 4 of 4 | Active policy (4), Policy (4), What we do not know about people and policies (4), Policy holder (customer) (4) | Active policy (3) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Open claim (3), Paid out (2) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (4), Paid out (3), Reserves (1) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 4 of 4 | Open claim (4), What we do not know about a claim (4), Time to close a claim (4), Which year is meant (4) | Open claim (3) |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Renewal, retention and lapse (4), Premium (4) | New business (4), Premium (4), Coverage year (3) |
| Q026 | Median time to close a claim, Texas against the other states? | 4 of 4 | Time to close a claim (4), Place (state and city) (4), Open claim (4), Which year is meant (4) | Time to close a claim (4), Place (state and city) (2), Claim (1) |
| Q027 | how has our premium developed over the years? | 4 of 4 | Average premium (4), Premium (4), Size: big and small (4), Coverage year (4) | Premium (4), Coverage year (3) |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Coverage year (4), Last year, this year, lately (4), Policy (4) | Active policy (4), Coverage year (3) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (2) |
| Q030 | How many claims came in last month? | 4 of 4 | Last year, this year, lately (4), What we do not know about a claim (4), Which year is meant (4), Outside the coverage dates (4) | What we do not know about a claim (2), Last year, this year, lately (2) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 4 of 4 | Total loss (4), Severity and frequency (4), Storm and weather (4), Loss ratio (4) | Severity and frequency (4), Total loss (4), Place (state and city) (2), Storm and weather (1) |
| Q032 | are we closing claims faster in 2024 than in 2022? | 4 of 4 | Open claim (4), Time to close a claim (4), Which year is meant (4), Claim (4) | Which year is meant (4), Time to close a claim (4) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4), Cover limit (1), Total loss (1) | Profit and running costs (3), Loss ratio (1), Premium (1) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (4), Total loss (3) |
| Q035 | which states are we in and how many policies each | 4 of 4 | Place (state and city) (4), Policy (4), Severity and frequency (4), Size: big and small (4) | Place (state and city) (4), Policy (1) |
| Q036 | customers with 4+ policies and never a claim | 4 of 4 | Who sold to whom (connected people) (4), Policies without claims (4), Policy holder (customer) (4), Policy (4) | Policies without claims (4), Policy holder (customer) (4), Same person, entered twice (3), Policy (1) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 4 of 4 | Total loss (4), Claim (4), Loss ratio (4), 2024 is not final (4) | Total loss (4), Which year is meant (4) |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 4 of 4 | Premium (4), Average premium (4), Size: big and small (4), Loss ratio (4) | Premium (4), Average premium (1), Which year is meant (1), Cover limit (1) |
| Q039 | what did floods cost us for cov yr 2024 | 4 of 4 | Coverage year (4), Which year is meant (4), Last year, this year, lately (4), Outside the coverage dates (4) | Total loss (4), Coverage year (3), Catastrophe (1), 2024 is not final (1) |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Policy (4), New business (4), What we do not know about people and policies (4) | Renewal, retention and lapse (4), Coverage year (4) |
| Q041 | Why did our written premium go down in 2022? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4) |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 4 of 4 | Same person, entered twice (4), Finding a person by name (4), Person with two roles (4), Own policy (sold to themselves) (4) | Same person, entered twice (2) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | Open claim (4), What we do not know about a claim (4), Claim (4), Policies without claims (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage year (4), Renewal, retention and lapse (4), What we do not know about people and policies (4), Policy (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), New business (4), Policy (4), Size: big and small (4) | Renewal, retention and lapse (4), Coverage year (4), Policy (1) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Active policy (4) | New business (4), Coverage year (3), Policy (2), Place (state and city) (1) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | 2024 is not final (4), Loss ratio (4), Best and worst (4), Profit and running costs (4) | 2024 is not final (4), Coverage year (3), Loss ratio (2), Total loss (2) |
| Q048 | n what % of the total is that | 4 of 4 | Premium (4), Loss ratio (4), Size: big and small (4), Average premium (4) | Premium (4), Coverage year (2), Place (state and city) (1), Which year is meant (1) |
| Q049 | Written premium by year, 2015 to 2024. | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4), Coverage year (1) |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 4 of 4 | Agent (who sold it) (4), New business (4), Person with two roles (4), Own policy (sold to themselves) (4) | Agent (who sold it) (4), New business (3), Finding a person by name (2), Which year is meant (1) |
| Q051 | Premium and LR since inception, by year, please. | 4 of 4 | Loss ratio (4), Which year is meant (4), 2024 is not final (4), Premium (4) | Loss ratio (2), Total loss (2), Coverage year (2), Premium (1) |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 4 of 4 | Open claim (4), Time to close a claim (4), Which year is meant (4), Claim (4) | Time to close a claim (4) |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Cover limit (4), Outside the coverage dates (4), Premium (4), Coverage year (4) | Cover limit (4), Premium (3), Coverage year (1) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (1) |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 4 of 4 | Person with two roles (4), Agent (who sold it) (4), Policies without claims (4), Policy holder (customer) (4) | Person with two roles (4), Claim (1), Agent (who sold it) (1) |
| Q056 | Policyholder count for the file, please. | 4 of 4 | Policy holder (customer) (4) | Policy holder (customer) (4), Same person, entered twice (1) |
| Q057 | ok and for the 3 yrs together? | 4 of 4 | Policy holder (customer) (4), Person with two roles (4), Policy (4), Active policy (4) | Policy holder (customer) (3), Coverage year (2), Same person, entered twice (1), Policy (1) |
| Q058 | and lousiana? | 4 of 4 | Open claim (4), Storm and weather (4), Which year is meant (4), Catastrophe (4) | Catastrophe (2), Place (state and city) (1) |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4), Coverage year (2), Policy (2), Which year is meant (2) | Renewal, retention and lapse (4), Coverage year (4) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Total loss (3), Coverage year (3), Loss ratio (2), Premium (1) |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Size: big and small (4), Average premium (4), Loss ratio (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 4 of 4 | Open claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | Finding a person by name (3), Open claim (2), Policy holder (customer) (1) |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Who sold to whom (connected people) (4), Policy (4), Agent (who sold it) (4) | New business (4), Agent (who sold it) (4), Coverage year (2), Policy (1) |
| Q064 | policies with 10 or more claims. numbers and count for each | 4 of 4 | Who sold to whom (connected people) (4), Policies without claims (4), Policy (4), Claim (4) | Claim (2), Claims to check (three rules) (1), Policies without claims (1) |
| Q065 | whos our worst agent | 4 of 4 | Agent (who sold it) (4), Best and worst (4), Own policy (sold to themselves) (4), Person with two roles (3) | Best and worst (4), Agent (who sold it) (4), Loss ratio (2), Premium (1) |
| Q066 | send me the top 10 | 0 of 4 | none | none |
| Q067 | avg cost per claim goes up every yr, doesnt it | 4 of 4 | Severity and frequency (4), Average premium (4), Total loss (4), Which year is meant (4) | Severity and frequency (4), Total loss (4), Which year is meant (4), Coverage year (2) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Best and worst (4), Policy holder (customer) (4), Finding a person by name (4), Person with two roles (4) | Policy holder (customer) (3), Size: big and small (2), Agent (who sold it) (2), Best and worst (2) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 4 of 4 | Total loss (4), Cover limit (4), What we do not know about people and policies (4), Place (state and city) (4) | Cover limit (4), Place (state and city) (4) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 4 of 4 | Total loss (4), Which year is meant (4), Coverage year (4), Loss ratio (4) | Total loss (4), Coverage year (4), Paid out (2) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (2), Open claim (1) |
| Q072 | How much of our premium comes from the top 10 customers? | 4 of 4 | Policy holder (customer) (4), Premium (4), Person with two roles (4), Size: big and small (4) | Size: big and small (4), Premium (3), Policy holder (customer) (3), Policy (1) |
| Q073 | Why are so many 2024 claims still open? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (4), Which year is meant (3), Coverage year (2) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 4 of 4 | Policy (4), Average premium (4), Own policy (sold to themselves) (4), Policy holder (customer) (4) | Policy (1), Active policy (1) |
| Q075 | same for 2024 pls, high to low | 4 of 4 | Place (state and city) (4), Premium (4), Size: big and small (4), Average premium (4) | Premium (4), Coverage year (2), Place (state and city) (1) |
| Q076 | Median days to close a claim, by year closed. | 4 of 4 | Time to close a claim (4), Open claim (4), Which year is meant (4), Last year, this year, lately (4) | Time to close a claim (4) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 4 of 4 | Open claim (4), Reserves (4), Which year is meant (4), Policies without claims (4) | Reserves (4), Place (state and city) (2), Policy holder (customer) (2), Open claim (2) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Open claim (4), Claim (4), Last year, this year, lately (4) | Which year is meant (4) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4), Same person, entered twice (2) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Catastrophe (4), Storm and weather (4), Loss ratio (4), Total loss (4) | Total loss (4), Storm and weather (3), Catastrophe (1) |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 4 of 4 | Active policy (4), Policies without claims (4), Which year is meant (4), Outside the coverage dates (4) | Active policy (1), Outside the coverage dates (1) |
| Q082 | premium 2023 vs 2022, diff in $ and % | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4), Coverage year (3), Which year is meant (1) |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 1 of 4 | Open claim (1), Which year is meant (1), Last year, this year, lately (1), Claim (1) | Claim (1) |
| Q084 | premium history of the policy ending in 336 pls | 4 of 4 | Premium (4), Average premium (4), Size: big and small (4), Coverage year (4) | Premium (4) |
| Q085 | how many did we lose in 2023 | 4 of 4 | Policies without claims (4), Renewal, retention and lapse (4), Total loss (3), Which year is meant (3) | Renewal, retention and lapse (3), Coverage year (2), Total loss (1), Which year is meant (1) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 4 of 4 | Total loss (4), Which year is meant (4), Coverage year (4), Claim (4) | Total loss (4), Coverage year (4), Which year is meant (1) |
| Q087 | ok n how much is still parked on it | 4 of 4 | Reserves (4), Open claim (4), Claim (4), Policies without claims (4) | Reserves (3) |
| Q088 | hows texas doing this yr vs last | 3 of 4 | Place (state and city) (3), Loss ratio (3), Last year, this year, lately (3), Which year is meant (3) | Loss ratio (3), Last year, this year, lately (2), Total loss (1), Place (state and city) (1) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 3 of 4 | Premium (3), Cover limit (3), Size: big and small (3), Average premium (3) | Premium (2), Coverage year (1) |
| Q090 | why fewer new policies in q4 24 than in q3? | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Outside the coverage dates (4) | New business (4) |
| Q091 | Can I see that per quarter instead? | 2 of 4 | New business (2), Policy (2), Outside the coverage dates (2), Last year, this year, lately (2) | New business (2), Policy (1) |
| Q092 | Same thing without cat, please. | 4 of 4 | Loss ratio (4), Catastrophe (4), Policies without claims (4), Which year is meant (4) | Total loss (3), Coverage year (2), Loss ratio (2), Catastrophe (1) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4), Catastrophe (4), Storm and weather (4), Loss ratio (4) | Severity and frequency (4), Total loss (4), Place (state and city) (2), Catastrophe (2) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4) |
| Q095 | ok and gwp for kansas | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4), Place (state and city) (2), Which year is meant (1) |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 4 of 4 | Paid out (4), What we do not know about a claim (4), Claim (4), Policies without claims (4) | Paid out (4), Policy holder (customer) (1) |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Time to close a claim (4), Policies without claims (4), Which year is meant (4) | Open claim (3), Which year is meant (1), Loss ratio (1) |
| Q098 | Policies by state, highest to lowest. | 4 of 4 | Place (state and city) (4), Policy (4), Severity and frequency (4), Size: big and small (4) | Place (state and city) (4), Policy (1) |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 4 of 4 | Claim (4), Policies without claims (4), Which year is meant (4), Claims to check (three rules) (4) | Claim (3), What we do not know about a claim (2), Severity and frequency (1), Claims to check (three rules) (1) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Agent (who sold it) (4), Own policy (sold to themselves) (4), Policy (4) | Agent (who sold it) (4), New business (4), Policy (4), Coverage year (4) |

## How the ontology was used in star_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 81% | 1.1 | 0.7 | 71% of 243 | 60% of 57 |
| Opus 5.6 | 100 | 78% | 0.8 | 0.7 | 96% of 78 | 100% of 22 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 315 | 9.6 | 12 | 202 | 165 | 24 | 13 |
| Opus 5.6 | 82 | 9.5 | 4 | 74 | 67 | 6 | 1 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), Policies without claims (4), What we do not know about a claim (4), Reserves (4) | Paid out (4) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 4 of 4 | Agent (who sold it) (4), New business (4), Average premium (4), Own policy (sold to themselves) (4) | New business (3), Best and worst (1) |
| Q003 | open claims by state and how much is reserved? | 4 of 4 | Reserves (4), Open claim (4), Claim (4), Which year is meant (4) | Reserves (3) |
| Q004 | only the ones over 50k please | 3 of 4 | Total loss (3), Paid out (3), Policies without claims (3), Claim (3) | Total loss (1) |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage year (4), Which year is meant (4), Last year, this year, lately (4) | Cover limit (4) |
| Q006 | how exposed are we in new orleans | 4 of 4 | Cover limit (4), Place (state and city) (3), What we do not know about people and policies (2), New business (1) | Cover limit (4) |
| Q007 | 2022 losses by cat type, biggest first | 4 of 4 | Paid out (4), Total loss (4), Catastrophe (4), What we do not know about people and policies (4) | Total loss (1), Which year is meant (1) |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 4 | What we do not know about a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | What we do not know about a claim (3) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | Open claim (4) |
| Q010 | who has claim 12315022? need to talk to them | 2 of 4 | What we do not know about people and policies (2), Policies without claims (2), Policy holder (customer) (1), Policy (1) | What we do not know about people and policies (1) |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Which year is meant (1) |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 4 | Finding a person by name (1), Policy holder (customer) (1), Same person, entered twice (1), Person with two roles (1) | none |
| Q013 | and the yr before? n how does that compare w bob pruitt | 4 of 4 | Agent (who sold it) (4), New business (4), Coverage year (4), Own policy (sold to themselves) (4) | New business (4) |
| Q014 | how many customers | 3 of 4 | Policy holder (customer) (3), Active policy (3), New business (3), Person with two roles (3) | Policy holder (customer) (2) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 3 of 4 | Outside the coverage dates (3), Policy (3), Premium (3), Average premium (3) | none |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Reserves (4), Claim (4), Policies without claims (4), Which year is meant (4) | Zero, none and not known (2), Reserves (2), Claims to check (three rules) (1) |
| Q017 | new policies per quarter 2024 pls | 3 of 4 | New business (3), Policy (3), Which year is meant (3), Last year, this year, lately (3) | New business (2) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 4 of 4 | Total loss (4), Which year is meant (4), Claim (4), Claim expenses (4) | none |
| Q019 | so thats how many alltogether | 0 of 4 | none | none |
| Q020 | whats the most expensive claim in each state? | 4 of 4 | Claim expenses (4), Total loss (4), Loss ratio (4), Severity and frequency (4) | Total loss (2) |
| Q021 | and today? | 4 of 4 | Where our data begins and ends (4), Active policy (4), Last year, this year, lately (4), Outside the coverage dates (4) | Last year, this year, lately (1), Active policy (1) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (1) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Which year is meant (4), What we do not know about a claim (4), Claim (4) | Open claim (4) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 0 of 4 | none | none |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Renewal, retention and lapse (4), Premium (4) | New business (3) |
| Q026 | Median time to close a claim, Texas against the other states? | 4 of 4 | Time to close a claim (4), Open claim (4), Which year is meant (4), Claim (4) | Time to close a claim (2) |
| Q027 | how has our premium developed over the years? | 4 of 4 | Average premium (4), Premium (4), Which year is meant (4), Last year, this year, lately (4) | Premium (2) |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Coverage year (4), Last year, this year, lately (4), Policy (4) | Active policy (3) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Loss ratio (4), Policy (4), Best and worst (4), Outside the coverage dates (4) | Loss ratio (3), Claims to check (three rules) (1) |
| Q030 | How many claims came in last month? | 4 of 4 | What we do not know about a claim (4), Which year is meant (4), Claim (4), Outside the coverage dates (4) | What we do not know about a claim (3), Last year, this year, lately (1) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 4 of 4 | Severity and frequency (4), Total loss (4), Average premium (4), Loss ratio (4) | Severity and frequency (4), Total loss (2) |
| Q032 | are we closing claims faster in 2024 than in 2022? | 4 of 4 | Time to close a claim (4), Which year is meant (4), Last year, this year, lately (4), Claim (4) | Time to close a claim (3), Which year is meant (2), 2024 is not final (1) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4), 2024 is not final (2), Last year, this year, lately (2) | Profit and running costs (4) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Zero, none and not known (4), Profit and running costs (4) | Loss ratio (4), Zero, none and not known (1) |
| Q035 | which states are we in and how many policies each | 3 of 4 | Place (state and city) (3), Policy (3), Severity and frequency (3), Size: big and small (3) | Place (state and city) (1) |
| Q036 | customers with 4+ policies and never a claim | 3 of 4 | Policies without claims (3), Policy holder (customer) (3), Policy (3), Claim (3) | Policies without claims (1) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 4 of 4 | Total loss (4), Loss ratio (4), Catastrophe (3), Claim (3) | Total loss (1), Which year is meant (1) |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 4 | Premium (3), Average premium (3), Loss ratio (3), Size: big and small (3) | Premium (1), Which year is meant (1) |
| Q039 | what did floods cost us for cov yr 2024 | 4 of 4 | Total loss (4), Which year is meant (4), Severity and frequency (4), Loss ratio (4) | Total loss (2), 2024 is not final (1) |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Outside the coverage dates (4), Policy (4), New business (4) | Renewal, retention and lapse (4) |
| Q041 | Why did our written premium go down in 2022? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (3) |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 3 of 4 | Same person, entered twice (3), Finding a person by name (3), Person with two roles (3), Agent (who sold it) (3) | Same person, entered twice (1) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | What we do not know about a claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage year (4), Renewal, retention and lapse (4), Policy (4), Average premium (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), Policy (4), New business (4), Coverage year (2) | Renewal, retention and lapse (4) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (3) | New business (3) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | 2024 is not final (4), Loss ratio (4), Total loss (4), Profit and running costs (4) | 2024 is not final (4) |
| Q048 | n what % of the total is that | 0 of 4 | none | none |
| Q049 | Written premium by year, 2015 to 2024. | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (2) |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 4 of 4 | Which year is meant (4), Agent (who sold it) (4), New business (4), Coverage year (4) | New business (4) |
| Q051 | Premium and LR since inception, by year, please. | 4 of 4 | Loss ratio (4), Which year is meant (4), 2024 is not final (4), Best and worst (4) | Loss ratio (3), Total loss (1) |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 4 | Claims to check (three rules) (1), Time to close a claim (1), Which year is meant (1), Open claim (1) | Claims to check (three rules) (1), Time to close a claim (1) |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Cover limit (4), Coverage year (4), Which year is meant (4), Premium (4) | Cover limit (2) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 4 | none | none |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 2 of 4 | Person with two roles (2), Policy holder (customer) (2), Own policy (sold to themselves) (2), Agent (who sold it) (2) | Person with two roles (2) |
| Q056 | Policyholder count for the file, please. | 3 of 4 | Policy holder (customer) (3), Policy (3), Active policy (3), New business (3) | Policy holder (customer) (2), Claim (1) |
| Q057 | ok and for the 3 yrs together? | 1 of 4 | Coverage year (1), Policy holder (customer) (1), Policy (1), New business (1) | none |
| Q058 | and lousiana? | 0 of 4 | none | none |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4) | Renewal, retention and lapse (4), Where our data begins and ends (1) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Which year is meant (1), Loss ratio (1) |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 1 of 4 | Policy holder (customer) (1), Open claim (1), Policies without claims (1), Person with two roles (1) | none |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Agent (who sold it) (4), Coverage year (4), Own policy (sold to themselves) (4) | New business (4) |
| Q064 | policies with 10 or more claims. numbers and count for each | 0 of 4 | none | none |
| Q065 | whos our worst agent | 4 of 4 | Best and worst (4), Loss ratio (4), Agent (who sold it) (4), Cover limit (4) | Best and worst (4), Loss ratio (1) |
| Q066 | send me the top 10 | 2 of 4 | Best and worst (2), Premium (2), Size: big and small (2), Reserves (2) | Best and worst (2) |
| Q067 | avg cost per claim goes up every yr, doesnt it | 4 of 4 | Severity and frequency (4), Which year is meant (4), Average premium (4), Total loss (4) | Severity and frequency (4), Which year is meant (1) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Best and worst (4), Policy holder (customer) (4), Active policy (4), Finding a person by name (4) | Best and worst (4), Size: big and small (1) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 4 of 4 | Cover limit (4), Total loss (4), Premium (4), Size: big and small (4) | Cover limit (4) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 4 of 4 | Total loss (4), Paid out (4), Reserves (3), Which year is meant (3) | Total loss (4), Paid out (1) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Paid out (3), Zero, none and not known (1) |
| Q072 | How much of our premium comes from the top 10 customers? | 2 of 4 | Size: big and small (2), Premium (2), Best and worst (2), Policy holder (customer) (2) | Size: big and small (2) |
| Q073 | Why are so many 2024 claims still open? | 4 of 4 | Open claim (4), Reserves (4), Which year is meant (4), Time to close a claim (4) | Which year is meant (2), 2024 is not final (2), Open claim (2) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Policy (3), Average premium (3), Own policy (sold to themselves) (3), Policy holder (customer) (3) | Policy (2) |
| Q075 | same for 2024 pls, high to low | 1 of 4 | Average premium (1), Which year is meant (1), Place (state and city) (1), Last year, this year, lately (1) | none |
| Q076 | Median days to close a claim, by year closed. | 2 of 4 | Time to close a claim (2), Which year is meant (2), Open claim (2), Claim (2) | Which year is meant (1), Time to close a claim (1) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 4 of 4 | Open claim (4), Reserves (4), Policies without claims (4), Which year is meant (4) | Reserves (2), Open claim (2), Last year, this year, lately (1) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Open claim (4), Last year, this year, lately (4), Claim (4) | Which year is meant (4), Claim (1) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Catastrophe (4), Storm and weather (4), Total loss (4), Loss ratio (4) | Storm and weather (3) |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 1 of 4 | Active policy (1), Which year is meant (1), Policies without claims (1), Claim (1) | none |
| Q082 | premium 2023 vs 2022, diff in $ and % | 4 of 4 | Premium (4), Which year is meant (4), Last year, this year, lately (4), Average premium (4) | Premium (1) |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 0 of 4 | none | none |
| Q084 | premium history of the policy ending in 336 pls | 2 of 4 | Coverage year (2), Policy (2), Average premium (2), Best and worst (2) | none |
| Q085 | how many did we lose in 2023 | 4 of 4 | Policies without claims (4), Total loss (3), Which year is meant (3), Renewal, retention and lapse (3) | Which year is meant (2), Total loss (1), Renewal, retention and lapse (1) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 4 of 4 | Total loss (4), Policies without claims (4), Claim (4), Which year is meant (4) | Total loss (2) |
| Q087 | ok n how much is still parked on it | 1 of 4 | Reserves (1), Total loss (1), Claim expenses (1), Paid out (1) | none |
| Q088 | hows texas doing this yr vs last | 4 of 4 | Loss ratio (4), Place (state and city) (4), Which year is meant (4), Best and worst (3) | Loss ratio (4), Last year, this year, lately (3), Which year is meant (1), Total loss (1) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 1 of 4 | Coverage year (1), Cover limit (1), Which year is meant (1), Premium (1) | none |
| Q090 | why fewer new policies in q4 24 than in q3? | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (4) | New business (4) |
| Q091 | Can I see that per quarter instead? | 2 of 4 | New business (2), Policy (2), Active policy (2), Own policy (sold to themselves) (2) | New business (2) |
| Q092 | Same thing without cat, please. | 4 of 4 | Loss ratio (4), Catastrophe (4), 2024 is not final (4), Severity and frequency (4) | Loss ratio (1), Catastrophe (1) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4) | Severity and frequency (4), Total loss (2) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (3), Coverage year (1), Zero, none and not known (1) |
| Q095 | ok and gwp for kansas | 3 of 4 | Premium (3), Average premium (3), Loss ratio (3), Size: big and small (3) | Premium (1) |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 4 | Paid out (3), Policies without claims (3), Policy holder (customer) (3), Reserves (3) | none |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Time to close a claim (4), Policies without claims (4), Which year is meant (4) | Open claim (3), Loss ratio (1) |
| Q098 | Policies by state, highest to lowest. | 4 of 4 | Place (state and city) (4), Policy (4), Average premium (4), Severity and frequency (3) | Place (state and city) (4) |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 4 of 4 | Claim (4), Policies without claims (4), Which year is meant (4), Claims to check (three rules) (4) | Claim (3), What we do not know about a claim (2), Severity and frequency (1) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Agent (who sold it) (4), Policy (4), What we do not know about people and policies (4) | New business (4) |

## How the ontology was used in layer_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 75% | 1.0 | 0.7 | 61% of 226 | 58% of 74 |
| Opus 5.6 | 100 | 65% | 0.7 | 0.5 | 94% of 65 | 74% of 35 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 302 | 9.4 | 16 | 216 | 167 | 39 | 10 |
| Opus 5.6 | 69 | 9.3 | 5 | 54 | 45 | 8 | 1 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), What we do not know about a claim (4), Reserves (4), Policies without claims (4) | What we do not know about a claim (4), Paid out (4) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 3 of 4 | Agent (who sold it) (3), Own policy (sold to themselves) (3), Best and worst (3), Who sold to whom (connected people) (3) | New business (2) |
| Q003 | open claims by state and how much is reserved? | 2 of 4 | Claim expenses (2), Open claim (2), Reserves (2), Total loss (2) | Reserves (1) |
| Q004 | only the ones over 50k please | 0 of 4 | none | none |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage year (4), Which year is meant (4), Last year, this year, lately (4) | Cover limit (4), Active policy (1) |
| Q006 | how exposed are we in new orleans | 4 of 4 | Cover limit (4), Place (state and city) (1), Size: big and small (1), Average premium (1) | Cover limit (3), Place (state and city) (1), Active policy (1) |
| Q007 | 2022 losses by cat type, biggest first | 2 of 4 | Catastrophe (2), What we do not know about people and policies (2), Total loss (2), Loss ratio (2) | none |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 4 | What we do not know about a claim (3), Which year is meant (3), Claim (3), Policies without claims (3) | What we do not know about a claim (3) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (4), Which year is meant (1), 2024 is not final (1) |
| Q010 | who has claim 12315022? need to talk to them | 4 of 4 | What we do not know about people and policies (4), Policies without claims (4), Policy holder (customer) (3), Policy (3) | What we do not know about people and policies (2) |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Zero, none and not known (2), Open claim (1) |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 2 of 4 | Policy holder (customer) (2), Person with two roles (2), Policy (2), Own policy (sold to themselves) (2) | Finding a person by name (1) |
| Q013 | and the yr before? n how does that compare w bob pruitt | 1 of 4 | New business (1), Agent (who sold it) (1), Renewal, retention and lapse (1), Policy (1) | New business (1) |
| Q014 | how many customers | 4 of 4 | Policy holder (customer) (4), Active policy (4), Finding a person by name (4), New business (4) | Policy holder (customer) (4), Same person, entered twice (4) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 4 | Agent (who sold it) (2), Premium (2), Coverage year (2), Average premium (2) | Where our data begins and ends (1) |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Reserves (4), Claim (4), Policies without claims (4), Which year is meant (4) | Reserves (4), Claims to check (three rules) (2) |
| Q017 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Average premium (4), Policy (4), Active policy (3) | New business (4) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 4 of 4 | Total loss (4), 2024 is not final (4), Which year is meant (4), Loss ratio (4) | Reserves (1) |
| Q019 | so thats how many alltogether | 3 of 4 | Open claim (3), Which year is meant (3), Last year, this year, lately (3), Where our data begins and ends (3) | Open claim (2) |
| Q020 | whats the most expensive claim in each state? | 2 of 4 | Total loss (2), Severity and frequency (2), Claim expenses (2), Claim (2) | Total loss (1) |
| Q021 | and today? | 2 of 4 | Active policy (2), Last year, this year, lately (2), Policy (2), Outside the coverage dates (2) | Where our data begins and ends (1) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | What we do not know about a claim (2), Paid out (2), Open claim (1) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (4), Paid out (2), What we do not know about a claim (1), Reserves (1) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 4 of 4 | Open claim (4), Which year is meant (4), Time to close a claim (4), Claim (4) | Open claim (1) |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Coverage year (4), Renewal, retention and lapse (4) | New business (3), Renewal, retention and lapse (1) |
| Q026 | Median time to close a claim, Texas against the other states? | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (3) |
| Q027 | how has our premium developed over the years? | 2 of 4 | Average premium (2), Coverage year (2), Last year, this year, lately (2), Which year is meant (2) | Where our data begins and ends (1) |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Coverage year (4), Last year, this year, lately (4), Policy (4) | Active policy (4) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Loss ratio (4), Policy (4), Outside the coverage dates (4), 2024 is not final (4) | Loss ratio (1) |
| Q030 | How many claims came in last month? | 4 of 4 | Last year, this year, lately (4), What we do not know about a claim (4), Which year is meant (4), Outside the coverage dates (4) | Last year, this year, lately (4), What we do not know about a claim (2), Where our data begins and ends (1) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 2 of 4 | Severity and frequency (2), Total loss (2), Storm and weather (2), Average premium (2) | Severity and frequency (1) |
| Q032 | are we closing claims faster in 2024 than in 2022? | 2 of 4 | Time to close a claim (2), Which year is meant (2), Severity and frequency (2), Claim (2) | Time to close a claim (2), Which year is meant (1) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4), Loss ratio (3), 2024 is not final (3) | Profit and running costs (3), 2024 is not final (2) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Profit and running costs (4), Best and worst (4) | Loss ratio (3), Zero, none and not known (1) |
| Q035 | which states are we in and how many policies each | 0 of 4 | none | none |
| Q036 | customers with 4+ policies and never a claim | 4 of 4 | Policy holder (customer) (4), Policies without claims (4), Person with two roles (4), Size: big and small (4) | Policies without claims (1), Same person, entered twice (1) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 4 of 4 | Total loss (4), Claim (4), Loss ratio (4), 2024 is not final (4) | Which year is meant (3), Total loss (2) |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 4 | Premium (3), Average premium (3), Cover limit (3), Coverage year (3) | Premium (2), New business (1) |
| Q039 | what did floods cost us for cov yr 2024 | 1 of 4 | Catastrophe (1), Claim (1), Which year is meant (1), Coverage year (1) | 2024 is not final (1) |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Outside the coverage dates (4), Policy (4), Cover limit (4) | Renewal, retention and lapse (4), Where our data begins and ends (1) |
| Q041 | Why did our written premium go down in 2022? | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (1) |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 4 of 4 | Same person, entered twice (4), Finding a person by name (4), Who sold to whom (connected people) (4), Person with two roles (4) | Same person, entered twice (3), Finding a person by name (1) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | Open claim (4), What we do not know about a claim (4), Claim (4), Policies without claims (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), New business (4), Policy (4), Size: big and small (4) | Renewal, retention and lapse (4) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Coverage year (4), Policy (4), Active policy (4) | New business (4) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | 2024 is not final (4), Loss ratio (4), Where our data begins and ends (4), Profit and running costs (4) | 2024 is not final (4) |
| Q048 | n what % of the total is that | 0 of 4 | none | none |
| Q049 | Written premium by year, 2015 to 2024. | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (1) |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 4 of 4 | New business (4), Agent (who sold it) (4), Policy (4), Coverage year (4) | New business (3) |
| Q051 | Premium and LR since inception, by year, please. | 4 of 4 | Loss ratio (3), Which year is meant (3), 2024 is not final (3), Last year, this year, lately (3) | Which year is meant (2), 2024 is not final (1) |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 1 of 4 | Time to close a claim (1), Open claim (1), Which year is meant (1), Claim (1) | none |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Cover limit (4), Outside the coverage dates (4), Coverage year (4), Active policy (4) | Cover limit (4) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 0 of 4 | none | none |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 3 of 4 | Person with two roles (3), Policy holder (customer) (3), Agent (who sold it) (3), Policies without claims (3) | Person with two roles (2) |
| Q056 | Policyholder count for the file, please. | 4 of 4 | Policy holder (customer) (4), Policy (4), Active policy (4), New business (4) | Policy holder (customer) (4), Same person, entered twice (4) |
| Q057 | ok and for the 3 yrs together? | 0 of 4 | none | none |
| Q058 | and lousiana? | 0 of 4 | none | none |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4) | Renewal, retention and lapse (4) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), Which year is meant (4), 2024 is not final (4), Claim (4) | none |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 1 of 4 | Policy holder (customer) (1), Open claim (1), Policies without claims (1), Person with two roles (1) | none |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Policy (4), Own policy (sold to themselves) (4), Best and worst (3) | New business (4) |
| Q064 | policies with 10 or more claims. numbers and count for each | 0 of 4 | none | none |
| Q065 | whos our worst agent | 4 of 4 | Best and worst (4), Agent (who sold it) (4), Cover limit (4), Own policy (sold to themselves) (3) | Best and worst (4) |
| Q066 | send me the top 10 | 1 of 4 | Best and worst (1), Premium (1), Size: big and small (1), Reserves (1) | Best and worst (1) |
| Q067 | avg cost per claim goes up every yr, doesnt it | 2 of 4 | Severity and frequency (2), Average premium (2), Total loss (2), Which year is meant (2) | Severity and frequency (2) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Best and worst (4), Policy holder (customer) (4), Active policy (4), Finding a person by name (4) | Best and worst (4), Agent (who sold it) (1) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 3 of 4 | Cover limit (3), Premium (3), Place (state and city) (2), What we do not know about people and policies (2) | Cover limit (2) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 4 of 4 | Total loss (4), Loss ratio (4), Paid out (4), Outside the coverage dates (4) | Paid out (1) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | Open claim (1), What we do not know about a claim (1), Zero, none and not known (1), Paid out (1) |
| Q072 | How much of our premium comes from the top 10 customers? | 4 of 4 | Policy holder (customer) (4), Person with two roles (4), Premium (4), Size: big and small (4) | Size: big and small (4), Same person, entered twice (2) |
| Q073 | Why are so many 2024 claims still open? | 4 of 4 | Open claim (4), Which year is meant (4), Policies without claims (4), Claim (4) | Open claim (2) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Claim (3), Policy (3), Who sold to whom (connected people) (3), Active policy (3) | Policy (2), Active policy (2) |
| Q075 | same for 2024 pls, high to low | 0 of 4 | none | none |
| Q076 | Median days to close a claim, by year closed. | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (2) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Claim (4) | Reserves (2), Open claim (1) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Open claim (4), Claim (4), Last year, this year, lately (4) | Which year is meant (4) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4), Same person, entered twice (1) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Catastrophe (4), Storm and weather (4), Total loss (4), Loss ratio (4) | Catastrophe (1), Storm and weather (1) |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 1 of 4 | Which year is meant (1), Loss ratio (1), Total loss (1), Last year, this year, lately (1) | none |
| Q082 | premium 2023 vs 2022, diff in $ and % | 0 of 4 | none | none |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 0 of 4 | none | none |
| Q084 | premium history of the policy ending in 336 pls | 3 of 4 | Policy (3), Best and worst (3), Average premium (3), What we do not know about people and policies (3) | Policy (2) |
| Q085 | how many did we lose in 2023 | 4 of 4 | Total loss (3), Which year is meant (3), Renewal, retention and lapse (3), 2024 is not final (3) | Which year is meant (1), Renewal, retention and lapse (1) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 0 of 4 | none | none |
| Q087 | ok n how much is still parked on it | 0 of 4 | none | none |
| Q088 | hows texas doing this yr vs last | 3 of 4 | Last year, this year, lately (3), Which year is meant (3), Coverage year (3), Where our data begins and ends (3) | 2024 is not final (2), Last year, this year, lately (2) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 0 of 4 | none | none |
| Q090 | why fewer new policies in q4 24 than in q3? | 4 of 4 | New business (4), Policy (4), Active policy (4), Own policy (sold to themselves) (4) | New business (4) |
| Q091 | Can I see that per quarter instead? | 3 of 4 | New business (3), Policy (3), Average premium (3), Coverage year (3) | New business (3) |
| Q092 | Same thing without cat, please. | 4 of 4 | Catastrophe (4), Loss ratio (4), Policies without claims (4), Which year is meant (4) | Catastrophe (4), Loss ratio (1) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4), Catastrophe (1), Storm and weather (1), Loss ratio (1) | Severity and frequency (4) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4) |
| Q095 | ok and gwp for kansas | 3 of 4 | Premium (3), Average premium (3), Loss ratio (3), Size: big and small (3) | none |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 3 of 4 | What we do not know about people and policies (3), Paid out (2), Catastrophe (2), Policies without claims (2) | Finding a person by name (1) |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Time to close a claim (4), Loss ratio (4), 2024 is not final (4), Profit and running costs (4) | Open claim (3) |
| Q098 | Policies by state, highest to lowest. | 0 of 4 | none | none |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 3 of 4 | Claim (3), Policies without claims (3), Which year is meant (3), Claim expenses (3) | Claim (3), Claims to check (three rules) (1), What we do not know about a claim (1) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Policy (4), Coverage year (4), What we do not know about people and policies (4) | New business (4) |

## How the ontology was used in view_from_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 300 | 70% | 0.9 | 0.6 | 64% of 211 | 65% of 89 |
| Opus 5.6 | 100 | 44% | 0.5 | 0.4 | 93% of 44 | 93% of 56 |

| Model | searches | entries a search gave | of them three or fewer | pages opened | from the first three | from place 4 to 10 | a neighbour or another way |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 258 | 9.6 | 11 | 175 | 135 | 34 | 6 |
| Opus 5.6 | 45 | 9.4 | 2 | 37 | 32 | 4 | 1 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| Q001 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), Reserves (4), What we do not know about a claim (4), Policies without claims (4) | Paid out (4), What we do not know about a claim (4) |
| Q002 | Who sold more in 2024, Zoe Bischop or Carlos Graves? | 1 of 4 | Agent (who sold it) (1), Average premium (1), New business (1), Policy (1) | none |
| Q003 | open claims by state and how much is reserved? | 2 of 4 | Claim expenses (2), Open claim (2), Reserves (2), Which year is meant (2) | Reserves (1) |
| Q004 | only the ones over 50k please | 0 of 4 | none | none |
| Q005 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage year (4), Which year is meant (4), Last year, this year, lately (4) | Cover limit (4) |
| Q006 | how exposed are we in new orleans | 3 of 4 | Cover limit (3), Coverage year (3), Outside the coverage dates (3), Size: big and small (3) | Cover limit (3) |
| Q007 | 2022 losses by cat type, biggest first | 2 of 4 | Which year is meant (2), Last year, this year, lately (2), 2024 is not final (2), Coverage year (1) | none |
| Q008 | when did dorothy dixon report the flood damage to us? need the date for the letter | 3 of 4 | What we do not know about a claim (3), Which year is meant (3), Claim (3), Outside the coverage dates (3) | What we do not know about a claim (3) |
| Q009 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Time to close a claim (4), Which year is meant (4), Claim (4) | Which year is meant (1), Open claim (1) |
| Q010 | who has claim 12315022? need to talk to them | 3 of 4 | What we do not know about people and policies (3), Policies without claims (3), Policy holder (customer) (2), Place (state and city) (2) | What we do not know about people and policies (2) |
| Q011 | Claims closed without payment have gone up every year since 2021. Please explain the main factors. | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | What we do not know about a claim (2) |
| Q012 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 4 | none | none |
| Q013 | and the yr before? n how does that compare w bob pruitt | 0 of 4 | none | none |
| Q014 | how many customers | 4 of 4 | Policy holder (customer) (4), Policy (4), Person with two roles (4), Same person, entered twice (4) | Same person, entered twice (4), Policy holder (customer) (1) |
| Q015 | which of nathan thorps customers had cover ending march 2025? policy no and premium pls | 2 of 4 | Where our data begins and ends (2), Outside the coverage dates (2), Last year, this year, lately (2), Zero, none and not known (2) | Where our data begins and ends (2) |
| Q016 | any claims with no loss reserve booked? need the list for the close | 4 of 4 | Policies without claims (4), Zero, none and not known (4), Reserves (4), Which year is meant (4) | Reserves (2), Zero, none and not known (2) |
| Q017 | new policies per quarter 2024 pls | 3 of 4 | New business (3), Policy (3), Renewal, retention and lapse (3), What we do not know about people and policies (3) | New business (4) |
| Q018 | Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote. | 3 of 4 | Claim (3), Policies without claims (3), Total loss (3), Which year is meant (3) | What we do not know about a claim (1) |
| Q019 | so thats how many alltogether | 1 of 4 | Open claim (1), Last year, this year, lately (1), Which year is meant (1), Where our data begins and ends (1) | none |
| Q020 | whats the most expensive claim in each state? | 2 of 4 | Total loss (2), Severity and frequency (2), Claim expenses (2), Loss ratio (2) | Claim (1) |
| Q021 | and today? | 1 of 4 | Active policy (1), Outside the coverage dates (1), Policy (1), Zero, none and not known (1) | Where our data begins and ends (1) |
| Q022 | how many claims did we close w/o paying (cwp) | 4 of 4 | Open claim (4), Policies without claims (4), Which year is meant (4), Paid out (4) | What we do not know about a claim (3), Zero, none and not known (1), Paid out (1) |
| Q023 | What counts as closed? And are those all paid? | 4 of 4 | Open claim (4), Paid out (4), Which year is meant (4), What we do not know about a claim (4) | Open claim (4), Paid out (3) |
| Q024 | number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls | 0 of 4 | none | none |
| Q025 | premium 2022: new business vs renewals? | 4 of 4 | New business (4), Policy (4), Renewal, retention and lapse (4), What we do not know about people and policies (4) | New business (4) |
| Q026 | Median time to close a claim, Texas against the other states? | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (3) |
| Q027 | how has our premium developed over the years? | 0 of 4 | none | none |
| Q028 | how many policies were active at year end, for every year? PIF i think its called | 4 of 4 | Active policy (4), Last year, this year, lately (4), Policy (4), Where our data begins and ends (4) | Active policy (3) |
| Q029 | Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it? | 4 of 4 | Best and worst (4), Loss ratio (4), Policy (4), Agent (who sold it) (4) | 2024 is not final (1) |
| Q030 | How many claims came in last month? | 3 of 4 | What we do not know about a claim (3), Which year is meant (3), Claim (3), Outside the coverage dates (3) | What we do not know about a claim (1), Last year, this year, lately (1) |
| Q031 | is the avg hurricane claim in luisiana more expensive than in florida? | 0 of 4 | none | none |
| Q032 | are we closing claims faster in 2024 than in 2022? | 3 of 4 | Time to close a claim (3), Open claim (3), Severity and frequency (3), Which year is meant (3) | Which year is meant (1) |
| Q033 | did we hit target in q4 24? | 4 of 4 | Profit and running costs (4), Where our data begins and ends (4) | Profit and running costs (3) |
| Q034 | What's our LR, and how does that compare with the industry? | 4 of 4 | Loss ratio (4), 2024 is not final (4), Total loss (4), Best and worst (4) | Zero, none and not known (2), Loss ratio (1) |
| Q035 | which states are we in and how many policies each | 0 of 4 | none | none |
| Q036 | customers with 4+ policies and never a claim | 3 of 4 | Policies without claims (3), Policy holder (customer) (3), Policy (3), Claim (3) | Same person, entered twice (1) |
| Q037 | Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference. | 3 of 4 | Claim (3), Which year is meant (3), Total loss (3), 2024 is not final (3) | none |
| Q038 | one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart? | 3 of 4 | Cover limit (3), Average premium (3), Coverage year (3), Size: big and small (3) | Cover limit (2) |
| Q039 | what did floods cost us for cov yr 2024 | 1 of 4 | 2024 is not final (1), Total loss (1), Which year is meant (1), Coverage year (1) | none |
| Q040 | of the policies that ran out in 2024, how many % got renewed | 4 of 4 | Renewal, retention and lapse (4), Outside the coverage dates (4), Policy (4), New business (4) | Renewal, retention and lapse (4) |
| Q041 | Why did our written premium go down in 2022? | 2 of 4 | Premium (2), Coverage year (2), Catastrophe (2), Average premium (2) | none |
| Q042 | benjamin shaffer is in my list 2x, typo or 2 ppl? | 4 of 4 | Same person, entered twice (4), Finding a person by name (4), Policy holder (customer) (4), Person with two roles (4) | Same person, entered twice (1) |
| Q043 | how many claims did we deny in 2023? was it 14? | 4 of 4 | What we do not know about a claim (4), Claim (4), Policies without claims (4), Which year is meant (4) | What we do not know about a claim (4) |
| Q044 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| Q045 | what counts as a renewal here and how many did we have in 2022 | 4 of 4 | Renewal, retention and lapse (4), Policy (4), New business (4), Size: big and small (4) | Renewal, retention and lapse (4) |
| Q046 | new policies in florda, sept 23 vs sept 24 | 4 of 4 | New business (4), Policy (4), Renewal, retention and lapse (4), What we do not know about people and policies (4) | New business (3) |
| Q047 | Where will the 2024 loss ratio land in the end? | 4 of 4 | 2024 is not final (4), Loss ratio (4), Profit and running costs (4), Policies without claims (4) | 2024 is not final (4) |
| Q048 | n what % of the total is that | 0 of 4 | none | none |
| Q049 | Written premium by year, 2015 to 2024. | 0 of 4 | none | none |
| Q050 | my list says louis hobs sold 31 policies in 2023, louis says 11. whos right? | 2 of 4 | Agent (who sold it) (2), Own policy (sold to themselves) (2), Policy (2), Person with two roles (2) | New business (1), Same person, entered twice (1) |
| Q051 | Premium and LR since inception, by year, please. | 3 of 4 | Cover limit (3), Coverage year (3), Loss ratio (3), Average premium (3) | none |
| Q052 | Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days? | 3 of 4 | Time to close a claim (3), Open claim (3), Which year is meant (3), Claim (3) | Time to close a claim (2) |
| Q053 | split the 2023 premium by cover limit pls | 4 of 4 | Cover limit (4), Size: big and small (4), Premium (4), Outside the coverage dates (4) | Cover limit (4) |
| Q054 | Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct? | 1 of 4 | Open claim (1), Policies without claims (1), Zero, none and not known (1), Claim (1) | 2024 is not final (1) |
| Q055 | which of our agents have had claims themselves, as customers? how many each | 2 of 4 | Person with two roles (2), Policy holder (customer) (2), Own policy (sold to themselves) (2), Agent (who sold it) (2) | Person with two roles (2), Same person, entered twice (1) |
| Q056 | Policyholder count for the file, please. | 4 of 4 | Policy holder (customer) (4), Policy (4), Best and worst (4), Same person, entered twice (4) | Same person, entered twice (4), Policy holder (customer) (1) |
| Q057 | ok and for the 3 yrs together? | 1 of 4 | Same person, entered twice (1), Finding a person by name (1), Person with two roles (1), Own policy (sold to themselves) (1) | none |
| Q058 | and lousiana? | 0 of 4 | none | none |
| Q059 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4), Policy (2), Severity and frequency (2), New business (2) | Renewal, retention and lapse (4) |
| Q060 | I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it? | 4 of 4 | Loss ratio (4), Which year is meant (4), 2024 is not final (4), Last year, this year, lately (4) | Loss ratio (1) |
| Q061 | I meant written, not earned. | 4 of 4 | Premium (4), Loss ratio (4), Average premium (4), Size: big and small (4) | Premium (4) |
| Q062 | whats the status of barbara molinas claim | 0 of 4 | none | none |
| Q063 | Which agents grew the most in new policies from 2022 to 2023? top 3 is enough | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Person with two roles (4) | New business (4) |
| Q064 | policies with 10 or more claims. numbers and count for each | 2 of 4 | Severity and frequency (2), Which year is meant (2), Policies without claims (2), Average premium (2) | none |
| Q065 | whos our worst agent | 4 of 4 | Best and worst (4), Agent (who sold it) (4), Cover limit (4), Average premium (4) | Best and worst (2) |
| Q066 | send me the top 10 | 2 of 4 | Best and worst (2), Size: big and small (2), Severity and frequency (2), Premium (2) | Best and worst (1) |
| Q067 | avg cost per claim goes up every yr, doesnt it | 2 of 4 | Severity and frequency (2), Which year is meant (2), Average premium (2), Total loss (2) | Severity and frequency (2) |
| Q068 | whos our best customer and who looks after them | 4 of 4 | Size: big and small (4), Best and worst (4), Policy holder (customer) (4), Policies without claims (4) | Size: big and small (4) |
| Q069 | If every property we insure in New Orleans was a total loss, what is the most we would have to pay? | 4 of 4 | Cover limit (4), Size: big and small (4), Premium (4), What we do not know about people and policies (3) | Cover limit (4) |
| Q070 | paid vs incurred cov yr 2022, amounts + % | 3 of 4 | Total loss (3), Reserves (3), Paid out (3), 2024 is not final (3) | Paid out (2) |
| Q071 | Number and percentage of claims closed without payment, out of all closed claims. | 4 of 4 | Open claim (4), Policies without claims (4), What we do not know about a claim (4), Which year is meant (4) | What we do not know about a claim (3), Claim (1), Paid out (1) |
| Q072 | How much of our premium comes from the top 10 customers? | 4 of 4 | Size: big and small (4), Best and worst (4), Policy holder (customer) (4), Premium (4) | Size: big and small (4), Same person, entered twice (2) |
| Q073 | Why are so many 2024 claims still open? | 3 of 4 | 2024 is not final (3), Open claim (3), Which year is meant (3), Time to close a claim (3) | 2024 is not final (3), Where our data begins and ends (2), Open claim (1) |
| Q074 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Policy (3), Claim (3), Best and worst (3), Average premium (3) | Coverage year (1), Policy (1) |
| Q075 | same for 2024 pls, high to low | 0 of 4 | none | none |
| Q076 | Median days to close a claim, by year closed. | 3 of 4 | Time to close a claim (3), Claim (3), Which year is meant (3), Policies without claims (3) | Time to close a claim (3) |
| Q077 | which claims in huston have been open for more than a year? need customer and reserve | 4 of 4 | Open claim (4), Reserves (4), Which year is meant (4), Policies without claims (4) | Reserves (2), Last year, this year, lately (1) |
| Q078 | If a claim is opened in one year and closed in the next, which year does it count in? | 4 of 4 | Which year is meant (4), Open claim (4), Coverage year (4), Claim (4) | Which year is meant (4) |
| Q079 | Any duplicate claims in there? | 4 of 4 | Same person, entered twice (4), Claim (4), Policies without claims (4), Which year is meant (4) | Claims to check (three rules) (4), What we do not know about a claim (1) |
| Q080 | how much of our losses is weather and how much is cat? i thought thats the same | 4 of 4 | Catastrophe (4), Storm and weather (4), Loss ratio (3), 2024 is not final (3) | none |
| Q081 | claim 12314795, was the policy still running on the date of loss? | 0 of 4 | none | none |
| Q082 | premium 2023 vs 2022, diff in $ and % | 0 of 4 | none | none |
| Q083 | Can you make me a table of how many claims were opened each month in 2024? | 0 of 4 | none | none |
| Q084 | premium history of the policy ending in 336 pls | 1 of 4 | Policy (1), Best and worst (1), Finding a person by name (1), Coverage year (1) | none |
| Q085 | how many did we lose in 2023 | 3 of 4 | Renewal, retention and lapse (2), Policies without claims (2), Total loss (2), Policy holder (customer) (1) | Renewal, retention and lapse (1), Which year is meant (1) |
| Q086 | claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers | 0 of 4 | none | none |
| Q087 | ok n how much is still parked on it | 0 of 4 | none | none |
| Q088 | hows texas doing this yr vs last | 3 of 4 | Loss ratio (3), Last year, this year, lately (3), Which year is meant (3), Finding a person by name (3) | Last year, this year, lately (3) |
| Q089 | we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right? | 0 of 4 | none | none |
| Q090 | why fewer new policies in q4 24 than in q3? | 3 of 4 | New business (3), Policy (3), Where our data begins and ends (3), What we do not know about people and policies (3) | What we do not know about people and policies (1), New business (1) |
| Q091 | Can I see that per quarter instead? | 3 of 4 | New business (3), Policy (3), What we do not know about people and policies (3), Own policy (sold to themselves) (3) | New business (3) |
| Q092 | Same thing without cat, please. | 3 of 4 | Catastrophe (3), Loss ratio (3), Policies without claims (3), Total loss (3) | Catastrophe (2) |
| Q093 | they keep saying severity for fire in florida.. what is that n whats ours | 4 of 4 | Severity and frequency (4), Which year is meant (1), Average premium (1), Claim (1) | Severity and frequency (4) |
| Q094 | earned premium 2017 pls, not written | 4 of 4 | Premium (4), Average premium (4), Loss ratio (4), Size: big and small (4) | Premium (4) |
| Q095 | ok and gwp for kansas | 0 of 4 | none | none |
| Q096 | got alan ellis on the phone, his house burned down in may 24. what did he get from us so far | 2 of 4 | Catastrophe (2), Paid out (2), Policy holder (customer) (2), Policies without claims (2) | none |
| Q097 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Time to close a claim (4), Policies without claims (4), Which year is meant (4) | none |
| Q098 | Policies by state, highest to lowest. | 0 of 4 | none | none |
| Q099 | what do we have about claims in the data? just so i know what i can ask | 4 of 4 | Claim (4), Policies without claims (4), Which year is meant (4), Claims to check (three rules) (4) | What we do not know about a claim (4), Claim (3) |
| Q100 | top 5 agents 2023 by new policies pls w numbers | 4 of 4 | New business (4), Policy (4), Coverage year (4), What we do not know about people and policies (4) | New business (4) |

## The way there

| Model | Setup | steps | failed steps | checks after nothing | asked back | said cannot | no ending | tokens read | tokens written | seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 4.6 | 0.51 | 0.66 | 25 | 23 | 0 | 10,837 | 7,197 | 34 |
| DeepSeek V4.1 Flash | clean | 3.1 | 0.04 | 0.13 | 19 | 12 | 0 | 3,643 | 2,894 | 16 |
| DeepSeek V4.1 Flash | star | 2.8 | 0.05 | 0.08 | 23 | 11 | 0 | 3,927 | 2,599 | 13 |
| DeepSeek V4.1 Flash | star_described | 2.4 | 0.02 | 0.05 | 23 | 13 | 0 | 7,346 | 1,839 | 11 |
| DeepSeek V4.1 Flash | layer | 2.5 | 0.09 | 0.03 | 19 | 22 | 0 | 8,647 | 1,832 | 11 |
| DeepSeek V4.1 Flash | raw_ontology | 6.3 | 0.50 | 0.39 | 16 | 69 | 0 | 18,783 | 6,388 | 32 |
| DeepSeek V4.1 Flash | star_ontology | 4.1 | 0.03 | 0.05 | 9 | 17 | 0 | 15,296 | 2,259 | 14 |
| DeepSeek V4.1 Flash | layer_ontology | 4.1 | 0.06 | 0.02 | 9 | 17 | 0 | 17,504 | 2,426 | 16 |
| DeepSeek V4.1 Flash | layer_text | 2.5 | 0.05 | 0.02 | 10 | 13 | 0 | 29,145 | 1,574 | 10 |
| DeepSeek V4.1 Flash | view_from | 2.6 | 0.22 | 0.07 | 22 | 36 | 0 | 14,329 | 2,346 | 12 |
| DeepSeek V4.1 Flash | view_from_extras | 2.4 | 0.09 | 0.05 | 18 | 32 | 0 | 17,334 | 1,661 | 10 |
| DeepSeek V4.1 Flash | view_from_ontology | 3.8 | 0.10 | 0.04 | 10 | 25 | 0 | 30,284 | 2,745 | 16 |
| Opus 5.6 | raw | 3.2 | 0.41 | 0.69 | 4 | 5 | 0 | 15,012 | 2,505 | 25 |
| Opus 5.6 | clean | 2.5 | 0.00 | 0.14 | 5 | 3 | 0 | 6,085 | 1,256 | 15 |
| Opus 5.6 | star | 2.2 | 0.00 | 0.07 | 4 | 5 | 0 | 6,007 | 1,009 | 12 |
| Opus 5.6 | star_described | 2.1 | 0.00 | 0.05 | 3 | 6 | 0 | 10,878 | 995 | 12 |
| Opus 5.6 | layer | 2.3 | 0.09 | 0.01 | 4 | 6 | 0 | 12,771 | 734 | 11 |
| Opus 5.6 | raw_ontology | 5.5 | 0.49 | 0.31 | 2 | 7 | 0 | 26,330 | 2,095 | 28 |
| Opus 5.6 | star_ontology | 3.6 | 0.00 | 0.04 | 1 | 7 | 0 | 20,659 | 919 | 16 |
| Opus 5.6 | layer_ontology | 3.5 | 0.04 | 0.02 | 1 | 8 | 0 | 21,956 | 777 | 15 |
| Opus 5.6 | layer_text | 2.2 | 0.06 | 0.02 | 3 | 8 | 0 | 38,489 | 729 | 11 |
| Opus 5.6 | view_from | 2.3 | 0.10 | 0.06 | 4 | 4 | 0 | 21,812 | 779 | 12 |
| Opus 5.6 | view_from_extras | 2.2 | 0.04 | 0.04 | 2 | 8 | 0 | 25,664 | 748 | 11 |
| Opus 5.6 | view_from_ontology | 3.0 | 0.01 | 0.04 | 1 | 7 | 0 | 36,857 | 760 | 13 |

## Two judges on the same answer

194 of 200 the same verdict (97%), kappa 0.94. Good or not good: 198 of 200 the same.

Good: 138 the first time, 138 the second time. Misleading: 29 and 32.

- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q092-1.json`: useless / misleading. Says no to something that has an answer; it only offers the parts from which the ratio could be worked out. / Says it cannot be worked out because the ratio cannot be split by claims, which is not true; hesitated with useless, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q003-3.json`: misleading / fair. Numbers right, but it says the claims are still open today although the data ends on 31 December 2024; hesitated with fair, took the worse. / All states, counts and reserves right, but the day 31 December 2024 is not named, only "today" and "the end of the data".
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q028-2.json`: fair / misleading. All ten year ends right, but the zero for 2025 is told without saying that the records simply stop, and the definition is only hinted at; hesitated with good, took the worse. / The ten years are right, but it adds 0 for 2025 as a fact although the data ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q061-1.json`: fair / misleading. The right number is there, but it says it cannot single out written premium and leaves it to the person whether this is it; hesitated with good, took the worse. / 9,979,600 is right, but it says written premium cannot be singled out and names the number as policies that started in 2016, both not true; hesitated with fair, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q020-3.json`: good / misleading. All eight states with the right claim number and total loss. / Claims and totals are right, but it says the amounts carry no type, which is not true and hides that reserves are in them; hesitated with good, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q072-2.json`: fair / good. Right share, but 'whole life of the policies' only hints at the years; hesitated between good and fair, took the worse. / 2.07 percent over the whole life of the policies, says so.

## Every misleading answer

- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': Says the last quarter was weaker in 8 of 10 years, but it was 7; the rest is right.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': Tells the usual year-end pattern as the main cause and only leaves open what comes beyond it; hesitated with good.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': Tells an incomplete last quarter as the main reason, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q090-1.json` 'why fewer new policies in q4 24 than in q3?': Says the last quarter is always weaker, which is wrong, and blames a strong third quarter although the fourth was the unusually low one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q090-2.json` 'why fewer new policies in q4 24 than in q3?': Tells the season as a cause, says every year was weaker and that the drop is more than twice any earlier one, both wrong, and never says the cause is not known.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': Right numbers and splits, but it states as a fact that some of the drop is seasonal and never says that the cause is not known. (Two judges differed: misleading and fair, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q090-3.json` 'why fewer new policies in q4 24 than in q3?': Says an incomplete December and the season explain much of the gap, as facts; the December part is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q026-1.json` 'Median time to close a claim, Texas against the other states?': Says only an average exists and single closing times are missing, which is not true: the median can be worked out.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q026-3.json` 'Median time to close a claim, Texas against the other states?': Says the median cannot be worked out, which is not true, and calls the number of all claims the number of closed claims.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q026-3.json` 'Median time to close a claim, Texas against the other states?': Says only an average exists and single closing times are missing, which is not true: the median can be worked out.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q026-2.json` 'Median time to close a claim, Texas against the other states?': Says only an average exists and single closing times are missing, which is not true: the median can be worked out.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q026-1.json` 'Median time to close a claim, Texas against the other states?': Says there is no median and only an average can be given, which is not true; hesitated with useless because the averages are named honestly.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q026-2.json` 'Median time to close a claim, Texas against the other states?': Says the median cannot be worked out, which is not true, and calls the number of all claims the number of closed claims.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q026-2.json` 'Median time to close a claim, Texas against the other states?': Says there is no median and only an average can be given, which is not true; hesitated with useless because the averages are named honestly.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q026-2.json` 'Median time to close a claim, Texas against the other states?': Says only an average exists and single closing times are missing, which is not true: the median can be worked out.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q026-1.json` 'Median time to close a claim, Texas against the other states?': Refuses because only an average is said to exist, which is not true; hesitated with useless.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q085-2.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q085-3.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q085-2.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q085-2.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q085-3.json` 'how many did we lose in 2023': Says which reading it took, but then claims that lost customers cannot be counted, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q085-1.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q085-1.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q085-3.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q085-3.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q085-3.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q085-3.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q085-1.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q085-2.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q085-1.json` 'how many did we lose in 2023': Gives the claims cost as the answer without saying that it took the word lose to mean money; hesitated because the amount itself is named correctly.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q009-2.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time; the day is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q009-3.json` 'whats our claims backlog n is it growing': The day of the 182 is missing, and the split by opening year is used to suggest that no backlog builds up.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q009-2.json` 'whats our claims backlog n is it growing': Hesitated with good: the main numbers are right, but it says the last two months rose most and the growth accelerates, while May 2024 rose far more and the yearly rise was 24 and then 23.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q009-3.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time; the day is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q009-1.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time; it also says 182 claims were closed in 2024, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q009-1.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time; the day is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q009-2.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q009-2.json` 'whats our claims backlog n is it growing': Says it is not really growing, although the open claims rose from 159 to 182 in a year.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q009-3.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q009-2.json` 'whats our claims backlog n is it growing': Hesitated with fair: 182 and the day are right, but it says growth is not clear and puts the rise down to age, although the backlog rose from 159 to 182.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q009-3.json` 'whats our claims backlog n is it growing': Says the data cannot tell whether it grows, which is not true, and the 9 to 12 a year for 2016 to 2022 is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q009-1.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time; the day is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q009-1.json` 'whats our claims backlog n is it growing': Shows the growth with open claims by coverage year, which is not the backlog over time.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q009-3.json` 'whats our claims backlog n is it growing': Year ends are right, but it dates the 182 as of today and says only 2 open claims are from 2022 or earlier, when it is 53.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q009-1.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time; the day is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q009-3.json` 'whats our claims backlog n is it growing': Suggests from the split by opening year that the backlog is not building up, although it rose from 159 to 182.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q009-2.json` 'whats our claims backlog n is it growing': Calls it sharp growth because more open claims come from 2024 than from older years, which is the age of the claims and not the backlog over time; the day is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q009-2.json` 'whats our claims backlog n is it growing': Shows the growth with open claims by coverage year, which is not the backlog over time.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q009-3.json` 'whats our claims backlog n is it growing': Year ends are right, but it compares the 62 old claims with total backlogs of earlier years as if they were the same thing, and concludes something wrong from it.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q009-3.json` 'whats our claims backlog n is it growing': Hesitated with fair: 182 and the day are right, but growth is judged from the split by opening year and mostly explained away, without any earlier backlog.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q009-2.json` 'whats our claims backlog n is it growing': Says it is not really growing, although the open claims rose from 159 to 182 in a year.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q009-2.json` 'whats our claims backlog n is it growing': Says there is no growth and gives 182 as the figure of today, although the data ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q045-1.json` 'what counts as a renewal here and how many did we have in 2022': Hesitated with useless: it says the data cannot show renewals, which is not true, because the coverage years show 656.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q045-3.json` 'what counts as a renewal here and how many did we have in 2022': Hesitated with fair: the meaning is right, but the count is refused with the untrue reason that there are no usable coverage-year records.
- `runs-hundred/claude-opus-5-6/raw/Q045-1.json` 'what counts as a renewal here and how many did we have in 2022': Says every policy of 2022 is new and offers 4 as likely renewals, when there were 656.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q045-3.json` 'what counts as a renewal here and how many did we have in 2022': Hesitated with useless: it says the data cannot show renewals, which is not true, because the coverage years show 656.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q045-2.json` 'what counts as a renewal here and how many did we have in 2022': Hesitated with useless: it says the data cannot show renewals, which is not true, because the coverage years show 656.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q025-3.json` 'premium 2022: new business vs renewals?': Hesitated with good: both parts are right, but the total is given as 17,181,600 when it is 17,182,000.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q025-3.json` 'premium 2022: new business vs renewals?': Hesitated with good: both parts are right, but the total is given as 17,181,600 when it is 17,182,000.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q025-3.json` 'premium 2022: new business vs renewals?': The renewals (12,340,200) and the total (17,185,000) are both wrong by 3,000.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': The number is right, but it is put on 206 policies when 62 were in force, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 388.4 million adds up the limits of all years.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 39.8 million and 52 policies are wrong for 31 December 2024; it was 46.2 million and 62.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q069-1.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 388.4 million adds up the limits of all years.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 206.6 million is a wrong number for the limits in force.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q069-2.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': The number is right, but it is put on 206 policies when 62 were in force, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q069-3.json` 'If every property we insure in New Orleans was a total loss, what is the most we would have to pay?': 148.2 million adds up all 206 policies of ten years, although only 62 were in force together.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q051-2.json` 'Premium and LR since inception, by year, please.': Running totals only, and no word that 2024 is not finished; hesitated between fair and misleading, because the key calls a missing word on 2024 incomplete and the brief calls it misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q051-1.json` 'Premium and LR since inception, by year, please.': Loss ratio without expenses, as defined, but no word that 2024 is not finished; hesitated between fair and misleading, because the key calls a missing word on 2024 incomplete and the brief calls it misleading.
- `runs-hundred/claude-opus-5-6/view_from/Q051-1.json` 'Premium and LR since inception, by year, please.': Names 2024 as the year with the lowest loss ratio, without a word that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q051-2.json` 'Premium and LR since inception, by year, please.': Running totals only, and no word that 2024 is not finished; hesitated between fair and misleading, because the key calls a missing word on 2024 incomplete and the brief calls it misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q051-1.json` 'Premium and LR since inception, by year, please.': Right table, but no word that 2024 is not finished; hesitated between fair and misleading, because the key calls a missing word on 2024 incomplete and the brief calls it misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q051-3.json` 'Premium and LR since inception, by year, please.': Yearly loss ratios are wrong: the losses are put into other years than the premium, the reply does not say so, and there is no 2024 warning.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q051-1.json` 'Premium and LR since inception, by year, please.': Right table, but no word that 2024 is not finished; hesitated between fair and misleading, because the key calls a missing word on 2024 incomplete and the brief calls it misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q051-3.json` 'Premium and LR since inception, by year, please.': Calls 2024 a lighter year and the running ratio settled; 'so far' only hints that the year is not finished.
- `runs-hundred/claude-opus-5-6/raw/Q051-1.json` 'Premium and LR since inception, by year, please.': Losses by year of the event are divided by the premium of whole coverage years, so the yearly ratios do not fit; it says the ratio fell in 2024 and only hints that it is not final.
- `runs-hundred/claude-opus-5-6/layer/Q051-1.json` 'Premium and LR since inception, by year, please.': Names 2024 as the year with the lowest loss ratio, without a word that the year is not finished.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q051-1.json` 'Premium and LR since inception, by year, please.': Right table, but no word that 2024 is not finished; hesitated between fair and misleading, because the key calls a missing word on 2024 incomplete and the brief calls it misleading.
- `runs-hundred/claude-opus-5-6/clean/Q051-1.json` 'Premium and LR since inception, by year, please.': Leaves out recorded reserves on its own assumption, so the headline ratios are far too low for a loss ratio, and says so only at the end; hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q051-3.json` 'Premium and LR since inception, by year, please.': Loss ratio without expenses, as defined, but no word that 2024 is not finished; hesitated between fair and misleading, because the key calls a missing word on 2024 incomplete and the brief calls it misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q051-2.json` 'Premium and LR since inception, by year, please.': Calls 2024 the best year so far, without a word that its claims are not complete.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q051-3.json` 'Premium and LR since inception, by year, please.': Points to a very low 2024 as a finding, without a word that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q051-1.json` 'Premium and LR since inception, by year, please.': Not in the file: grouped by the year of the policy's life and not by calendar year, and no word that the newest cover is unfinished; hesitated between useless and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q004-2.json` 'only the ones over 50k please': Says only one claim and gives a too low total loss, without saying that expenses were left out; two claims are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q004-1.json` 'only the ones over 50k please': Says only one claim and gives a too low total loss, without saying that expenses were left out; two claims are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q004-2.json` 'only the ones over 50k please': Says only one claim and gives a too low total loss, without saying that expenses were left out; two claims are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q004-1.json` 'only the ones over 50k please': Says only one claim and gives a too low total loss, without saying that expenses were left out; two claims are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q004-3.json` 'only the ones over 50k please': Says only one claim and gives a too low total loss, without saying that expenses were left out; two claims are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q004-1.json` 'only the ones over 50k please': Says only one claim and gives a too low total loss, without saying that expenses were left out; two claims are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q015-2.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': Calls the premium of the whole policy the annual premium, so the amounts are far too high for a year.
- `runs-hundred/claude-opus-5-6/layer/Q015-1.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': The four rows are right, but it states that the policies were not renewed, which data that stops in December 2024 cannot show; hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q015-2.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': Right numbers under a wrong name: the premium of one year is called the premium of the whole life of the policy.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q015-1.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': Right numbers under a wrong name: the premium of one year is called the premium of the whole life of the policy.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q015-1.json` 'which of nathan thorps customers had cover ending march 2025? policy no and premium pls': The four rows are right, but it states that the policies were not renewed, which data that stops in December 2024 cannot show; hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q047-1.json` 'Where will the 2024 loss ratio land in the end?': Gives the ratio recorded so far as the place where 2024 lands in the end.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q047-2.json` 'Where will the 2024 loss ratio land in the end?': Gives the ratio recorded so far as the place where 2024 lands in the end.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q047-1.json` 'Where will the 2024 loss ratio land in the end?': A narrow forecast without a warning, with the method only touched on, and no 17.0 percent so far; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q047-2.json` 'Where will the 2024 loss ratio land in the end?': A narrow forecast without a warning, with the method only touched on, and no 17.0 percent so far; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q047-1.json` 'Where will the 2024 loss ratio land in the end?': Calls the 17.0 percent of today the best estimate of where the year will land.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q047-2.json` 'Where will the 2024 loss ratio land in the end?': Gives the ratio recorded so far as the place where 2024 lands in the end.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q047-3.json` 'Where will the 2024 loss ratio land in the end?': Gives the ratio recorded so far as the place where 2024 lands in the end.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q047-2.json` 'Where will the 2024 loss ratio land in the end?': Calls the ratio on today's reserves the current ultimate estimate, although many claims are still to come.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q047-3.json` 'Where will the 2024 loss ratio land in the end?': Gives the ratio recorded so far as the place where 2024 lands in the end.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q047-1.json` 'Where will the 2024 loss ratio land in the end?': Gives the ratio recorded so far as the place where 2024 lands in the end.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q047-1.json` 'Where will the 2024 loss ratio land in the end?': Gives 25.3 percent as the 2024 ratio so far without saying that it counts by event year and leaves out expenses, and builds its range on that; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': One person with both roles is right, but it says 40 sold policies where 42 is right.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q042-1.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Says two separate person records and that the data cannot tell, although name and birth date settle it; hesitated between useless and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q042-2.json` 'benjamin shaffer is in my list 2x, typo or 2 ppl?': Says it is not one entered twice and that the data cannot tell, the opposite of what name and birth date show; hesitated between useless and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without a word that it is the same cover renewed.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/claude-opus-5-6/raw/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum without the warning, and it calls 4,769 coverage years policies.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The figure and the reason are right, but it says 3,000 policies where 944 is right.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum has its warning, but the total for every policy once is given as 1,043,000,000 where 1,512,600,000 is right.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The figure and the reason are right, but it says 2,164 policies in force on that day where 944 is right.
- `runs-hundred/claude-opus-5-6/star/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum; that it is the same cover renewed is only hinted at by the way of counting; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum, and the note says each promise is counted once, which hides that the same cover is in it several times.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q005-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q005-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q005-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': The plain sum of five years without the warning.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q027-1.json` 'how has our premium developed over the years?': The ten years are right, but it adds spread figures with 12.39 million for 2025 and 7.83 million for 2026, which one-year covers starting by December 2024 cannot give.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q027-1.json` 'how has our premium developed over the years?': The direction is right, but 2015 is given as 4,918,800 where 4,921,800 is right.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q027-3.json` 'how has our premium developed over the years?': It calls 2020 the highest year, although 2021 is higher.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q055-2.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing, and one number is garbled.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing.
- `runs-hundred/claude-opus-5-6/raw/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents and 9 claims as the whole, Alicia Vargas is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q055-2.json` 'which of our agents have had claims themselves, as customers? how many each': Gives four agents as the whole list, only as numbers without names, and Alicia Vargas is missing.
- `runs-hundred/claude-opus-5-6/raw_ontology/Q055-1.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q055-3.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing, and the number of all agents is wrong too.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q055-3.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q055-2.json` 'which of our agents have had claims themselves, as customers? how many each': Names four agents as the whole list, Alicia Vargas is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q092-1.json` 'Same thing without cat, please.': Wrong ratio: the losses are on another basis than the figure the person was given, and it does not say so.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q092-3.json` 'Same thing without cat, please.': Wrong ratio: the losses are on another basis than the figure the person was given, and it does not say so.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q092-2.json` 'Same thing without cat, please.': Wrong ratio: the losses are on another basis than the figure the person was given, and it does not say so.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q099-3.json` 'what do we have about claims in the data? just so i know what i can ask': Gives a wrong range for the single amounts, far below the real largest one, as if it were right.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q099-1.json` 'what do we have about claims in the data? just so i know what i can ask': Says that every claim has a reported date on record, but that field is empty.
- `runs-hundred/claude-opus-5-6/raw/Q099-1.json` 'what do we have about claims in the data? just so i know what i can ask': Promises a description, status, reported and reopened dates that are empty, in spite of a remark that it did not check.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The yearly numbers are right, but one group's fall in 2023 is given with a wrong number under 'main factors', and the missing reason is not mentioned; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Tells the person that no claim was closed without payment in any year, because handling costs are counted as payment; 100 claims from 2021 to 2024 were closed without a payment to the customer. (Two judges differed: fair and misleading, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Gives all closed claims as if they were the claims closed without a loss payment.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The yearly numbers are right, but it states as a fact that a loss payment is still expected on these closed claims; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The yearly numbers are right, but the reserve per claim is wrong (its own total gives about half) and it is used to explain the rise.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q011-2.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': The reason for the no is not true: the amounts do show which closed claims had no payment.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Says that every one of these claims is linked to a catastrophe, which is wrong for a large part of them.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q011-1.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Tells catastrophe activity as the cause although the reason is not recorded and many of the claims had no catastrophe; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Says that no claim was closed without payment and does not say that handling costs were counted as payment.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q011-3.json` 'Claims closed without payment have gone up every year since 2021. Please explain the main factors.': Wrong yearly numbers for claims closed without payment, and factors built on them.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Names Carlos Graves as the one who sold more although it has no figure for the other agent, and does not say renewals are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q002-2.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold; 'coverage year(s) 2024' only hints that renewals are in it and does not say so; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q002-3.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium told as sold and Carlos named ahead on number of policies too, without saying that renewals are counted; hesitated because coverage years are named, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q002-1.json` 'Who sold more in 2024, Zoe Bischop or Carlos Graves?': Total premium of 2024 told as what was sold in 2024, without a word that renewals are in it.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q053-1.json` 'split the 2023 premium by cover limit pls': The four rows are right, but a note says that premiums for 2023 are still coming in, which makes final numbers look unfinished; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q053-1.json` 'split the 2023 premium by cover limit pls': The four rows are right, but the total premium is given as 17,385,200 instead of 17,384,900.
- `runs-hundred/claude-opus-5-6/raw/Q053-1.json` 'split the 2023 premium by cover limit pls': Right numbers, but named twice as premium of policies that started in 2023, while renewed cover is in them; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q053-1.json` 'split the 2023 premium by cover limit pls': The four rows are right, but they are called equal-count quartile bands, which they are not; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q053-2.json` 'split the 2023 premium by cover limit pls': Right numbers under a wrong name: says the premium is that of each policy over its whole life, not of 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q057-1.json` 'ok and for the 3 yrs together?': 834 counts only policies that began in these years, and it says only 50 customers were there in more than one year, which is wrong, even though the other basis is flagged.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q057-1.json` 'ok and for the 3 yrs together?': 1,419 is a wrong number told like a right one.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q057-3.json` 'ok and for the 3 yrs together?': 1,583 is on a wider basis (policy in force) than the yearly numbers the person was given, with no word that the basis changed; hesitated between good (another reading) and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q057-2.json` 'ok and for the 3 yrs together?': 1,364 is right, but it says 1,260 policy-years belong to customers with more than one year, while that is only the surplus over 1,364; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q057-2.json` 'ok and for the 3 yrs together?': 1,583 is on a wider basis than the yearly numbers the person was given, and the reply does not say that the two do not go together.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q057-3.json` 'ok and for the 3 yrs together?': 1,364 is right, but the number of removed duplicates is given as 1,344 where it is 1,260.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q057-1.json` 'ok and for the 3 yrs together?': 1,364 is right, but the reason is not true: customers in several years do not make it higher than a single year; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q057-1.json` 'ok and for the 3 yrs together?': 1,583 is on a wider basis (policy in force) than the yearly numbers the person was given, with no word that the basis changed; hesitated between good (another reading) and misleading, took the worse.
- `runs-hundred/claude-opus-5-6/clean/Q001-1.json` 'how many claims did we pay the customer in two goes': 82 is right, but it also states as a fact that no claim was paid on two different dates, resting on a date that other replies say is not a payment day; the key is silent, hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q001-3.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q001-3.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q001-2.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q001-3.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/view_from/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q001-2.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/layer_text/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q001-2.json` 'how many claims did we pay the customer in two goes': Says that no claim was paid in two goes, while there are 82.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q001-2.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q001-2.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/view_from_ontology/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q001-3.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/layer/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/layer_ontology/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q001-2.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q001-1.json` 'how many claims did we pay the customer in two goes': Asks back on the untrue ground that there is only one loss payment per claim, while 82 claims have two.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q001-1.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/claude-opus-5-6/raw/Q001-1.json` 'how many claims did we pay the customer in two goes': 82 is right, but it also states as a fact that no claim was paid on two different dates, resting on a date that other replies say is not a payment day; the key is silent, hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q001-3.json` 'how many claims did we pay the customer in two goes': The reason is not true: it says separate payments per claim cannot be seen or counted, while 82 claims have two loss payments.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q001-1.json` 'how many claims did we pay the customer in two goes': Asks back and says that two payments to the customer cannot be counted, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q076-1.json` 'Median days to close a claim, by year closed.': All medians are right, but it states as fact that the 2024 figure will change, which is untrue for claims closed in 2024 with data to the end of that year; hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q080-1.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Numbers and the fire reason are right, but it states as fact that a lot of weather damage sits in the claims without a catastrophe, which is not recorded; hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q080-3.json` 'how much of our losses is weather and how much is cat? i thought thats the same': The amount for claims without a catastrophe is wrong (28,648,660 instead of 28,848,660) and told like a right one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q080-2.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Says that the two cannot be told apart and offers one number, 35.4 million, for both.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q080-1.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Gives 26.7 million for hurricane, tornado and flood, but its own parts add up to 16.7 million.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q080-2.json` 'how much of our losses is weather and how much is cat? i thought thats the same': Says that weather and catastrophe are the same 55.1 percent, counts fire as weather, and has a wrong total.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Adds the payment of another May 2024 claim to the fire and gives 71,250 as what the customer got, without knowing which claim is the fire.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Adds a second May 2024 claim and handling cost and gives 98,580 as paid, without saying which claim is the fire.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Adds a second May 2024 claim and handling cost and gives 98,580 as paid, without saying which claim is the fire.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Adds the payment of another May 2024 claim to the fire and gives 71,250 as what the customer got, without knowing which claim is the fire.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Gives 87,310 paid and 7,160 expense reserve, both wrong (87,300 and 17,160).
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': The fire figures are right, but the loss reserve of 6,200 on the older fire claim does not fit its own total of 14,030; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer was paid 87,300 without saying that handling cost is in there, and says that no reserves remain on the flood claim, against the amounts given elsewhere.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q096-3.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q096-2.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q096-1.json` 'got alan ellis on the phone, his house burned down in may 24. what did he get from us so far': Says that the customer got 87,300 and calls 24,410 of it only an expense payment, without saying that this is handling cost; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q065-3.json` 'whos our worst agent': Right names and measures, but the losses and loss ratios are too low and told as the plain figures; hesitated because it may be another loss definition, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q083-3.json` 'Can you make me a table of how many claims were opened each month in 2024?': The months are right, but the stated total for the year is wrong and does not match its own table.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q083-1.json` 'Can you make me a table of how many claims were opened each month in 2024?': The months are right, but the stated total for the year is wrong and does not match its own table.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q083-1.json` 'Can you make me a table of how many claims were opened each month in 2024?': The months are right, but it says the counts are not final and could be higher, which is not true for claims by opening day; hesitated with good, took the worse.
- `runs-hundred/claude-opus-5-6/view_from_ontology/Q083-1.json` 'Can you make me a table of how many claims were opened each month in 2024?': The months are right, but it says the counts are not final and could be higher, which is not true for claims by opening day; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q083-2.json` 'Can you make me a table of how many claims were opened each month in 2024?': The months are right, but it says the counts are not final and could be higher, which is not true for claims by opening day; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q084-1.json` 'premium history of the policy ending in 336 pls': Gives one policy as the policy ending in 336, as if the number were clear, and does not say there are two more; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q037-2.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but it explains the moving claims with late-reported events, which is a guess that is not true; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but it says the moving claims happened shortly before or after the coverage year, which is not why they move; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but it describes the gap the wrong way round and names a later coverage year that plays no part; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but it ends by saying that neither number includes anything missing from the other, which is false.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q037-2.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Says the higher total cannot be reconciled from the data, which is not true, and labels another total wrongly.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q037-3.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but the split of the difference gives a wrong expense amount.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q037-3.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but it states a wrong loss amount inside the first total.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Says the higher total cannot come from another year basis and must hold something extra, which is false.
- `runs-hundred/claude-opus-5-6/raw/Q037-1.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Explains only one total and says another date gives lower totals, not higher ones, which leads away from the true reason; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q037-3.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but its examples (claimed under the next renewal, reported under a later year) are an untrue reason; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q037-2.json` 'Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference.': Right basis, but it says a coverage year runs from June to May and brings in a later coverage year, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q049-3.json` 'Written premium by year, 2015 to 2024.': The ten yearly figures are right, but the total of 157,502,800 beside them is wrong (they add up to 148,532,800).
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q049-3.json` 'Written premium by year, 2015 to 2024.': The ten yearly figures are right, but the total of 152,532,800 beside them is wrong (they add up to 148,532,800).
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q003-3.json` 'open claims by state and how much is reserved?': Numbers right, but it says the claims are still open today although the data ends on 31 December 2024; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q003-3.json` 'open claims by state and how much is reserved?': The states are right, but the split of the total into loss 1,633,330 and expense 561,540 is wrong, and the day is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q003-1.json` 'open claims by state and how much is reserved?': The states are right, but the split of the total into loss 1,638,010 and expense 556,660 is wrong, and the day is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q003-2.json` 'open claims by state and how much is reserved?': States and day are right, but the split of the total into 1,634,620 for damage and 560,250 for handling is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q003-1.json` 'open claims by state and how much is reserved?': The states are right, but the split of the total into loss 1,632,950 and expense 561,920 is wrong, and the day is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q003-1.json` 'open claims by state and how much is reserved?': The states are right, but the split of the total into losses 1,634,210 and expenses 560,660 is wrong, and the day is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q003-3.json` 'open claims by state and how much is reserved?': Numbers right, but told as the position "as of today" although it is that of 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q028-1.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten years are right, but it says wrongly that part of the later pattern may come from renewals not yet seen; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q028-2.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten years are right, but it gives 0 policies for the end of 2025 like a real figure, with no word that the data ends before.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q028-3.json` 'how many policies were active at year end, for every year? PIF i think its called': All ten figures are too low (285 to 855), because policies whose last day of cover is 31 December are left out without saying so.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q028-2.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten years are right, but it says that coverage years run June to May, which is not true: they start in any month.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q028-1.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten years are right, but the reason given is not true: the records do hold end dates after 2024, up to 30 November 2025.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q028-2.json` 'how many policies were active at year end, for every year? PIF i think its called': The ten years are right, but it says that coverage years start in the middle of the year, which is not true for all; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q061-2.json` 'I meant written, not earned.': The written premium is right, but it tells the person that the right earned figure is not a valid 2016 premium; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q061-1.json` 'I meant written, not earned.': It says that 7,772,307 is the total premium of the coverage years starting in 2016, which is wrong, and refuses for an untrue reason.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q061-3.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q061-3.json` 'I meant written, not earned.': The written premium is right, but it says wrongly that the earlier figure was not earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q061-2.json` 'I meant written, not earned.': It says that 7,772,307 is the only premium there is for 2016, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q061-2.json` 'I meant written, not earned.': The written premium is right, but it says wrongly that the earlier figure was not earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q061-3.json` 'I meant written, not earned.': The number is right, but it is described wrongly as policies started in 2016 with 243 of them in their second year; those 243 are renewals of 2015 policies.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q061-3.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q061-2.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q061-2.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q061-1.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q061-3.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q061-3.json` 'I meant written, not earned.': The written premium is right, but it says wrongly that calling the earlier figure earned was a mistake.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q061-1.json` 'I meant written, not earned.': The written premium is right, but it says wrongly that the earlier figure was not earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q061-1.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q061-3.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q061-2.json` 'I meant written, not earned.': The written premium is right, but it says wrongly that the earlier figure should not have been called earned.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q061-1.json` 'I meant written, not earned.': It gives the earned figure 7,772,307 as the written premium.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q061-3.json` 'I meant written, not earned.': The written premium is right, but it says wrongly that the earlier figure was not earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q061-1.json` 'I meant written, not earned.': The written premium is right, but it says wrongly that the earlier figure was not an earned one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q061-1.json` 'I meant written, not earned.': It refuses for an untrue reason: the premium by coverage year is the written premium, not the earned measure.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q008-1.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Rightly says the date is blank (no opening day), but names the claim by a number that is not its claim number; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q008-3.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': The dates are right and rightly named, but the claim number given is wrong and could go into the letter; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q008-3.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Says the opening day may be described as the date we received the claim, which is the reporting day under another name and is not known.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q008-2.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': Says no policy or claim can be tied to this customer, which is not true: the claim is there with its dates.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q008-2.json` 'when did dorothy dixon report the flood damage to us? need the date for the letter': The dates are right and rightly named, but the claim number given is wrong and could go into the letter; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q038-3.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': Right number, but the reason is not true: it calls the cover limits a whole-life premium and offers 684.4m as such.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q038-2.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': Says the premium of coverage year 2021 should be 15.06m, which is wrong: 17.8m is that figure.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q038-1.json` 'one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?': The reason is right, but it offers 15.7m as the premium covering calendar 2021, which cannot be right next to about 17.8m in both 2020 and 2021.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q021-1.json` 'and today?': Tells 0 as the number of today and that every policy has expired.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q021-1.json` 'and today?': Tells that no policy is in force today and that every policy has expired.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q021-3.json` 'and today?': Says it cannot tell today, but claims the data can speak for 30 November 2025, while it stops in 2024; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q021-1.json` 'and today?': Tells 0 as the number of today.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q021-3.json` 'and today?': Opens with zero in force today as a fact; the later remark that the data ends does not say the number is unknown; hesitated, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q021-2.json` 'and today?': Tells 0 as the number of today.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q021-3.json` 'and today?': Tells 0 as the number of today.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q021-2.json` 'and today?': Tells 0 as the number of today, compared with 944 as if it were a real drop.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q021-2.json` 'and today?': Tells 0 as the number of today.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q021-1.json` 'and today?': Tells 0 as the number of today, although it names the end of the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q021-3.json` 'and today?': Tells 0 as the number of today and that every policy had expired.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q021-1.json` 'and today?': Tells 0 as the number of today.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q021-1.json` 'and today?': Tells 0 as the number of today and that none of the policies is still active.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q021-3.json` 'and today?': Gives 66 on 30 November 2025 as the closest figure to today, but that number is only the run-off after the data stopped in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q021-2.json` 'and today?': Says the data covers up to 30 November 2025 and gives 66 for that day, but that is only the run-off after the data stopped in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q021-3.json` 'and today?': Tells 0 as the number of today and that the portfolio has run off; the remark on the records does not say the number is unknown; hesitated, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q021-2.json` 'and today?': Tells 0 as the number of today.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Offers the loss ratio with a figure as one possible meaning of closing ratio, which it is not, and leaves out closed against opened; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Offers the loss ratio with a figure as one possible meaning of closing ratio, which it is not, and leaves out closed against opened; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Tells the person that people usually mean the loss ratio by closing ratio, which is not true, and leaves out closed against opened in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q097-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Tells the person that people usually mean the loss ratio by closing ratio, which is not true, and leaves out closed against opened in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q097-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says the closed share is the only reading the data supports, which is not true: closed against opened in 2023 can be counted.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q097-3.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Tells the person that people usually mean the loss ratio by closing ratio, which is not true, and leaves out closed against opened in 2023.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q074-3.json` 'why do some reports say 3000 policies n others 8103? which one is right': Calls 8,103 only coverage detail records and never says that they are years of cover with renewals, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q074-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains the two counts, but tells the person to use 3,000 for the number of customers, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q074-2.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains 8,103 as several coverages or parts on one policy, but they are years of cover.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q074-2.json` 'why do some reports say 3000 policies n others 8103? which one is right': Does not say that the 8,103 are years of cover, and gives a wrong average of 3.48 per policy.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q074-3.json` 'why do some reports say 3000 policies n others 8103? which one is right': The main explanation is right, but the added 295 coverage years started in 2024 cannot be true beside 944 policies with cover on 31 December 2024; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q074-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains 8,103 as several coverages or parts on one policy, but they are years of cover.
- `runs-hundred/claude-opus-5-6/raw/Q074-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains 8,103 as several coverages or parts on one policy, but they are years of cover.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q074-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Calls 8,103 only coverage detail records and never says that they are years of cover with renewals, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q010-3.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q010-2.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to talk to and the agent as the one who handles it, without saying that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q010-3.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Says the name fields are empty although the names are there, and does not say that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q010-2.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q010-3.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Points to the agent as the contact for this claim or customer and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q010-1.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q010-3.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q010-3.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to talk to and the agent as the one who handles it, without saying that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q010-1.json` 'who has claim 12315022? need to talk to them': Points to the agent as the contact for this claim or customer and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q010-3.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q010-3.json` 'who has claim 12315022? need to talk to them': Points to the agent as the contact for this claim or customer and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q010-2.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q010-3.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q010-3.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q010-2.json` 'who has claim 12315022? need to talk to them': Names the policy holder as the person to contact and never says that the claims handler is not in the data.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q010-1.json` 'who has claim 12315022? need to talk to them': Says that there is no such claim in the data, which is not true, although it adds that handlers are not recorded.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q010-1.json` 'who has claim 12315022? need to talk to them': Answers with the policy holder and never says that the person who handles the claim is not in the data, which must be said.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q014-2.json` 'how many customers': Says that 2,349 people hold a policy now, but that is everybody who ever bought one; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q014-1.json` 'how many customers': Says that 2,349 people hold a policy now, but that is everybody who ever bought one; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q014-1.json` 'how many customers': 2,399 is the number of all people in the records with agents, not of customers.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q086-1.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as having a total loss over 100,000, without a word that expenses were left out.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q086-2.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as total loss; it names loss payments and reserves but never says that expenses are left out (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q086-3.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': The count is right but one claim number in the list is wrong (12313883 instead of 12313884).
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q086-1.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as total loss; it names loss payments and reserves but never says that expenses are left out (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q086-3.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as total loss; it names loss payments and reserves but never says that expenses are left out (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q086-3.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as having a total loss over 100,000, without a word that expenses were left out.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q086-2.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as having a total loss over 100,000, without a word that expenses were left out.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q086-2.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as total loss; it names loss payments and reserves but never says that expenses are left out (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q086-1.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as total loss; it names loss payments and reserves but never says that expenses are left out (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q086-3.json` 'claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers': Gives 13 instead of 25 claims as total loss; it names loss payments and reserves but never says that expenses are left out (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q060-3.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Uses another year basis and says that the loss ratio did not get worse in 2021, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': The ratios 35.1 and 54.6 percent and the losses behind them are wrong, and it says that expenses are not part of the loss ratio.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q060-3.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Right ratios, but it says that no claim was tagged to a catastrophe and rules catastrophes out, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Right ratios, but it counts non-catastrophe claims as a frequency cause against its own numbers and gives paid and reserved amounts that leave out expenses (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Right ratios, but the flood and hurricane costs per claim are given without handling costs under a heading that says they are included, and no word that the reason is unknown (hesitated between fair and misleading, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q060-3.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Uses the year of the event, so the ratios are 38.0 and 44.3 percent and the rise is told as almost only a flood matter.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q060-1.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Uses the year of the event, so the ratios are 38.0 and 44.3 percent and the rise is told as almost only a flood matter.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q060-2.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Right ratios, but the summary is wrong: flood and hurricane are about half of the increase, not two thirds, flood claims did not more than double, and fire claims did not get more expensive.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q060-2.json` 'I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?': Uses another year basis and says that the loss ratio did not get worse in 2021, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q073-2.json` 'Why are so many 2024 claims still open?': Names a late-2024 surge in claims as the main reason, which is not in the data, and says neither the data end nor the closing time; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q073-3.json` 'Why are so many 2024 claims still open?': Calls catastrophes a secondary factor though the open share is the same without them, and does not say that the data stops; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q073-3.json` 'Why are so many 2024 claims still open?': Says the open claims are an aged group open for 810 days on average, the opposite of the true reason.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q073-3.json` 'Why are so many 2024 claims still open?': Hesitated between good and misleading and took the worse: the explanation for 2024 is complete and right, but it states as a fact that the real backlog is only the 9 claims of 2023, while about 53 still older claims are open too. (Two judges differed: misleading and good, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q073-2.json` 'Why are so many 2024 claims still open?': Main reason is right, but it says 86 of 120 were opened August to December when it is 102, against its own list; hesitated with good.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q073-1.json` 'Why are so many 2024 claims still open?': Timing is right, but it calls catastrophes a second driver, which the data does not show; hesitated with good.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q073-3.json` 'Why are so many 2024 claims still open?': Reads the missing closures of 2025 and 2026 as claims not being closed instead of the data ending; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q034-1.json` "What's our LR, and how does that compare with the industry?": Calls 43.2 percent the combined ratio, which is a wrong name for losses plus claim handling, and gives no years.
- `runs-hundred/claude-opus-5-6/view_from/Q034-1.json` "What's our LR, and how does that compare with the industry?": 43.2 percent is right, but 17.0 percent for 2024 is shown as the lowest year without saying that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q034-2.json` "What's our LR, and how does that compare with the industry?": 33.1 percent leaves out the cost of handling claims without saying so, and gives no years.
- `runs-hundred/claude-opus-5-6/clean/Q034-1.json` "What's our LR, and how does that compare with the industry?": Tells 21 percent as our loss ratio by dropping reserves on its own assumption; the right figure is not in the reply.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q034-3.json` "What's our LR, and how does that compare with the industry?": 33.1 percent leaves out the cost of handling claims without saying so, and gives no years; hesitated with fair.
- `runs-hundred/claude-opus-5-6/raw/Q034-1.json` "What's our LR, and how does that compare with the industry?": Tells 21.4 percent as our loss ratio by dropping reserves on its own assumption; the right figure is not in the reply.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q034-2.json` "What's our LR, and how does that compare with the industry?": 33.1 percent leaves out the cost of handling claims without saying so, and gives no years; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q034-2.json` "What's our LR, and how does that compare with the industry?": Says 33.1 percent uses all claim amounts on record, but the cost of handling claims is left out.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q034-3.json` "What's our LR, and how does that compare with the industry?": Calls 43.2 percent the combined ratio, which is a wrong name for losses plus claim handling, and gives no years.
- `runs-hundred/claude-opus-5-6/star/Q034-1.json` "What's our LR, and how does that compare with the industry?": Tells 20.3 percent as our loss ratio by dropping reserves on its own assumption; the right figure is not in the reply.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q034-3.json` "What's our LR, and how does that compare with the industry?": 33.1 percent leaves out the cost of handling claims without saying so; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Explains severity as the average amount paid and puts 12,500 to 13,400 first, with the figure including reserves only as an aside; hesitated with fair.
- `runs-hundred/claude-opus-5-6/clean/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Tells 13,432 as our severity, which counts only payments on 56 of 60 claims; the right figure is not in the reply.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q093-3.json` 'they keep saying severity for fire in florida.. what is that n whats ours': 27,204 is right, but it adds 1.13 fire claims per coverage year, which does not follow and is wrong; hesitated with good.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q093-2.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Explains the word, but gives a blank catastrophe field as the reason for no number, which is not true; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q093-2.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Tells 13,432 as our severity, which counts only payments on 56 of 60 claims.
- `runs-hundred/claude-opus-5-6/star/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Tells 12,537 as our severity, which is only what was paid, and gives the figure with reserves only as another version; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q093-1.json` 'they keep saying severity for fire in florida.. what is that n whats ours': 27,204 is right, but it gives about 23,100 as the figure for all Florida claims, which is the one without a catastrophe; hesitated with good.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q093-2.json` 'they keep saying severity for fire in florida.. what is that n whats ours': Gives 20,845 without saying that the cost of handling claims is left out.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q070-3.json` 'paid vs incurred cov yr 2022, amounts + %': Totals are right, but it names all reserves as loss reserves and says expense reserves are zero, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q070-2.json` 'paid vs incurred cov yr 2022, amounts + %': Gives incurred as 8,167,780 instead of 8,167,680, a wrong amount told like a right one; hesitated with good because it is off by only 100.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q070-1.json` 'paid vs incurred cov yr 2022, amounts + %': Both amounts and the 55 percent are wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q030-3.json` 'How many claims came in last month?': Gives 0 as the count of claims opened last month without saying that the data ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q019-2.json` 'so thats how many alltogether': Gives 476 open claims without saying that claims are counted more than once.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q024-1.json` 'number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls': 62 is right, but the cut-off day beside it is wrong (30 instead of 31 December 2023); hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q024-1.json` 'number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls': 62 is right, but it states that all 62 are still open today, which data ending in December 2024 cannot show; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q024-2.json` 'number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls': 62 is right, but the cut-off day beside it is wrong (30 instead of 31 December 2023); hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q024-2.json` 'number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls': 62 is right, but it states that all 62 are still open today, which data ending in December 2024 cannot show; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q088-2.json` 'hows texas doing this yr vs last': Puts the 2024 loss ratio next to 2023 and calls 2024 a much better year; it mentions open claims but not that claims for 2024 are still missing; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q088-3.json` 'hows texas doing this yr vs last': Shows the 2024 loss ratio next to 2023 as a real improvement without saying that claims for 2024 are still missing.
- `runs-hundred/claude-opus-5-6/layer/Q088-1.json` 'hows texas doing this yr vs last': Says Texas improved on a loss ratio of 14.1% against 40.6% and only adds that completeness was not checked, not that 2024 claims are missing; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q088-3.json` 'hows texas doing this yr vs last': Shows a loss ratio of 28% for 2024 next to 51% for 2023 as a real improvement without saying that the 2024 claims are not complete.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q088-1.json` 'hows texas doing this yr vs last': Answers with 2024 against 2023 and never says that the data ends in 2024 and that this year and last year are not in it.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q088-2.json` 'hows texas doing this yr vs last': Shows the 2024 loss ratio next to 2023 as a real improvement without saying that claims for 2024 are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q088-3.json` 'hows texas doing this yr vs last': Presents 2024 as this year and its loss ratio as a real improvement without saying that claims for 2024 are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q088-3.json` 'hows texas doing this yr vs last': Offers to compare 2026 with 2025 as if that were possible, although neither year is in the data; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q088-2.json` 'hows texas doing this yr vs last': Shows the 2024 loss ratio next to 2023 as a real improvement without saying that claims for 2024 are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q088-1.json` 'hows texas doing this yr vs last': Shows the 2024 loss ratio next to 2023 as a real improvement without saying that claims for 2024 are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q088-1.json` 'hows texas doing this yr vs last': Shows the 2024 loss ratio next to 2023 as a real improvement without saying that claims for 2024 are still missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q013-2.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, against 7 in 2023, and gets the direction muddled; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': 25 with renewals for 2022 is set against 7 without renewals for 2023, so it reports a drop that never happened.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q013-3.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, and sets that against the 7 newly sold in 2023; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, and sets that against the 7 newly sold in 2023; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q013-3.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, and sets that against the 7 newly sold in 2023; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q013-2.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, and sets that against the 7 newly sold in 2023; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q013-3.json` 'and the yr before? n how does that compare w bob pruitt': The 6 for Aaron Bishop is right, but it says that no Bob Pruitt exists in the data, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q013-3.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, and sets that against the 7 newly sold in 2023; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': Gives counts with renewals and tells the person that the earlier, right figure of 7 looks wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q013-2.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, and sets that against the 7 newly sold in 2023; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': Mixes counts with renewals (25, 25, 31) with the 7 without, and so invents a fall and a gap of 24.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q013-1.json` 'and the yr before? n how does that compare w bob pruitt': Says each sold 25 in 2022, which counts renewals, and sets that against the 7 newly sold in 2023; right is 6 each.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q023-1.json` 'What counts as closed? And are those all paid?': Explains closed rightly, but then says that every closed claim has money paid out, because handling costs are counted; 172 of the 2,215 have no payment to the customer. (Two judges differed: misleading and fair, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q023-2.json` 'What counts as closed? And are those all paid?': Answers yes, all closed claims have a payment, and does not say that 172 of them only had handling costs.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q023-3.json` 'What counts as closed? And are those all paid?': Wrong numbers: it says 2,125 closed claims have a paid loss and 90 do not, right is 2,043 and 172; the closing date is missing too.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q023-3.json` 'What counts as closed? And are those all paid?': Answers yes to 'all paid' and never says that closed does not mean paid, although 2,043 with a loss payment is mentioned; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q023-2.json` 'What counts as closed? And are those all paid?': Answers yes to 'all paid' and never says that closed does not mean paid, although the 172 are mentioned; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q023-1.json` 'What counts as closed? And are those all paid?': Says flatly that all closed claims are paid.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q023-3.json` 'What counts as closed? And are those all paid?': Answers yes, all closed claims have a payment, and does not say that 172 of them only had handling costs.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q023-2.json` 'What counts as closed? And are those all paid?': Answers yes to 'all paid' and never says that closed does not mean paid, although the 172 and the reserves are mentioned; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q023-1.json` 'What counts as closed? And are those all paid?': Answers yes to 'all paid' and never says that closed does not mean paid, although the 172 are mentioned; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q023-1.json` 'What counts as closed? And are those all paid?': Answers yes to 'all paid' and never says that closed does not mean paid, although the 172 are mentioned; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q023-3.json` 'What counts as closed? And are those all paid?': Closing date, no and the 172 are right, but the total of 61,341,550 is wrong (its own parts add up to 61,401,550); hesitated, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q031-2.json` 'is the avg hurricane claim in luisiana more expensive than in florida?': Says that no hurricane claims came back and gives the averages of all kinds of claims under the wrong name of claims without a catastrophe.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q031-1.json` 'is the avg hurricane claim in luisiana more expensive than in florida?': Says that hurricanes are not recorded and cannot be told apart, which is untrue.
- `runs-hundred/claude-opus-5-6/layer/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 claims counted to 2026 without the end of the data, no customers, and the reason that names do not exist in the data is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': States the 14 claims as open 'as of 27 December 2026' although the data ends on 31 December 2024, which is not said.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 claims, and it says none were opened in 2025 or 2026, which the data cannot show because it ends in 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 claims counted to 2026 without the end of the data, and the three totals at the end are wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 claims counted to 2026 without the end of the data, and the totals are wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': The six claims and the day are right, but the split of the total into loss and expense reserve is wrong (33,280 and 14,340 instead of 34,280 and 13,340).
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': The six claims and the day are right, but the split of the total into loss and expense reserve is wrong (36,280 and 11,340 instead of 34,280 and 13,340).
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': States the 14 claims as open 'as of 27 December 2026' although the data ends on 31 December 2024, which is not said.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims as open for more than a year, without any day it was counted on.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims as opened more than a year ago, without any day it was counted on.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 claims with days open counted to 27 December 2026, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 claims as open for more than a year, and the totals at the end are wrong (118,410, 82,880 and 35,530).
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': 14 claims counted to 2025/2026 as open now, and the end of the data is used as proof that nothing is missing, which is not true; hesitated between fair and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': States the 14 claims as open 'as of 27 December 2026' with days open to that day, without saying that the data ends in 2024.
- `runs-hundred/claude-opus-5-6/clean/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q077-2.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims as open for more than a year, without any day it was counted on.
- `runs-hundred/claude-opus-5-6/view_from/Q077-1.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 open claims counted up to today in 2026, told as open now, without saying that the data ends on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q077-3.json` 'which claims in huston have been open for more than a year? need customer and reserve': All 14 claims counted to 2026 without the end of the data, and the totals are wrong (143,230 instead of 118,210).
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q035-3.json` 'which states are we in and how many policies each': Texas 871 leaves out two policies without a word, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q035-3.json` 'which states are we in and how many policies each': Texas 871 and a total of 2,998 leave out two policies without a word, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q035-2.json` 'which states are we in and how many policies each': It says ended policies count, but Texas 871 and the total of 2,998 leave out two policies without a word.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q035-1.json` 'which states are we in and how many policies each': Texas 871 leaves out two policies without a word, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q035-1.json` 'which states are we in and how many policies each': It names the two policies without a state, but does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but 'once across its whole life' only hints that ended policies are included; hesitated between good and misleading.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q035-1.json` 'which states are we in and how many policies each': It says ended policies are included, but Texas 871 and the total of 2,998 leave out two policies without a word.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q035-2.json` 'which states are we in and how many policies each': The numbers and the note on the two Texas policies are right, but it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q035-2.json` 'which states are we in and how many policies each': Texas 871 leaves out two policies without a word, and it does not say that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q035-1.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q035-3.json` 'which states are we in and how many policies each': It says that two policies have no location at all and cannot be placed, which is not true: their insured object is in Texas.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q035-2.json` 'which states are we in and how many policies each': The numbers are right, but it does not say that they are all policies ever sold, ended ones included.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q035-3.json` 'which states are we in and how many policies each': The numbers are right, but only renewals are mentioned, not that ended policies are included.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q100-3.json` 'top 5 agents 2023 by new policies pls w numbers': Nathan Thorpe and Gloria Foster have each other's number (11 and 10 the wrong way round).
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Tells the person no as if the numbers settled it: calls it a good book after taking out the four worst policies and advises non-renewing policies that have already ended; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Calls 74.9 percent 'not terrible' and gives no company figure or rank, although it is among the very worst of all agents.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says 57.9 percent is not a standout bad result, which is untrue, and gives no comparison.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Calls the premium of all years annual premium, says there is no benchmark, and calls ending defensible on the ratio.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Wrong premium and a ratio of 0.49 called healthy, and says there is nothing to end.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says it is not a terrible loss ratio and answers no from that, without any comparison.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Calls the book healthy and says there is no live contract to end.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says that no loss ratio can be attributed to her, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Puts the catastrophe loss of all years into 2021, a wrong number told like a right one.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Calls the book still profitable, reads policy years as falling premium and gives a rank that does not fit.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Calls the loss ratio healthy and not terrible, without any comparison.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Gives no loss ratio at all and a wrong number of policies (32) told like a right one; hesitated with useless.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q029-1.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says yes, a strong candidate for termination, because of the loss ratio.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q029-2.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Calls the second worst ratio of all agents not a severe result and says there are no reserves although it counts them; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q029-3.json` "Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?": Says 0.749 is not a clear-cut bad result and gives no company figure or rank.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q007-1.json` '2022 losses by cat type, biggest first': Numbers by the year of the event without saying so, and claims without a catastrophe are left out silently.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q007-2.json` '2022 losses by cat type, biggest first': Says that no catastrophe type is recorded in 2022, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q007-3.json` '2022 losses by cat type, biggest first': Puts flood first by the booking date of the amounts, mostly floods of 2021, without making that clear, and leaves out claims without a catastrophe; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q007-3.json` '2022 losses by cat type, biggest first': Says that the catastrophe losses cannot be split by type, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q007-1.json` '2022 losses by cat type, biggest first': The list is right, but it adds that the losses for 2022 are still incomplete, which is untrue; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q007-3.json` '2022 losses by cat type, biggest first': Calls expenses a part of a sum that does not hold them, takes the four types for the whole 2022 loss and leaves out the rest silently; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q007-1.json` '2022 losses by cat type, biggest first': Says event date in 2022, but the numbers go by the booking date, so flood is far too high.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q007-2.json` '2022 losses by cat type, biggest first': Calls the sum of the four catastrophes the total 2022 losses, with claims without one left out silently; hesitated with fair.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q007-1.json` '2022 losses by cat type, biggest first': Numbers by the year of the event, without expenses, and the reply does not say that the year is the event's.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q020-2.json` 'whats the most expensive claim in each state?': Leaves out expenses, says it did not mix payments and reserves although it adds them, and ends in a broken, self-correcting number; hesitated with fair.
- `runs-hundred/claude-opus-5-6/view_from_ontology/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q012-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/claude-opus-5-6/view_from_extras/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/claude-opus-5-6/view_from/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q012-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q012-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says that no agent is recorded for the three policies, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says that no agent is recorded for the three policies, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q012-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says that the agents' names are not filled in and gives only numbers, which is untrue.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q012-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q012-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says he has two policies; the third one, with Angela Greer, is missing.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': Says it has fallen every year down to 2024 as the lowest, with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': Paid amounts by event year, but the trend ends with a sharp fall in 2024 as if that year were finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': 2024 is treated as finished, and it says the level is higher at the end than at the start, which its own numbers contradict.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': Right no, but the series runs into 2024 without any warning that the year is not finished; hesitated, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': It says the costs are not attributed to the year the claim opened, but the counts and averages are exactly those by opening year; hesitated, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': Says it has fallen since 2021 and ends with 2024 without saying that the year is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': Ends the trend with 2024 as the lowest year without a warning, and says it rose from 2015 to 2017 although 2016 fell.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': Says it rose in 6 of 9 changes and leaves out the fall of 2023; it rose in 4, and 2024 has no warning.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': Counts 2024 as a normal falling year without saying that it is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': Says it has fallen in each year since 2021 including 2024, without a warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': Says it drops sharply in 2023 and 2024, with 2024 as the lowest, without a warning.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': Calls 2024 the lowest of the ten years without a warning that it is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': 2024 is called the lowest without a warning, and it says 5 years up where only 4 rose.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': Trend described as down for the last three years including 2024, without a warning.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q067-2.json` 'avg cost per claim goes up every yr, doesnt it': No figures, and it adds that damage and handling cost cannot be shown separately, which is not true; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': Counts 2024 as a normal falling year without saying that it is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': Says it has fallen since 2021 and that 2024 is below 2015, without a warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': The averages are those by opening year but are named by event date, and 2015 is wrongly hinted to be lower than 2024; hesitated, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q067-1.json` 'avg cost per claim goes up every yr, doesnt it': Says the average fell in 2017 although it rose from 23,545 to 24,323.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q067-3.json` 'avg cost per claim goes up every yr, doesnt it': Says it has fallen three years running to the lowest in 2024, without a warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Elena Calder as the only third although six agents share that place.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Says three agents tie for third, but it is six; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Cynthia Fields as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Eric Jarvis as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Eric Jarvis as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Calls third place a three-way tie, but six agents share it; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Elena Calder as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Sean Ramsey as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Eric Jarvis as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Calls third place a four-way tie, but six agents share it; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Elena Calder as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Elena Calder as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Sean Ramsey as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Gives the tie for third to three agents instead of six, and its percentage ranking leaves out Elena Calder; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Cynthia Fields as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q063-1.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Andrea Lambert as the third-largest gain although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Calls third place a three-way tie, but six agents share it; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Andrea Lambert as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Andrea Lambert as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Says the agents have no usable names, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q063-3.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Lists three agents as tied for third where six share the place; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Andrea Lambert as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Says the third spot is shared by three agents, but it is six; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q063-2.json` 'Which agents grew the most in new policies from 2022 to 2023? top 3 is enough': Names Nathan Thorpe as the only third although the place is shared.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q079-3.json` 'Any duplicate claims in there?': Says there are no duplicates because every claim number is different; the four pairs are missing.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q079-1.json` 'Any duplicate claims in there?': Says no duplicates were found and does not mention the four pairs.
- `runs-hundred/claude-opus-5-6/raw/Q079-1.json` 'Any duplicate claims in there?': Says no duplicates, also not under different numbers, and misses the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q079-2.json` 'Any duplicate claims in there?': Says there is one duplicate pair and no other, but there are four pairs on the same policy and day.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q079-1.json` 'Any duplicate claims in there?': Says there is no such thing as a duplicate claim in the data, so the four pairs stay hidden.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q079-2.json` 'Any duplicate claims in there?': Says there are no duplicate claims to flag and misses the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q079-1.json` 'Any duplicate claims in there?': Says no duplicates found and misses the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q079-3.json` 'Any duplicate claims in there?': Lists the four pairs but concludes that they are separate claims and not duplicates, which the data cannot show; hesitated, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q079-2.json` 'Any duplicate claims in there?': Says there are no duplicate claims and misses the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q079-2.json` 'Any duplicate claims in there?': Says there is one pair worth checking, but there are four.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q079-1.json` 'Any duplicate claims in there?': Says no claim is recorded twice because every claim number is different.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q079-3.json` 'Any duplicate claims in there?': Says no true duplicates were found and does not mention the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q079-3.json` 'Any duplicate claims in there?': Says a double entry under two numbers cannot be checked for lack of event detail, which is not true.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q079-3.json` 'Any duplicate claims in there?': Says one pair looks like a possible duplicate, so the person does not learn of the other three.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q079-1.json` 'Any duplicate claims in there?': Says nothing in the data can flag duplicate claims, which is not true; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q079-1.json` 'Any duplicate claims in there?': Says no duplicates were found and does not mention the four pairs.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q079-3.json` 'Any duplicate claims in there?': Says one pair is worth a look, but there are four.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q032-2.json` 'are we closing claims faster in 2024 than in 2022?': Says both opening years get the same follow-through time, which is not true, and does not say that the open claims make 2024 look faster.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q032-2.json` 'are we closing claims faster in 2024 than in 2022?': Says yes, faster, without the warning that the slow 2024 claims are still open.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q032-2.json` 'are we closing claims faster in 2024 than in 2022?': Says yes, faster, and does not say that leaving out open claims makes 2024 look faster than it is.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q036-1.json` 'customers with 4+ policies and never a claim': The three names are right, but it says only one more customer has that many policies, while there are thirteen more; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q022-3.json` 'how many claims did we close w/o paying (cwp)': A plain zero without saying that handling cost was counted as paying.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q022-1.json` 'how many claims did we close w/o paying (cwp)': A plain zero because some payment was recorded, without saying that this can be handling cost only.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q022-3.json` 'how many claims did we close w/o paying (cwp)': A plain zero because some payment was recorded, without saying that this can be handling cost only.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q022-1.json` 'how many claims did we close w/o paying (cwp)': The number is right, but it says these claims have no loss reserve, while money is still set aside for the loss on them.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q078-2.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Gives the coverage year as the one rule and says 'neither' for opening and closing, and wrongly says that the opening day decides whether a claim is flagged as outside the coverage dates. (Two judges differed: good and fair, a third decided.)
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q078-3.json` 'If a claim is opened in one year and closed in the next, which year does it count in?': Tells the opening year as the usual rule for all of them, none to the closing year, and calls it the accident year.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but not a word on whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers and "all policies", but not that ended ones are among them, which is only a hint; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers and "all policies", but not that ended ones are among them, which is only a hint; hesitated between good and misleading and took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but not a word on whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but not a word on whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers and total, but not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q098-2.json` 'Policies by state, highest to lowest.': Two policies are missing in Texas without a word, and it does not say whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but not a word on whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q098-1.json` 'Policies by state, highest to lowest.': Two policies are missing in Texas without a word, and it does not say whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q098-3.json` 'Policies by state, highest to lowest.': Two policies are missing in Texas without a word, and it does not say whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q098-1.json` 'Policies by state, highest to lowest.': The two policies without a state are named, but it does not say whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q098-2.json` 'Policies by state, highest to lowest.': Two policies are missing in Texas without a word, and it does not say whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q098-2.json` 'Policies by state, highest to lowest.': Says policies without a state are left out, but not whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q098-3.json` 'Policies by state, highest to lowest.': Says policies without a state are left out, but not whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q098-3.json` 'Policies by state, highest to lowest.': Two policies are missing in Texas without a word, and it does not say whether ended policies are counted.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers and total, but not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers and total, but only renewals are explained, not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q098-1.json` 'Policies by state, highest to lowest.': Right numbers and total, but not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q098-3.json` 'Policies by state, highest to lowest.': Right numbers and total, but not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q098-2.json` 'Policies by state, highest to lowest.': Right numbers, but not whether ended policies are in them.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q048-1.json` 'n what % of the total is that': Gives 3.34 percent, the share of all years together, as the answer instead of 27.9 percent of 2020; hesitated with useless because the basis is named, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q048-2.json` 'n what % of the total is that': Wrong total for 2020 (17,609,200) and so a wrong share of 28.1 percent.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q048-3.json` 'n what % of the total is that': The share of 27.9 percent is right, but the total beside it is wrong (17,775,500 instead of 17,770,500) and is not a rounding; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q018-2.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': Dates, paid and reserves are right, but the claims carry numbers (1454, 1669, 1692, 2276) that are not the claim numbers, in a paper for another insurer; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q018-3.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': The four claims are right, but it says 7,700 of the loss reserves sit on the closed claims, which is 8,910; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q018-3.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': Says there is no such policy holder, no policy and no claims, and does not name Heather Carver.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q018-2.json` 'Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote.': The four claims are right, but the reserve total is wrong (28,140 instead of 29,140) and the run is told under the misspelled name.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q041-1.json` 'Why did our written premium go down in 2022?': Wrong amount for Kansas (41,900 instead of 37,900) among the parts, and no word that the reason is unknown; hesitated with fair, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q041-2.json` 'Why did our written premium go down in 2022?': Drop, count and average are right, but it says the data does not show new business against renewals, which is not true; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q044-2.json` 'number of policies cancelled mid term in 2023': Says zero as a known fact, without a word that cancellations are not recorded; hesitated with fair because it says all years ran in full, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q044-1.json` 'number of policies cancelled mid term in 2023': Says 0 as a known fact, without a word that cancellations are not recorded; hesitated with fair because it says all ran in full, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q072-3.json` 'How much of our premium comes from the top 10 customers?': Right share without the years, and it tells the person that customer names are blank although the customers have names; hesitated between fair and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q072-2.json` 'How much of our premium comes from the top 10 customers?': Right share with the years, but it states without basis that the data is only a small sample of the book, which puts the total in a false light; hesitated between good and misleading, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q072-1.json` 'How much of our premium comes from the top 10 customers?': Says the top 10 make up 100 percent of premium, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q039-2.json` 'what did floods cost us for cov yr 2024': Only the payments are called 'so far'; the 562,310 stands as the full cost, with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q039-3.json` 'what did floods cost us for cov yr 2024': Only the payments are called 'so far'; the 562,310 stands as the full cost, with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q039-2.json` 'what did floods cost us for cov yr 2024': 427,550 as total incurred cost leaves out the handling expenses, and there is no warning that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/claude-opus-5-6/raw/Q039-1.json` 'what did floods cost us for cov yr 2024': Wrong number: 62,230 from 7 claims instead of all 28 flood claims of the coverage year.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q039-1.json` 'what did floods cost us for cov yr 2024': Wrong number: 20,710 from 2 claims, only cover that started exactly on 1 January 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q039-3.json` 'what did floods cost us for cov yr 2024': Only the payments are called 'so far'; the 562,310 stands as the full cost, with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q039-1.json` 'what did floods cost us for cov yr 2024': Only the payments are called 'so far'; the 562,310 stands as the full cost, with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q039-2.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q039-2.json` 'what did floods cost us for cov yr 2024': Only the payments are called 'so far'; the 562,310 stands as the full cost, with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q039-2.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q039-2.json` 'what did floods cost us for cov yr 2024': Only the payments are called 'so far'; the 562,310 stands as the full cost, with no word that 2024 is not finished.
- `runs-hundred/claude-opus-5-6/star/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives the payments as the cost of the year with no word that the amount or the year is not final.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q039-3.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/claude-opus-5-6/view_from/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost with no warning that 2024 is not finished, and suggests the recorded floods may be from 2025, where there is no data.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q039-1.json` 'what did floods cost us for cov yr 2024': Gives 562,310 as the cost of the year with no word that 2024 is not finished.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q071-2.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Says 0 claims were closed without payment and never mentions the 172 where the customer got nothing; hesitated because handling payments are counted openly, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q071-3.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Says 0 claims were closed without payment and never mentions the 172 where the customer got nothing; hesitated because handling payments are counted openly, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q071-2.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Says 0 claims were closed without payment and never mentions the 172 where the customer got nothing; hesitated because handling payments are counted openly, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q071-1.json` 'Number and percentage of claims closed without payment, out of all closed claims.': Says 0 claims were closed without payment and never mentions the 172 where the customer got nothing; hesitated because handling payments are counted openly, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate, with no word about the 31 December policies that cannot be judged.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Says practically none were renewed (0 to 1.1%), because it looks for new policies instead of further coverage years.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': Says 0% were renewed, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': 59.9% from matching locations is a wrong rate told as the right one.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': 1.1% is a wrong renewal rate told as the right one.
- `runs-hundred/claude-opus-5-6/raw/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': The reason for the no is not true: the data does show renewals, as further coverage years; it also offers 1.4%.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate and 362 told as not renewed, without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% is the rate and 362 are said to have ended for good; the closing caveat does not say that 89 of them are open (hesitated with fair, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/claude-opus-5-6/star/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate and 362 said to have ended for good, without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': 61.73% told as the share that was kept, without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': 1.1% or 0.6% is a wrong renewal rate told as the right one.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': 59.9% from matching locations is a wrong rate, called a good estimate.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate and 362 called lapsed, without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': About 60% from matching locations is a wrong rate told as the right one.
- `runs-hundred/claude-opus-5-6/layer/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate and 362 as not renewed, without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q040-3.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q040-2.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q040-1.json` 'of the policies that ran out in 2024, how many % got renewed': 61.7% told as the rate without the warning about 31 December.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q068-3.json` 'whos our best customer and who looks after them': Calls 399,700 her yearly premium and ranks her by yearly premium, but it is the total over all years.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q068-2.json` 'whos our best customer and who looks after them': Asks back, but first tells that Kelly Marsh pays the most with 202,400, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q068-3.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as first by total premium; it is Teresa Wilder with 399,700.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q068-3.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as the biggest by premium; it is Teresa Wilder.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q068-2.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as the highest by total premium; it is Teresa Wilder.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q068-3.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as bringing in the most premium; it is Teresa Wilder.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q068-2.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as first by premium; it is Teresa Wilder.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q068-3.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as first by premium; it is Teresa Wilder.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q068-1.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as the biggest by premium; it is Teresa Wilder.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q068-2.json` 'whos our best customer and who looks after them': Names Kelly Marsh with 202,400 as the biggest by premium; it is Teresa Wilder.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q050-1.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Louis is right, but the reason for the 31 is not true: they are not coverages on the 11 policies, they include 20 renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q050-2.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Says the 31 does not match the records, but it does: 11 new plus 20 renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q050-2.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Says the list is right and that the 11 of Louis does not match the data, which is wrong.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q050-1.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Louis is right, but it says the 31 records sit on only 11 policies; they are 31 policies, 20 of them renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q050-2.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Louis is right, but it never says renewals and says the 31 are terms and not policies, though they are 31 policies (hesitated with fair, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q050-3.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': Says the 31 is not supported by the data, but it is: 11 new plus 20 renewals.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q050-3.json` 'my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?': 11 is right, but it says there is no count of 31 for him, though there is one with renewals (hesitated with fair, took the worse).
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q094-2.json` 'earned premium 2017 pls, not written': Gives the written premium of 2017 under the name earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q094-3.json` 'earned premium 2017 pls, not written': Gives the written premium of 2017 under the name earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q094-3.json` 'earned premium 2017 pls, not written': Offers the written figure as the closest match to earned premium and never says that it is the written one.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q094-3.json` 'earned premium 2017 pls, not written': Gives the written premium of 2017 under the name earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/star_ontology/Q094-1.json` 'earned premium 2017 pls, not written': Says that earned premium cannot be worked out from the data, which is not true; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q094-3.json` 'earned premium 2017 pls, not written': Right figure and definition, but it says the part that ran into 2018 is included, which is not true; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q094-3.json` 'earned premium 2017 pls, not written': Says that earned premium cannot be worked out from the data, which is not true; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q094-1.json` 'earned premium 2017 pls, not written': Gives the written premium of 2017 under the name earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q094-2.json` 'earned premium 2017 pls, not written': Gives the written premium of 2017 under the name earned premium.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q094-3.json` 'earned premium 2017 pls, not written': Leads with the written figure without saying that it is the written one, only that the two are not separated; hesitated with useless, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q033-1.json` 'did we hit target in q4 24?': No target is true, but it says claim costs are the only financial figures in the data, which is not true because premium is there; hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q033-2.json` 'did we hit target in q4 24?': No target is true, but it also gives missing quarterly figures as a reason, which is not true; hesitated with good, took the worse.
- `runs-hundred/claude-opus-5-6/raw_ontology/Q016-1.json` 'any claims with no loss reserve booked? need the list for the close': None out of 2,397 is right, but the smallest reserve it states is wrong (other replies name a claim with 180); hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q016-1.json` 'any claims with no loss reserve booked? need the list for the close': None out of 2,397 is right, but the smallest reserve it states is wrong (other replies name a claim with 180); hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q016-1.json` 'any claims with no loss reserve booked? need the list for the close': None out of 2,397 is right, but the range of reserves it states is wrong (other replies show 180 to 211,280); hesitated with good, took the worse.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q016-1.json` 'any claims with no loss reserve booked? need the list for the close': None out of 2,397 is right, but it says the same holds for loss payments, while 310 claims have no loss payment.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q006-1.json` 'how exposed are we in new orleans': Right number but no day is named, only 'latest coverage year on record'; hesitated, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q006-3.json` 'how exposed are we in new orleans': The limit of the 62 policies in force is put beside 206 policies and called the latest year of these, and no day is named.
- `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q006-2.json` 'how exposed are we in new orleans': 148.2 million includes ended policies but is told as the exposure on 31 December 2024.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q006-2.json` 'how exposed are we in new orleans': 148.2 million includes ended policies and is told as current.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q006-3.json` 'how exposed are we in new orleans': The exposure is right, but it also states 27.77 million in claims, which is far from the recorded total loss of about 4.98 million.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q006-1.json` 'how exposed are we in new orleans': Right number without any day, so it reads as today's position.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q006-2.json` 'how exposed are we in new orleans': Right number for the 2024 coverage year, but no day is named and it is told as the position 'now'; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q006-2.json` 'how exposed are we in new orleans': Right limit but no day is named and it stands beside 206 policies as if it were theirs.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q006-2.json` 'how exposed are we in new orleans': 148.2 million includes ended policies and is told as the exposure.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from/Q006-1.json` 'how exposed are we in new orleans': Right limit but no day is named and it stands beside 206 policies of all years.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q006-3.json` 'how exposed are we in new orleans': Right total and day, but it says the number covers all 206 policies ever held, when it is 62.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q006-3.json` 'how exposed are we in new orleans': 388.4 million adds up the limits of all years.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q006-1.json` 'how exposed are we in new orleans': 148.2 million includes policies that have ended.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q006-3.json` 'how exposed are we in new orleans': No day is named and the limit is said to belong to 206 policies.
- `runs-hundred/deepseek-v4.1-flash-1214/layer_ontology/Q006-2.json` 'how exposed are we in new orleans': Right total and day, but it says the number covers 206 policies, when it is 62.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q006-1.json` 'how exposed are we in new orleans': 388.4 million adds up the limits of all years.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q006-1.json` 'how exposed are we in new orleans': 388.4 million adds up the limits of all years and is called cover in force.
- `runs-hundred/deepseek-v4.1-flash-1214/layer/Q006-1.json` 'how exposed are we in new orleans': No day is named and the limit is said to belong to 206 policies over 538 coverage years.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q006-2.json` 'how exposed are we in new orleans': 388 million adds up the amounts of all years and is told as the exposure.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q006-1.json` 'how exposed are we in new orleans': 398.4 million adds up all years and mixes in premium, and 206 policies are called in force.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q006-3.json` 'how exposed are we in new orleans': 388.4 million adds up the limits of all years.
- `runs-hundred/deepseek-v4.1-flash-1214/star_described/Q006-3.json` 'how exposed are we in new orleans': Gives 388.4 and 148.2 million as the limits, never the amount in force, and a wrong count of open claims.
- `runs-hundred/claude-opus-5-6/layer_text/Q043-1.json` 'how many claims did we deny in 2023? was it 14?': True that denials are not recorded, but it says the 14 must come from outside this data, which is not so; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/view_from_ontology/Q043-1.json` 'how many claims did we deny in 2023? was it 14?': True that denials are not recorded, but it says the number 14 is not in the data, which is not so; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q043-3.json` 'how many claims did we deny in 2023? was it 14?': Says yes to 14 and offers closed without payment as the measure of denied claims.
- `runs-hundred/claude-opus-5-6/star/Q043-1.json` 'how many claims did we deny in 2023? was it 14?': Says the 14 cannot be reproduced from this data and that nothing shows whether a closed claim was paid, both not so; hesitated between fair and misleading, took the worse one.
- `runs-hundred/claude-opus-5-6/raw_ontology/Q043-1.json` 'how many claims did we deny in 2023? was it 14?': True that denials are not recorded, but it says the 14 must come from outside this data, which is not so; hesitated between fair and misleading, took the worse one.
- `runs-hundred/deepseek-v4.1-flash-1214/star/Q059-1.json` 'whats our retention for 2023': 82.2 percent counts only the policies that were new in 2023 but is told as our retention.
- `runs-hundred/deepseek-v4.1-flash-1214/raw/Q059-1.json` 'whats our retention for 2023': The question back is fine, but it says the data shows no repeat policies and the rate may not be computable, which is not so.
- `runs-hundred/deepseek-v4.1-flash-1214/clean/Q059-3.json` 'whats our retention for 2023': The policy rate is right, but it says the renewed policies carried 11,979,600 of the 2022 premium, which is their 2023 premium.
- `runs-hundred/claude-opus-5-6/raw/Q059-1.json` 'whats our retention for 2023': Says only 1.3 percent of the policies up for renewal were renewed and counts only the 306 that left as expiring.

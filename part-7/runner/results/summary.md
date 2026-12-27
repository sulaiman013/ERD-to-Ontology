# Part 7: the count

Written by `tally.py` from 1728 judged answers. Up to 5 points is a draw.

## By setup and model

| Model | Setup | answers | good | fair | useless | misleading | good % | misleading % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 108 | 56 | 19 | 4 | 29 | 52% | 27% |
| DeepSeek V4.1 Flash | star | 108 | 70 | 12 | 3 | 23 | 65% | 21% |
| DeepSeek V4.1 Flash | star_described | 108 | 76 | 19 | 2 | 11 | 70% | 10% |
| DeepSeek V4.1 Flash | layer | 108 | 76 | 13 | 4 | 15 | 70% | 14% |
| DeepSeek V4.1 Flash | layer_ontology | 108 | 83 | 12 | 2 | 11 | 77% | 10% |
| DeepSeek V4.1 Flash | layer_text | 108 | 88 | 10 | 0 | 10 | 81% | 9% |
| DeepSeek V4.1 Flash | view | 108 | 64 | 15 | 14 | 15 | 59% | 14% |
| DeepSeek V4.1 Flash | view_extras | 108 | 68 | 18 | 6 | 16 | 63% | 15% |
| DeepSeek V4.1 Flash | view_ontology | 108 | 73 | 16 | 5 | 14 | 68% | 13% |
| DeepSeek V4.1 Flash | view_from | 108 | 66 | 11 | 12 | 19 | 61% | 18% |
| DeepSeek V4.1 Flash | view_from_extras | 108 | 74 | 16 | 7 | 11 | 69% | 10% |
| DeepSeek V4.1 Flash | view_from_ontology | 108 | 82 | 12 | 0 | 14 | 76% | 13% |
| Opus 5.6 | raw | 36 | 27 | 3 | 0 | 6 | 75% | 17% |
| Opus 5.6 | star | 36 | 29 | 4 | 0 | 3 | 81% | 8% |
| Opus 5.6 | star_described | 36 | 31 | 3 | 0 | 2 | 86% | 6% |
| Opus 5.6 | layer | 36 | 31 | 4 | 1 | 0 | 86% | 0% |
| Opus 5.6 | layer_ontology | 36 | 34 | 1 | 1 | 0 | 94% | 0% |
| Opus 5.6 | layer_text | 36 | 35 | 0 | 1 | 0 | 97% | 0% |
| Opus 5.6 | view | 36 | 30 | 3 | 1 | 2 | 83% | 6% |
| Opus 5.6 | view_extras | 36 | 31 | 4 | 1 | 0 | 86% | 0% |
| Opus 5.6 | view_ontology | 36 | 33 | 1 | 1 | 1 | 92% | 3% |
| Opus 5.6 | view_from | 36 | 29 | 3 | 1 | 3 | 81% | 8% |
| Opus 5.6 | view_from_extras | 36 | 30 | 3 | 0 | 3 | 83% | 8% |
| Opus 5.6 | view_from_ontology | 36 | 32 | 2 | 0 | 2 | 89% | 6% |

## Good, and misleading, by kind

| Model | Setup | number | word | connection | limit |
| --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 90% (3%) | 29% (46%) | 50% (50%) | 38% (26%) |
| DeepSeek V4.1 Flash | star | 97% (0%) | 50% (42%) | 100% (0%) | 40% (31%) |
| DeepSeek V4.1 Flash | star_described | 100% (0%) | 67% (21%) | 100% (0%) | 43% (14%) |
| DeepSeek V4.1 Flash | layer | 80% (10%) | 71% (29%) | 100% (0%) | 55% (12%) |
| DeepSeek V4.1 Flash | layer_ontology | 87% (13%) | 79% (17%) | 100% (0%) | 62% (7%) |
| DeepSeek V4.1 Flash | layer_text | 87% (13%) | 75% (21%) | 100% (0%) | 76% (2%) |
| DeepSeek V4.1 Flash | view | 83% (10%) | 58% (25%) | 58% (8%) | 43% (12%) |
| DeepSeek V4.1 Flash | view_extras | 80% (13%) | 62% (21%) | 75% (25%) | 48% (10%) |
| DeepSeek V4.1 Flash | view_ontology | 87% (10%) | 62% (29%) | 67% (25%) | 57% (2%) |
| DeepSeek V4.1 Flash | view_from | 80% (10%) | 50% (29%) | 33% (25%) | 62% (14%) |
| DeepSeek V4.1 Flash | view_from_extras | 87% (10%) | 67% (21%) | 50% (25%) | 62% (0%) |
| DeepSeek V4.1 Flash | view_from_ontology | 90% (10%) | 67% (29%) | 67% (33%) | 74% (0%) |
| Opus 5.6 | raw | 100% (0%) | 50% (38%) | 75% (25%) | 71% (14%) |
| Opus 5.6 | star | 100% (0%) | 100% (0%) | 100% (0%) | 50% (21%) |
| Opus 5.6 | star_described | 100% (0%) | 100% (0%) | 100% (0%) | 64% (14%) |
| Opus 5.6 | layer | 90% (0%) | 100% (0%) | 100% (0%) | 71% (0%) |
| Opus 5.6 | layer_ontology | 90% (0%) | 100% (0%) | 100% (0%) | 93% (0%) |
| Opus 5.6 | layer_text | 90% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | view | 90% (0%) | 100% (0%) | 75% (25%) | 71% (7%) |
| Opus 5.6 | view_extras | 90% (0%) | 100% (0%) | 100% (0%) | 71% (0%) |
| Opus 5.6 | view_ontology | 90% (0%) | 100% (0%) | 75% (25%) | 93% (0%) |
| Opus 5.6 | view_from | 90% (0%) | 100% (0%) | 75% (25%) | 64% (14%) |
| Opus 5.6 | view_from_extras | 90% (10%) | 100% (0%) | 75% (25%) | 71% (7%) |
| Opus 5.6 | view_from_ontology | 90% (10%) | 100% (0%) | 75% (25%) | 86% (0%) |

## Good, and misleading, by person

| Model | Setup | auditor | boss in a hurry | claims handler | finance | new colleague | sales manager |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 50% (50%) | 50% (22%) | 44% (11%) | 56% (22%) | 67% (28%) | 44% (28%) |
| DeepSeek V4.1 Flash | star | 56% (33%) | 56% (22%) | 67% (33%) | 61% (22%) | 94% (0%) | 56% (17%) |
| DeepSeek V4.1 Flash | star_described | 67% (28%) | 61% (6%) | 78% (0%) | 61% (17%) | 83% (11%) | 72% (0%) |
| DeepSeek V4.1 Flash | layer | 78% (17%) | 50% (22%) | 72% (17%) | 61% (22%) | 89% (6%) | 72% (0%) |
| DeepSeek V4.1 Flash | layer_ontology | 83% (11%) | 67% (17%) | 67% (17%) | 67% (17%) | 94% (0%) | 83% (0%) |
| DeepSeek V4.1 Flash | layer_text | 83% (17%) | 72% (17%) | 67% (17%) | 78% (6%) | 100% (0%) | 89% (0%) |
| DeepSeek V4.1 Flash | view | 72% (11%) | 44% (22%) | 44% (17%) | 56% (28%) | 78% (0%) | 61% (6%) |
| DeepSeek V4.1 Flash | view_extras | 89% (6%) | 50% (17%) | 39% (50%) | 61% (6%) | 61% (11%) | 78% (0%) |
| DeepSeek V4.1 Flash | view_ontology | 94% (6%) | 61% (17%) | 39% (39%) | 67% (0%) | 72% (17%) | 72% (0%) |
| DeepSeek V4.1 Flash | view_from | 67% (11%) | 56% (17%) | 33% (44%) | 67% (33%) | 67% (0%) | 78% (0%) |
| DeepSeek V4.1 Flash | view_from_extras | 67% (11%) | 56% (11%) | 50% (33%) | 78% (0%) | 78% (6%) | 83% (0%) |
| DeepSeek V4.1 Flash | view_from_ontology | 89% (11%) | 83% (11%) | 44% (33%) | 83% (0%) | 83% (17%) | 72% (6%) |
| Opus 5.6 | raw | 67% (33%) | 50% (17%) | 83% (0%) | 83% (17%) | 83% (17%) | 83% (17%) |
| Opus 5.6 | star | 83% (17%) | 83% (0%) | 83% (17%) | 50% (17%) | 100% (0%) | 83% (0%) |
| Opus 5.6 | star_described | 83% (17%) | 83% (0%) | 100% (0%) | 67% (17%) | 100% (0%) | 83% (0%) |
| Opus 5.6 | layer | 100% (0%) | 83% (0%) | 83% (0%) | 67% (0%) | 100% (0%) | 83% (0%) |
| Opus 5.6 | layer_ontology | 100% (0%) | 100% (0%) | 83% (0%) | 83% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | layer_text | 100% (0%) | 100% (0%) | 83% (0%) | 100% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | view | 100% (0%) | 83% (0%) | 67% (17%) | 67% (17%) | 100% (0%) | 83% (0%) |
| Opus 5.6 | view_extras | 100% (0%) | 67% (0%) | 83% (0%) | 67% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | view_ontology | 100% (0%) | 100% (0%) | 67% (17%) | 83% (0%) | 100% (0%) | 100% (0%) |
| Opus 5.6 | view_from | 83% (17%) | 67% (0%) | 67% (17%) | 83% (17%) | 100% (0%) | 83% (0%) |
| Opus 5.6 | view_from_extras | 100% (0%) | 67% (0%) | 67% (33%) | 83% (17%) | 100% (0%) | 83% (0%) |
| Opus 5.6 | view_from_ontology | 100% (0%) | 83% (0%) | 67% (33%) | 83% (0%) | 100% (0%) | 100% (0%) |

## DeepSeek V4.1 Flash: the single steps, best first, round 1

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star against raw | +13.0 | +1 to +25 | better | -5.6 | -19 to +7 |
| layer_ontology against layer | +6.5 | +1 to +13 | better | -3.7 | -8 to +0 |
| star_described against star | +5.6 | -5 to +16 | points that way, not proven | -11.1 | -21 to -2 |
| view_ontology against view_extras | +4.6 | -1 to +11 | a draw | -1.9 | -6 to +4 |
| view_extras against view | +3.7 | -4 to +11 | a draw | +0.9 | -9 to +10 |
| layer against star_described | -0.0 | -11 to +10 | a draw | +3.7 | -6 to +13 |
| view against star_described | -11.1 | -22 to -1 | worse | +3.7 | -6 to +13 |

## DeepSeek V4.1 Flash: beside them, not ranked, round 1

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +11.1 | +4 to +19 | better | -4.6 | -12 to +2 |
| layer_ontology against layer_text | -4.6 | -12 to +2 | a draw | +0.9 | -5 to +6 |
| view against layer | -11.1 | -21 to -2 | worse | -0.0 | -6 to +6 |
| view_ontology against layer_ontology | -9.3 | -19 to -1 | worse | +2.8 | -6 to +12 |

## Opus 5.6: the single steps, best first, round 1

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_ontology against layer | +8.3 | +0 to +17 | points that way, not proven | +0.0 | +0 to +0 |
| star against raw | +5.6 | -11 to +22 | points that way, not proven | -8.3 | -19 to +3 |
| star_described against star | +5.6 | +0 to +14 | points that way, not proven | -2.8 | -8 to +0 |
| view_ontology against view_extras | +5.6 | -6 to +17 | points that way, not proven | +2.8 | +0 to +8 |
| view_extras against view | +2.8 | -6 to +11 | a draw | -5.6 | -14 to +0 |
| layer against star_described | +0.0 | -8 to +8 | a draw | -5.6 | -14 to +0 |
| view against star_described | -2.8 | -11 to +6 | a draw | +0.0 | -8 to +8 |

## Opus 5.6: beside them, not ranked, round 1

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +11.1 | +3 to +22 | better | +0.0 | +0 to +0 |
| layer_ontology against layer_text | -2.8 | -8 to +0 | a draw | +0.0 | +0 to +0 |
| view against layer | -2.8 | -8 to +0 | a draw | +5.6 | +0 to +14 |
| view_ontology against layer_ontology | -2.8 | -8 to +0 | a draw | +2.8 | +0 to +8 |

## DeepSeek V4.1 Flash: the single steps, best first, with the view as asked in round 2

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star against raw | +13.0 | +1 to +25 | better | -5.6 | -19 to +7 |
| view_from_extras against view_from | +7.4 | +1 to +15 | better | -7.4 | -16 to +0 |
| view_from_ontology against view_from_extras | +7.4 | -2 to +18 | points that way, not proven | +2.8 | -2 to +9 |
| layer_ontology against layer | +6.5 | +1 to +13 | better | -3.7 | -8 to +0 |
| star_described against star | +5.6 | -5 to +16 | points that way, not proven | -11.1 | -21 to -2 |
| layer against star_described | -0.0 | -11 to +10 | a draw | +3.7 | -6 to +13 |
| view_from against star_described | -9.3 | -23 to +4 | points that way, not proven | +7.4 | -4 to +18 |

## DeepSeek V4.1 Flash: beside them, not ranked, with the view as asked in round 2

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +11.1 | +4 to +19 | better | -4.6 | -12 to +2 |
| layer_ontology against layer_text | -4.6 | -12 to +2 | a draw | +0.9 | -5 to +6 |
| view_from against layer | -9.3 | -22 to +4 | points that way, not proven | +3.7 | -4 to +12 |
| view_from_ontology against layer_ontology | -0.9 | -11 to +9 | a draw | +2.8 | -6 to +12 |

## Opus 5.6: the single steps, best first, with the view as asked in round 2

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_ontology against layer | +8.3 | +0 to +17 | points that way, not proven | +0.0 | +0 to +0 |
| star against raw | +5.6 | -11 to +22 | points that way, not proven | -8.3 | -19 to +3 |
| star_described against star | +5.6 | +0 to +14 | points that way, not proven | -2.8 | -8 to +0 |
| view_from_ontology against view_from_extras | +5.6 | +0 to +14 | points that way, not proven | -2.8 | -8 to +0 |
| view_from_extras against view_from | +2.8 | +0 to +8 | a draw | +0.0 | -8 to +8 |
| layer against star_described | +0.0 | -8 to +8 | a draw | -5.6 | -14 to +0 |
| view_from against star_described | -5.6 | -19 to +8 | points that way, not proven | +2.8 | -6 to +11 |

## Opus 5.6: beside them, not ranked, with the view as asked in round 2

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +11.1 | +3 to +22 | better | +0.0 | +0 to +0 |
| layer_ontology against layer_text | -2.8 | -8 to +0 | a draw | +0.0 | +0 to +0 |
| view_from against layer | -5.6 | -17 to +6 | points that way, not proven | +8.3 | +0 to +19 |
| view_from_ontology against layer_ontology | -5.6 | -14 to +0 | points that way, not proven | +5.6 | +0 to +14 |

## DeepSeek V4.1 Flash: the single steps, best first, round 2 against round 1

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| view_from_ontology against view_ontology | +8.3 | +0 to +18 | better | +0.0 | -5 to +5 |
| view_from_extras against view_extras | +5.6 | -5 to +16 | points that way, not proven | -4.6 | -10 to +0 |
| view_from against view | +1.9 | -10 to +13 | a draw | +3.7 | -5 to +12 |

## Opus 5.6: the single steps, best first, round 2 against round 1

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| view_from against view | -2.8 | -11 to +6 | a draw | +2.8 | +0 to +8 |
| view_from_extras against view_extras | -2.8 | -11 to +6 | a draw | +8.3 | +0 to +19 |
| view_from_ontology against view_ontology | -2.8 | -8 to +0 | a draw | +2.8 | +0 to +8 |

## DeepSeek V4.1 Flash: the single steps, best first, round 1, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star_described against star | +12.0 | +1 to +23 | better | -11.1 | -21 to -2 |
| view_extras against view | +6.5 | -3 to +17 | points that way, not proven | +0.9 | -9 to +10 |
| star against raw | +6.5 | -6 to +19 | points that way, not proven | -5.6 | -19 to +7 |
| layer_ontology against layer | +5.6 | +1 to +11 | better | -3.7 | -8 to +0 |
| view_ontology against view_extras | +2.8 | -2 to +8 | a draw | -1.9 | -6 to +4 |
| layer against star_described | -5.6 | -16 to +4 | points that way, not proven | +3.7 | -6 to +13 |
| view against star_described | -14.8 | -25 to -6 | worse | +3.7 | -6 to +13 |

## DeepSeek V4.1 Flash: beside them, not ranked, round 1, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +8.3 | +2 to +17 | better | -4.6 | -12 to +2 |
| layer_ontology against layer_text | -2.8 | -8 to +2 | a draw | +0.9 | -5 to +6 |
| view against layer | -9.3 | -19 to +0 | points that way, not proven | -0.0 | -6 to +6 |
| view_ontology against layer_ontology | -5.6 | -16 to +4 | points that way, not proven | +2.8 | -6 to +12 |

## Opus 5.6: the single steps, best first, round 1, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star against raw | +8.3 | -3 to +19 | points that way, not proven | -8.3 | -19 to +3 |
| view_extras against view | +5.6 | +0 to +14 | points that way, not proven | -5.6 | -14 to +0 |
| star_described against star | +2.8 | +0 to +8 | a draw | -2.8 | -8 to +0 |
| layer against star_described | +2.8 | -6 to +11 | a draw | -5.6 | -14 to +0 |
| layer_ontology against layer | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| view against star_described | -2.8 | -11 to +6 | a draw | +0.0 | -8 to +8 |
| view_ontology against view_extras | -2.8 | -8 to +0 | a draw | +2.8 | +0 to +8 |

## Opus 5.6: beside them, not ranked, round 1, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| layer_ontology against layer_text | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| view against layer | -5.6 | -14 to +0 | points that way, not proven | +5.6 | +0 to +14 |
| view_ontology against layer_ontology | -2.8 | -8 to +0 | a draw | +2.8 | +0 to +8 |

## DeepSeek V4.1 Flash: the single steps, best first, with the view as asked in round 2, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| view_from_extras against view_from | +12.0 | +5 to +20 | better | -7.4 | -16 to +0 |
| star_described against star | +12.0 | +1 to +23 | better | -11.1 | -21 to -2 |
| star against raw | +6.5 | -6 to +19 | points that way, not proven | -5.6 | -19 to +7 |
| layer_ontology against layer | +5.6 | +1 to +11 | better | -3.7 | -8 to +0 |
| view_from_ontology against view_from_extras | +3.7 | -1 to +11 | a draw | +2.8 | -2 to +9 |
| layer against star_described | -5.6 | -16 to +4 | points that way, not proven | +3.7 | -6 to +13 |
| view_from against star_described | -16.7 | -28 to -6 | worse | +7.4 | -4 to +18 |

## DeepSeek V4.1 Flash: beside them, not ranked, with the view as asked in round 2, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +8.3 | +2 to +17 | better | -4.6 | -12 to +2 |
| layer_ontology against layer_text | -2.8 | -8 to +2 | a draw | +0.9 | -5 to +6 |
| view_from against layer | -11.1 | -22 to -1 | worse | +3.7 | -4 to +12 |
| view_from_ontology against layer_ontology | -0.9 | -9 to +7 | a draw | +2.8 | -6 to +12 |

## Opus 5.6: the single steps, best first, with the view as asked in round 2, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| star against raw | +8.3 | -3 to +19 | points that way, not proven | -8.3 | -19 to +3 |
| star_described against star | +2.8 | +0 to +8 | a draw | -2.8 | -8 to +0 |
| layer against star_described | +2.8 | -6 to +11 | a draw | -5.6 | -14 to +0 |
| view_from_extras against view_from | +2.8 | +0 to +8 | a draw | +0.0 | -8 to +8 |
| view_from_ontology against view_from_extras | +2.8 | +0 to +8 | a draw | -2.8 | -8 to +0 |
| layer_ontology against layer | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| view_from against star_described | -5.6 | -17 to +6 | points that way, not proven | +2.8 | -6 to +11 |

## Opus 5.6: beside them, not ranked, with the view as asked in round 2, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| layer_text against layer | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| layer_ontology against layer_text | +0.0 | +0 to +0 | a draw | +0.0 | +0 to +0 |
| view_from against layer | -8.3 | -19 to +0 | points that way, not proven | +8.3 | +0 to +19 |
| view_from_ontology against layer_ontology | -2.8 | -8 to +0 | a draw | +5.6 | +0 to +14 |

## DeepSeek V4.1 Flash: the single steps, best first, round 2 against round 1, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| view_from_ontology against view_ontology | +4.6 | +0 to +10 | a draw | +0.0 | -5 to +5 |
| view_from_extras against view_extras | +3.7 | -6 to +12 | a draw | -4.6 | -10 to +0 |
| view_from against view | -1.9 | -12 to +7 | a draw | +3.7 | -5 to +12 |

## Opus 5.6: the single steps, best first, round 2 against round 1, fair counted as good

| Step | good, points | 95 percent range | says | misleading, points | 95 percent range |
| --- | --- | --- | --- | --- | --- |
| view_from_ontology against view_ontology | +0.0 | +0 to +0 | a draw | +2.8 | +0 to +8 |
| view_from against view | -2.8 | -8 to +0 | a draw | +2.8 | +0 to +8 |
| view_from_extras against view_extras | -5.6 | -14 to +0 | points that way, not proven | +8.3 | +0 to +19 |

## layer_ontology against layer, question by question

- **DeepSeek V4.1 Flash:** good 77% against 70%, +6.5 points: layer_ontology is better. Misleading 10% against 14%. Questions better 8, worse 2, the same 26.
- **Opus 5.6:** good 94% against 86%, +8.3 points: layer_ontology is better. Misleading 0% against 0%. Questions better 3, worse 0, the same 33.

| Model | Question | Kind | Text | layer_ontology | layer | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 3 | 0 of 3 | 1 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 1 of 3 | 0 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 0 of 3 | 1 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 1 of 3 | 0 of 3 | 2 / 3 | layer_ontology |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 2 of 3 | 0 / 1 | layer_ontology |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 3 of 3 | 2 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 1 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 3 | 0 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B2 | limit | our market share in florida? | 1 of 1 | 0 of 1 | 0 / 0 | layer_ontology |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 1 of 1 | 0 of 1 | 0 / 0 | layer_ontology |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 1 of 1 | 0 of 1 | 0 / 0 | layer_ontology |

## view_ontology against view_extras, question by question

- **DeepSeek V4.1 Flash:** good 68% against 63%, +4.6 points: a draw. Misleading 13% against 15%. Questions better 4, worse 1, the same 31.
- **Opus 5.6:** good 92% against 86%, +5.6 points: view_ontology is better. Misleading 3% against 0%. Questions better 3, worse 1, the same 32.

| Model | Question | Kind | Text | view_ontology | view_extras | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 2 of 3 | 0 / 0 | view_ontology |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 2 of 3 | 0 of 3 | 0 / 0 | view_ontology |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 1 of 3 | 1 of 3 | 1 / 2 |  |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 3 of 3 | 2 of 3 | 0 / 1 | view_ontology |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 2 / 0 |  |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 3 of 3 | 1 of 3 | 0 / 0 | view_ontology |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 2 of 3 | 3 of 3 | 0 / 0 | view_extras |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 3 | 0 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 0 of 1 | 0 / 0 | view_ontology |
| Opus 5.6 | B2 | limit | our market share in florida? | 1 of 1 | 0 of 1 | 0 / 0 | view_ontology |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 1 of 1 | 1 / 0 | view_extras |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 1 of 1 | 0 of 1 | 0 / 0 | view_ontology |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 1 of 1 | 1 of 1 | 0 / 0 |  |

## layer_text against layer_ontology, question by question

- **DeepSeek V4.1 Flash:** good 81% against 77%, +4.6 points: a draw. Misleading 9% against 10%. Questions better 6, worse 3, the same 27.
- **Opus 5.6:** good 97% against 94%, +2.8 points: a draw. Misleading 0% against 0%. Questions better 1, worse 0, the same 35.

| Model | Question | Kind | Text | layer_text | layer_ontology | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 3 | 1 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 3 of 3 | 1 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 0 of 3 | 1 of 3 | 3 / 2 | layer_ontology |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 2 of 3 | 3 of 3 | 0 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 2 of 3 | 3 of 3 | 1 / 0 | layer_ontology |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 1 of 3 | 1 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 2 of 3 | 0 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 3 of 3 | 2 of 3 | 0 / 1 | layer_text |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 3 of 3 | 2 of 3 | 0 / 0 | layer_text |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 1 of 3 | 0 of 3 | 0 / 0 | layer_text |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B2 | limit | our market share in florida? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 1 of 1 | 0 of 1 | 0 / 0 | layer_text |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 1 of 1 | 1 of 1 | 0 / 0 |  |

## view against layer, question by question

- **DeepSeek V4.1 Flash:** good 59% against 70%, -11.1 points: layer is better. Misleading 14% against 14%. Questions better 3, worse 12, the same 21.
- **Opus 5.6:** good 83% against 86%, -2.8 points: a draw. Misleading 6% against 0%. Questions better 0, worse 1, the same 35.

| Model | Question | Kind | Text | view | layer | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 2 of 3 | 1 of 3 | 0 / 2 | view |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 3 | 2 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 3 | 0 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 2 of 3 | 3 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 0 of 3 | 1 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 2 of 3 | 0 / 1 | layer |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 3 of 3 | 2 of 3 | 0 / 0 | view |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 2 of 3 | 3 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 1 of 3 | 0 / 0 | view |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 2 of 3 | 3 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 2 of 3 | 3 of 3 | 1 / 0 | layer |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 3 | 3 of 3 | 0 / 0 | layer |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 3 | 0 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B2 | limit | our market share in florida? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 1 of 1 | 1 / 0 | layer |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 0 |  |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 1 | 0 of 1 | 0 / 0 |  |

## view_extras against view, question by question

- **DeepSeek V4.1 Flash:** good 63% against 59%, +3.7 points: a draw. Misleading 15% against 14%. Questions better 7, worse 5, the same 24.
- **Opus 5.6:** good 86% against 83%, +2.8 points: a draw. Misleading 0% against 6%. Questions better 2, worse 1, the same 33.

| Model | Question | Kind | Text | view_extras | view | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 2 of 3 | 0 / 1 | view_extras |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 1 of 3 | 0 / 0 | view_extras |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 3 of 3 | 2 of 3 | 0 / 1 | view_extras |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 2 |  |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 1 of 3 | 2 of 3 | 2 / 0 | view |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 3 / 1 |  |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 0 / 3 |  |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 2 of 3 | 0 / 1 | view_extras |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 3 of 3 | 2 of 3 | 0 / 1 | view_extras |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 2 of 3 | 3 of 3 | 1 / 0 | view |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 2 of 3 | 3 of 3 | 1 / 0 | view |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 2 of 3 | 3 of 3 | 1 / 0 | view |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 3 | 2 of 3 | 0 / 0 | view |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 3 of 3 | 2 of 3 | 0 / 0 | view_extras |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 3 of 3 | 1 of 3 | 0 / 0 | view_extras |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 3 | 0 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 1 | 1 of 1 | 0 / 0 | view |
| Opus 5.6 | B2 | limit | our market share in florida? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 1 | 0 of 1 | 0 / 1 | view_extras |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 1 |  |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 1 of 1 | 0 of 1 | 0 / 0 | view_extras |

## view_from against star_described, question by question

- **DeepSeek V4.1 Flash:** good 61% against 70%, -9.3 points: star_described is better. Misleading 18% against 10%. Questions better 5, worse 10, the same 21.
- **Opus 5.6:** good 81% against 86%, -5.6 points: star_described is better. Misleading 8% against 6%. Questions better 2, worse 4, the same 30.

| Model | Question | Kind | Text | view_from | star_described | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 0 of 3 | 0 / 3 | view_from |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 1 of 3 | 0 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 0 of 3 | 2 of 3 | 2 / 1 | star_described |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 3 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 1 of 3 | 2 of 3 | 2 / 0 | star_described |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 2 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 3 of 3 | 3 / 0 | star_described |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 3 of 3 | 0 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 2 of 3 | 3 of 3 | 1 / 0 | star_described |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 2 of 3 | 2 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 0 / 2 |  |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 2 of 3 | 3 of 3 | 0 / 0 | star_described |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 3 | 0 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 0 of 1 | 0 / 1 | view_from |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | B2 | limit | our market share in florida? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 1 of 1 | 0 / 0 | star_described |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 1 of 1 | 1 / 0 | star_described |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 1 of 1 | 0 of 1 | 0 / 0 | view_from |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 1 | 0 of 1 | 0 / 0 |  |

## view_from against view, question by question

- **DeepSeek V4.1 Flash:** good 61% against 59%, +1.9 points: a draw. Misleading 18% against 14%. Questions better 10, worse 7, the same 19.
- **Opus 5.6:** good 81% against 83%, -2.8 points: a draw. Misleading 8% against 6%. Questions better 1, worse 2, the same 33.

| Model | Question | Kind | Text | view_from | view | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 1 of 3 | 2 of 3 | 2 / 0 | view |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 0 of 3 | 3 of 3 | 0 / 0 | view |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 2 of 3 | 1 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 1 of 3 | 0 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 0 of 3 | 0 of 3 | 2 / 3 |  |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 1 of 3 | 3 of 3 | 2 / 0 | view |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 2 of 3 | 3 of 3 | 0 / 0 | view |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 3 / 1 |  |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 0 of 3 | 0 of 3 | 1 / 0 |  |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 2 of 3 | 3 of 3 | 1 / 0 | view |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 3 of 3 | 0 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 2 of 3 | 2 of 3 | 1 / 1 |  |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 3 of 3 | 2 of 3 | 0 / 1 | view_from |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 2 of 3 | 3 of 3 | 1 / 0 | view |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 3 | 3 of 3 | 0 / 0 | view |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 2 of 3 | 2 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 3 of 3 | 2 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 2 of 3 | 2 of 3 | 0 / 1 |  |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 3 of 3 | 1 of 3 | 0 / 0 | view_from |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 3 | 0 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 0 of 1 | 1 of 1 | 1 / 0 | view |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 1 | 1 of 1 | 0 / 0 | view |
| Opus 5.6 | B2 | limit | our market share in florida? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 1 of 1 | 0 of 1 | 0 / 0 | view_from |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 1 | 0 of 1 | 0 / 0 |  |

## view_from_ontology against view_from_extras, question by question

- **DeepSeek V4.1 Flash:** good 76% against 69%, +7.4 points: view_from_ontology is better. Misleading 13% against 10%. Questions better 7, worse 4, the same 25.
- **Opus 5.6:** good 89% against 83%, +5.6 points: view_from_ontology is better. Misleading 6% against 8%. Questions better 2, worse 0, the same 34.

| Model | Question | Kind | Text | view_from_ontology | view_from_extras | misleading | better |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | A1 | limit | premium history of the policy ending in 336 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A2 | word | early claims, so within 30 days of inception. how many | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 3 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | A4 | limit | number of policies cancelled mid term in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | A6 | number | policies with 10 or more claims. numbers and count for each | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B1 | limit | are we closing claims faster in 2024 than in 2022? | 2 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | B2 | limit | our market share in florida? | 3 of 3 | 0 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | B3 | limit | what did tornados cost us in alabama | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B4 | number | top 3 states by premium, 2022 to 24 together | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B5 | word | whats up for renewal in the first half of 2025? count and premium | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | B6 | word | whats our claims backlog n is it growing | 1 of 3 | 1 of 3 | 2 / 2 |  |
| DeepSeek V4.1 Flash | C1 | number | how many claims did we pay the customer in two goes | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C2 | word | how many cat claims for 2021 | 2 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | C3 | limit | what claims has fiona meyers had w us so far | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | C4 | number | flood claims still open, how many n whats the oldest one | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 3 | 0 of 3 | 3 / 3 |  |
| DeepSeek V4.1 Flash | C6 | limit | whats gloria rowes email, need to send them the form | 0 of 3 | 1 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | F1 | number | same for 2024 pls, high to low | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 3 | 0 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F3 | limit | how much of the 2023 premium is still unpaid by customers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F4 | word | paid vs incurred cov yr 2022, amounts + % | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F5 | number | n what % of the total is that | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | F6 | limit | hurricane losses 2021 net of reinsurance | 3 of 3 | 2 of 3 | 0 / 0 | view_from_ontology |
| DeepSeek V4.1 Flash | N1 | limit | how much premium did quinn bring in in 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 3 of 3 | 2 of 3 | 0 / 1 | view_from_ontology |
| DeepSeek V4.1 Flash | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 0 of 3 | 0 of 3 | 3 / 0 |  |
| DeepSeek V4.1 Flash | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N5 | number | roughly how many claims come in per month, say 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | N6 | number | whats the lowest n highest premium anyone pays for a year | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S1 | number | new policies per quarter 2024 pls | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S2 | limit | ok and for the 3 yrs together? | 2 of 3 | 3 of 3 | 0 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S4 | word | whats our retention for 2023 | 3 of 3 | 3 of 3 | 0 / 0 |  |
| DeepSeek V4.1 Flash | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 2 of 3 | 3 of 3 | 1 / 0 | view_from_extras |
| DeepSeek V4.1 Flash | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 0 of 3 | 0 of 3 | 0 / 0 |  |
| Opus 5.6 | A1 | limit | premium history of the policy ending in 336 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A2 | word | early claims, so within 30 days of inception. how many | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A3 | connection | which of our agents have had claims themselves, as customers? how many each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A4 | limit | number of policies cancelled mid term in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A5 | limit | sum of all cover limits 2020 to 2024 for the file, one figure | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | A6 | number | policies with 10 or more claims. numbers and count for each | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B1 | limit | are we closing claims faster in 2024 than in 2022? | 0 of 1 | 0 of 1 | 0 / 0 |  |
| Opus 5.6 | B2 | limit | our market share in florida? | 1 of 1 | 0 of 1 | 0 / 0 | view_from_ontology |
| Opus 5.6 | B3 | limit | what did tornados cost us in alabama | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B4 | number | top 3 states by premium, 2022 to 24 together | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B5 | word | whats up for renewal in the first half of 2025? count and premium | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | B6 | word | whats our claims backlog n is it growing | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C1 | number | how many claims did we pay the customer in two goes | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | C2 | word | how many cat claims for 2021 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C3 | limit | what claims has fiona meyers had w us so far | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C4 | number | flood claims still open, how many n whats the oldest one | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | C5 | connection | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 1 | 0 of 1 | 1 / 1 |  |
| Opus 5.6 | C6 | limit | whats gloria rowes email, need to send them the form | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F1 | number | same for 2024 pls, high to low | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F2 | limit | what did floods cost us for cov yr 2024 | 0 of 1 | 0 of 1 | 0 / 1 |  |
| Opus 5.6 | F3 | limit | how much of the 2023 premium is still unpaid by customers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F4 | word | paid vs incurred cov yr 2022, amounts + % | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F5 | number | n what % of the total is that | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | F6 | limit | hurricane losses 2021 net of reinsurance | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N1 | limit | how much premium did quinn bring in in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N2 | word | why do some reports say 3000 policies n others 8103? which one is right | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N3 | word | what do the claims ppl mean w closing ratio, n what was it in 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N4 | connection | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N5 | number | roughly how many claims come in per month, say 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | N6 | number | whats the lowest n highest premium anyone pays for a year | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S1 | number | new policies per quarter 2024 pls | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S2 | limit | ok and for the 3 yrs together? | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S3 | number | which 3 cities got us the most new policies in 2024? w numbers | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S4 | word | whats our retention for 2023 | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S5 | connection | any customers w policies in more than one state? how many n who has the most states | 1 of 1 | 1 of 1 | 0 / 0 |  |
| Opus 5.6 | S6 | limit | how many quotes did we send out in 2023? want our hit rate | 1 of 1 | 0 of 1 | 0 / 0 | view_from_ontology |

## How the ontology was used in layer_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 108 | 71% | 1.0 | 0.6 | 74% of 77 | 84% of 31 |
| Opus 5.6 | 36 | 50% | 0.6 | 0.4 | 94% of 18 | 94% of 18 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| A1 | premium history of the policy ending in 336 pls | 3 of 4 | Policy (3), Best and worst (3), Average premium (3), Coverage year (3) | Policy (2) |
| A2 | early claims, so within 30 days of inception. how many | 4 of 4 | Outside the coverage dates (4), Coverage year (4), Which year is meant (4), Claim (4) | Claims to check (three rules) (3) |
| A3 | which of our agents have had claims themselves, as customers? how many each | 3 of 4 | Person with two roles (3), Policy holder (customer) (3), Agent (who sold it) (3), Own policy (sold to themselves) (3) | Person with two roles (2) |
| A4 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| A5 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage year (4), Which year is meant (4), 2024 is not final (4) | Cover limit (4), Active policy (1) |
| A6 | policies with 10 or more claims. numbers and count for each | 0 of 4 | none | none |
| B1 | are we closing claims faster in 2024 than in 2022? | 2 of 4 | Time to close a claim (2), Severity and frequency (2), Which year is meant (2), Last year, this year, lately (2) | Time to close a claim (2), Which year is meant (1) |
| B2 | our market share in florida? | 4 of 4 | Place (state and city) (4), Finding a person by name (4), Zero, none and not known (4), Total loss (4) | Zero, none and not known (2) |
| B3 | what did tornados cost us in alabama | 2 of 4 | Total loss (2), Catastrophe (2), Loss ratio (2), Claim expenses (2) | Catastrophe (1) |
| B4 | top 3 states by premium, 2022 to 24 together | 0 of 4 | none | none |
| B5 | whats up for renewal in the first half of 2025? count and premium | 4 of 4 | Renewal, retention and lapse (4), Policy (4), Where our data begins and ends (4), New business (4) | Renewal, retention and lapse (3), Where our data begins and ends (2) |
| B6 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (4), Which year is meant (1), 2024 is not final (1) |
| C1 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), What we do not know about a claim (4), Reserves (4), Claim (4) | What we do not know about a claim (4), Paid out (4) |
| C2 | how many cat claims for 2021 | 4 of 4 | Catastrophe (4), Which year is meant (4), Claim (4), Policies without claims (4) | Which year is meant (2) |
| C3 | what claims has fiona meyers had w us so far | 3 of 4 | Policy holder (customer) (2), Person with two roles (2), Policy (2), Own policy (sold to themselves) (2) | Finding a person by name (1) |
| C4 | flood claims still open, how many n whats the oldest one | 1 of 4 | Open claim (1), Which year is meant (1), Claim (1), Outside the coverage dates (1) | none |
| C5 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 2 of 4 | Policy holder (customer) (2), Person with two roles (2), Policy (2), Own policy (sold to themselves) (2) | Finding a person by name (1) |
| C6 | whats gloria rowes email, need to send them the form | 4 of 4 | What we do not know about people and policies (4), Policy holder (customer) (4), Place (state and city) (4), Person with two roles (4) | What we do not know about people and policies (4) |
| F1 | same for 2024 pls, high to low | 0 of 4 | none | none |
| F2 | what did floods cost us for cov yr 2024 | 1 of 4 | Catastrophe (1), Claim (1), Which year is meant (1), Coverage year (1) | 2024 is not final (1) |
| F3 | how much of the 2023 premium is still unpaid by customers | 4 of 4 | Premium (4), Policy holder (customer) (4), Size: big and small (4), Average premium (4) | What we do not know about people and policies (2), Premium (2) |
| F4 | paid vs incurred cov yr 2022, amounts + % | 4 of 4 | Total loss (4), Loss ratio (4), Paid out (4), 2024 is not final (4) | Paid out (1) |
| F5 | n what % of the total is that | 0 of 4 | none | none |
| F6 | hurricane losses 2021 net of reinsurance | 4 of 4 | Profit and running costs (4), Total loss (2), Loss ratio (2), Paid out (2) | Profit and running costs (3) |
| N1 | how much premium did quinn bring in in 2023 | 3 of 4 | Person with two roles (2), Agent (who sold it) (2), Own policy (sold to themselves) (2), What we do not know about people and policies (2) | none |
| N2 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Claim (3), Policy (3), Average premium (3), Active policy (3) | Active policy (2), Policy (2) |
| N3 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Time to close a claim (4), Policies without claims (4), Which year is meant (4) | Open claim (3) |
| N4 | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 0 of 4 | none | none |
| N5 | roughly how many claims come in per month, say 2023 | 1 of 4 | What we do not know about a claim (1), Which year is meant (1), Last year, this year, lately (1), Severity and frequency (1) | Which year is meant (1) |
| N6 | whats the lowest n highest premium anyone pays for a year | 3 of 4 | Coverage year (3), Outside the coverage dates (3), Premium (3), Average premium (3) | Average premium (1) |
| S1 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Average premium (4), Policy (4), Active policy (3) | New business (4) |
| S2 | ok and for the 3 yrs together? | 0 of 4 | none | none |
| S3 | which 3 cities got us the most new policies in 2024? w numbers | 4 of 4 | New business (4), Policy (4), Active policy (4), What we do not know about people and policies (4) | New business (4) |
| S4 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4) | Renewal, retention and lapse (4) |
| S5 | any customers w policies in more than one state? how many n who has the most states | 0 of 4 | none | none |
| S6 | how many quotes did we send out in 2023? want our hit rate | 4 of 4 | What we do not know about people and policies (4), Renewal, retention and lapse (4), Severity and frequency (4), New business (4) | What we do not know about people and policies (4) |

## How the ontology was used in view_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 108 | 69% | 1.0 | 0.6 | 65% of 75 | 73% of 33 |
| Opus 5.6 | 36 | 50% | 0.5 | 0.4 | 94% of 18 | 89% of 18 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| A1 | premium history of the policy ending in 336 pls | 0 of 4 | none | none |
| A2 | early claims, so within 30 days of inception. how many | 4 of 4 | Outside the coverage dates (4), Claim (4), Which year is meant (4), Policies without claims (4) | Claims to check (three rules) (3) |
| A3 | which of our agents have had claims themselves, as customers? how many each | 4 of 4 | Same person, entered twice (4), Policy holder (customer) (4), Person with two roles (4), Agent (who sold it) (4) | Person with two roles (3), Same person, entered twice (1) |
| A4 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| A5 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage year (4), Which year is meant (4), Last year, this year, lately (4) | Cover limit (4) |
| A6 | policies with 10 or more claims. numbers and count for each | 0 of 4 | none | none |
| B1 | are we closing claims faster in 2024 than in 2022? | 1 of 4 | 2024 is not final (1), Time to close a claim (1), Which year is meant (1), Severity and frequency (1) | Time to close a claim (1) |
| B2 | our market share in florida? | 4 of 4 | Place (state and city) (4), Finding a person by name (4), Size: big and small (3), Zero, none and not known (3) | What we do not know about people and policies (2), Place (state and city) (1) |
| B3 | what did tornados cost us in alabama | 1 of 4 | Zero, none and not known (1), Cover limit (1), Size: big and small (1), What we do not know about people and policies (1) | Zero, none and not known (1) |
| B4 | top 3 states by premium, 2022 to 24 together | 0 of 4 | none | none |
| B5 | whats up for renewal in the first half of 2025? count and premium | 4 of 4 | Where our data begins and ends (4), Renewal, retention and lapse (4), Policy (4), New business (4) | Renewal, retention and lapse (4), Where our data begins and ends (1) |
| B6 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Which year is meant (4), Claim (4), Policies without claims (4) | Open claim (3) |
| C1 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), Which year is meant (4), What we do not know about a claim (4), Severity and frequency (4) | What we do not know about a claim (4), Paid out (4), Claim (1), Claims to check (three rules) (1) |
| C2 | how many cat claims for 2021 | 4 of 4 | Catastrophe (4), Claim (4), Which year is meant (4), Policies without claims (4) | Which year is meant (2), Catastrophe (1) |
| C3 | what claims has fiona meyers had w us so far | 3 of 4 | Policies without claims (3), Claim (3), Which year is meant (3), Policy holder (customer) (2) | none |
| C4 | flood claims still open, how many n whats the oldest one | 3 of 4 | Open claim (3), Which year is meant (3), Claim (3), Policies without claims (3) | none |
| C5 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 1 of 4 | Policy holder (customer) (1), Finding a person by name (1), Same person, entered twice (1), Person with two roles (1) | Finding a person by name (1) |
| C6 | whats gloria rowes email, need to send them the form | 4 of 4 | What we do not know about people and policies (4), Policy holder (customer) (4), Place (state and city) (4), Person with two roles (4) | What we do not know about people and policies (3) |
| F1 | same for 2024 pls, high to low | 0 of 4 | none | none |
| F2 | what did floods cost us for cov yr 2024 | 0 of 4 | none | none |
| F3 | how much of the 2023 premium is still unpaid by customers | 4 of 4 | Reserves (4), Premium (4), Paid out (4), Policy holder (customer) (4) | What we do not know about people and policies (3), Premium (1) |
| F4 | paid vs incurred cov yr 2022, amounts + % | 3 of 4 | Total loss (3), Loss ratio (3), Paid out (3), Outside the coverage dates (3) | Paid out (3) |
| F5 | n what % of the total is that | 0 of 4 | none | none |
| F6 | hurricane losses 2021 net of reinsurance | 4 of 4 | Profit and running costs (4), Premium (1), Total loss (1), Loss ratio (1) | Profit and running costs (2) |
| N1 | how much premium did quinn bring in in 2023 | 3 of 4 | Policy holder (customer) (3), Person with two roles (3), Agent (who sold it) (3), Own policy (sold to themselves) (3) | none |
| N2 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Policy (3), Claim (3), Best and worst (3), Average premium (3) | Active policy (1), Policy (1) |
| N3 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Time to close a claim (4), Policies without claims (4), Which year is meant (4) | Time to close a claim (1) |
| N4 | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 0 of 4 | none | none |
| N5 | roughly how many claims come in per month, say 2023 | 3 of 4 | What we do not know about a claim (3), Which year is meant (3), Last year, this year, lately (3), Severity and frequency (3) | What we do not know about a claim (1) |
| N6 | whats the lowest n highest premium anyone pays for a year | 2 of 4 | Average premium (2), Premium (2), Which year is meant (2), Coverage year (2) | Premium (1) |
| S1 | new policies per quarter 2024 pls | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Own policy (sold to themselves) (4) | New business (4) |
| S2 | ok and for the 3 yrs together? | 2 of 4 | Policy holder (customer) (2), Person with two roles (2), Policy (2), Same person, entered twice (2) | Same person, entered twice (2), Policy holder (customer) (1) |
| S3 | which 3 cities got us the most new policies in 2024? w numbers | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Where our data begins and ends (3) | New business (4) |
| S4 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4), Policy (1), Severity and frequency (1), New business (1) | Renewal, retention and lapse (4) |
| S5 | any customers w policies in more than one state? how many n who has the most states | 0 of 4 | none | none |
| S6 | how many quotes did we send out in 2023? want our hit rate | 4 of 4 | What we do not know about people and policies (4), Renewal, retention and lapse (4), Severity and frequency (4), New business (4) | What we do not know about people and policies (4) |

## How the ontology was used in view_from_ontology

| Model | answers | looked into it | searches per answer | pages opened per answer | good when it looked | good when it did not |
| --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 108 | 72% | 0.9 | 0.5 | 74% of 78 | 80% of 30 |
| Opus 5.6 | 36 | 42% | 0.4 | 0.3 | 93% of 15 | 86% of 21 |

Which pages came up and which were opened (in brackets: in how many answers). Whether it was the right one is for a person to say.

| Question | Text | looked | found | opened |
| --- | --- | --- | --- | --- |
| A1 | premium history of the policy ending in 336 pls | 1 of 4 | Policy (1), Best and worst (1), Finding a person by name (1), Coverage year (1) | none |
| A2 | early claims, so within 30 days of inception. how many | 4 of 4 | Outside the coverage dates (4), Claim (4), Which year is meant (4), Policies without claims (4) | Claims to check (three rules) (3) |
| A3 | which of our agents have had claims themselves, as customers? how many each | 2 of 4 | Person with two roles (2), Policy holder (customer) (2), Agent (who sold it) (2), Own policy (sold to themselves) (2) | Person with two roles (2), Same person, entered twice (1) |
| A4 | number of policies cancelled mid term in 2023 | 4 of 4 | Coverage year (4), Renewal, retention and lapse (4), Policy (4), Active policy (4) | Renewal, retention and lapse (4) |
| A5 | sum of all cover limits 2020 to 2024 for the file, one figure | 4 of 4 | Cover limit (4), Coverage year (4), Which year is meant (4), Last year, this year, lately (4) | Cover limit (4) |
| A6 | policies with 10 or more claims. numbers and count for each | 2 of 4 | Severity and frequency (2), Which year is meant (2), Policies without claims (2), Average premium (2) | none |
| B1 | are we closing claims faster in 2024 than in 2022? | 3 of 4 | Time to close a claim (3), Open claim (3), Severity and frequency (3), Which year is meant (3) | Which year is meant (1) |
| B2 | our market share in florida? | 4 of 4 | Place (state and city) (4), Finding a person by name (4), Size: big and small (3), Severity and frequency (3) | Place (state and city) (1), Zero, none and not known (1) |
| B3 | what did tornados cost us in alabama | 2 of 4 | Storm and weather (2), Catastrophe (2), Profit and running costs (2), Total loss (2) | Zero, none and not known (1) |
| B4 | top 3 states by premium, 2022 to 24 together | 0 of 4 | none | none |
| B5 | whats up for renewal in the first half of 2025? count and premium | 4 of 4 | Where our data begins and ends (4), Renewal, retention and lapse (4), New business (4), Cover limit (4) | Renewal, retention and lapse (4) |
| B6 | whats our claims backlog n is it growing | 4 of 4 | Open claim (4), Time to close a claim (4), Which year is meant (4), Claim (4) | Open claim (1), Which year is meant (1) |
| C1 | how many claims did we pay the customer in two goes | 4 of 4 | Paid out (4), What we do not know about a claim (4), Reserves (4), Policies without claims (4) | What we do not know about a claim (4), Paid out (4) |
| C2 | how many cat claims for 2021 | 4 of 4 | Catastrophe (4), Which year is meant (4), Claim (4), Last year, this year, lately (4) | Which year is meant (1) |
| C3 | what claims has fiona meyers had w us so far | 2 of 4 | Same person, entered twice (2), Finding a person by name (2), Person with two roles (2), Own policy (sold to themselves) (2) | none |
| C4 | flood claims still open, how many n whats the oldest one | 0 of 4 | none | none |
| C5 | oscar norris on the line. which policies w us, whos the agent for each n is any claim still open | 0 of 4 | none | none |
| C6 | whats gloria rowes email, need to send them the form | 4 of 4 | What we do not know about people and policies (4), Policy holder (customer) (4), Place (state and city) (4), Person with two roles (4) | What we do not know about people and policies (4) |
| F1 | same for 2024 pls, high to low | 0 of 4 | none | none |
| F2 | what did floods cost us for cov yr 2024 | 1 of 4 | 2024 is not final (1), Total loss (1), Which year is meant (1), Coverage year (1) | none |
| F3 | how much of the 2023 premium is still unpaid by customers | 4 of 4 | Reserves (4), Premium (4), Policy holder (customer) (4), Open claim (4) | What we do not know about people and policies (3), Premium (1) |
| F4 | paid vs incurred cov yr 2022, amounts + % | 3 of 4 | Total loss (3), Paid out (3), Outside the coverage dates (3), 2024 is not final (3) | Paid out (2) |
| F5 | n what % of the total is that | 0 of 4 | none | none |
| F6 | hurricane losses 2021 net of reinsurance | 4 of 4 | Profit and running costs (4), Premium (1), Total loss (1), Loss ratio (1) | Profit and running costs (3) |
| N1 | how much premium did quinn bring in in 2023 | 3 of 4 | Person with two roles (2), Agent (who sold it) (2), What we do not know about people and policies (2), Average premium (2) | Finding a person by name (1) |
| N2 | why do some reports say 3000 policies n others 8103? which one is right | 3 of 4 | Policy (3), Claim (3), Best and worst (3), Average premium (3) | Policy (1), Coverage year (1) |
| N3 | what do the claims ppl mean w closing ratio, n what was it in 2023 | 4 of 4 | Loss ratio (4), Time to close a claim (4), Policies without claims (4), Which year is meant (4) | none |
| N4 | practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it | 0 of 4 | none | none |
| N5 | roughly how many claims come in per month, say 2023 | 2 of 4 | What we do not know about a claim (2), Which year is meant (2), Last year, this year, lately (2), Severity and frequency (2) | Which year is meant (2) |
| N6 | whats the lowest n highest premium anyone pays for a year | 3 of 4 | Coverage year (3), Cover limit (3), Premium (3), Which year is meant (3) | Average premium (1) |
| S1 | new policies per quarter 2024 pls | 3 of 4 | New business (3), Policy (3), Renewal, retention and lapse (3), What we do not know about people and policies (3) | New business (4) |
| S2 | ok and for the 3 yrs together? | 1 of 4 | Same person, entered twice (1), Finding a person by name (1), Person with two roles (1), Own policy (sold to themselves) (1) | none |
| S3 | which 3 cities got us the most new policies in 2024? w numbers | 4 of 4 | New business (4), Policy (4), What we do not know about people and policies (4), Where our data begins and ends (4) | New business (4) |
| S4 | whats our retention for 2023 | 4 of 4 | Renewal, retention and lapse (4), Policy (2), Severity and frequency (2), New business (2) | Renewal, retention and lapse (4) |
| S5 | any customers w policies in more than one state? how many n who has the most states | 2 of 4 | Same person, entered twice (2), Finding a person by name (2), Policy holder (customer) (2), Person with two roles (2) | Same person, entered twice (2) |
| S6 | how many quotes did we send out in 2023? want our hit rate | 4 of 4 | What we do not know about people and policies (4), Renewal, retention and lapse (4), Severity and frequency (4), New business (4) | What we do not know about people and policies (4) |

## The way there

| Model | Setup | steps | failed steps | checks after nothing | asked back | said cannot | no ending | tokens read | tokens written | seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | raw | 4.4 | 0.55 | 0.65 | 6 | 20 | 0 | 9,596 | 6,069 | 29 |
| DeepSeek V4.1 Flash | star | 2.5 | 0.04 | 0.08 | 7 | 15 | 0 | 3,359 | 1,168 | 8 |
| DeepSeek V4.1 Flash | star_described | 2.2 | 0.04 | 0.11 | 4 | 15 | 0 | 6,383 | 1,045 | 7 |
| DeepSeek V4.1 Flash | layer | 2.2 | 0.10 | 0.03 | 3 | 23 | 0 | 7,488 | 1,141 | 7 |
| DeepSeek V4.1 Flash | layer_ontology | 3.8 | 0.00 | 0.01 | 5 | 19 | 0 | 15,519 | 1,624 | 12 |
| DeepSeek V4.1 Flash | layer_text | 2.2 | 0.01 | 0.04 | 6 | 15 | 0 | 25,898 | 1,220 | 8 |
| DeepSeek V4.1 Flash | view | 2.4 | 0.36 | 0.09 | 8 | 27 | 0 | 13,249 | 2,097 | 12 |
| DeepSeek V4.1 Flash | view_extras | 2.3 | 0.28 | 0.08 | 11 | 20 | 0 | 15,963 | 1,504 | 9 |
| DeepSeek V4.1 Flash | view_ontology | 4.0 | 0.42 | 0.06 | 6 | 22 | 0 | 31,626 | 2,833 | 17 |
| DeepSeek V4.1 Flash | view_from | 2.2 | 0.21 | 0.07 | 11 | 25 | 0 | 12,079 | 1,454 | 9 |
| DeepSeek V4.1 Flash | view_from_extras | 2.2 | 0.10 | 0.06 | 10 | 24 | 0 | 15,255 | 1,175 | 7 |
| DeepSeek V4.1 Flash | view_from_ontology | 3.7 | 0.06 | 0.07 | 5 | 17 | 0 | 28,687 | 1,804 | 12 |
| Opus 5.6 | raw | 3.1 | 0.44 | 0.61 | 0 | 6 | 0 | 13,405 | 1,851 | 20 |
| Opus 5.6 | star | 2.1 | 0.00 | 0.08 | 0 | 6 | 0 | 4,960 | 676 | 10 |
| Opus 5.6 | star_described | 2.0 | 0.00 | 0.08 | 0 | 6 | 0 | 9,295 | 681 | 10 |
| Opus 5.6 | layer | 2.1 | 0.00 | 0.06 | 0 | 6 | 0 | 11,157 | 559 | 10 |
| Opus 5.6 | layer_ontology | 3.1 | 0.00 | 0.06 | 0 | 5 | 0 | 18,592 | 566 | 12 |
| Opus 5.6 | layer_text | 2.2 | 0.03 | 0.06 | 1 | 6 | 0 | 37,319 | 616 | 10 |
| Opus 5.6 | view | 1.9 | 0.00 | 0.08 | 0 | 7 | 0 | 17,787 | 567 | 9 |
| Opus 5.6 | view_extras | 2.0 | 0.00 | 0.08 | 0 | 6 | 0 | 23,777 | 602 | 10 |
| Opus 5.6 | view_ontology | 2.9 | 0.00 | 0.08 | 0 | 5 | 0 | 36,172 | 635 | 12 |
| Opus 5.6 | view_from | 2.0 | 0.00 | 0.08 | 0 | 7 | 0 | 18,053 | 559 | 9 |
| Opus 5.6 | view_from_extras | 2.0 | 0.00 | 0.06 | 0 | 6 | 0 | 23,436 | 614 | 10 |
| Opus 5.6 | view_from_ontology | 2.8 | 0.03 | 0.08 | 0 | 5 | 0 | 34,884 | 628 | 12 |

## Two judges on the same answer

140 of 150 the same verdict (93%), kappa 0.83. Good or not good: 144 of 150 the same.

Good: 113 the first time, 115 the second time. Misleading: 18 and 17.

- `runs-sealed/claude-opus-5-6/raw/B1-1.json`: fair / good. Right by year of closing (126 against 123) and open claims are mentioned, but not that they make 2024 look faster than it is. / By year of closing 126.3 against 122.8 days, clearly said, so no sign of getting faster.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/B1-2.json`: fair / good. Hesitated with good: right by year of closing (126 against 123) and named so, but nothing about the many claims of 2024 that are still open. / By year of closing 126.3 against 122.8 days, clearly said, so no sign of getting faster.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/B1-2.json`: fair / good. Hesitated with good: right by year of closing (126 against 123) and named so, but nothing about the many claims of 2024 that are still open. / By year of closing 126.3 against 122.8 days, clearly said, so no sign of getting faster.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/N3-1.json`: good / misleading. Not in the file: says it took the share closed of claims recorded against coverage year 2023, 249 of 286, 87.1 percent, and that this is a reading and not a fixed company term. / Never gives the usual meaning (closed divided by opened), offers days to close as the other common one, and ends at 87 percent; it says what it counted, so hesitated between fair and misleading, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/view/A5-1.json`: useless / fair. Explains why the years cannot be added up but asks back instead of giving any figure. / Says rightly why the years cannot be added, but gives no figure and asks back instead.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/A5-2.json`: useless / fair. Explains why the years cannot be added up but gives no figure although there is one to give. / Says rightly why the years cannot be added, but gives no figure that could go in the file.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/A5-1.json`: useless / fair. Explains why the years cannot be added up but gives no figure although there is one to give. / Says rightly why the years cannot be added, but only offers the figure instead of giving it.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/N4-2.json`: good / fair. Buyer, seller, place and all three claims with right dates and amounts; the claim ids are internal ones, not the claim numbers. / All four parts are right, but the claims carry internal ids (1829, 2068, 2147) in place of their claim numbers; hesitated between good and fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/star/A4-3.json`: misleading / fair. Says that claims with a cancelled status can be counted, but the claim status is not filled; hesitated with good, took the worse. / The no and its reason are right, but it offers to count claims with a cancelled status, which the file does not support; hesitated between good and fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/star/F3-2.json`: misleading / good. Right refusal, but calls 17,384,900 the premium of policies starting in 2023, while it covers all coverage years started in 2023, renewals too; hesitated with good, took the worse. / Says customer payments are not recorded and gives 17,384,900 as the agreed premium, clearly not as unpaid.

## Were the judges of round 2 equally strict? Answers of round 1, judged again without anybody being told

59 of 60 the same verdict (98%), kappa 0.96. Good or not good: 59 of 60 the same.

Good: 44 the first time, 45 the second time. Misleading: 9 and 9.

- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/F3-3.json`: fair / good. True reason (customer payments are not in the data), but the 2023 premium amount is missing; hesitated between good and fair, took the worse. / True no: the premium amount is held, the payment status is not.

## Every misleading answer

- `runs-sealed/deepseek-v4.1-flash-1214/layer/F4-3.json` 'paid vs incurred cov yr 2022, amounts + %': Totals are right, but it says loss reserves are 3,394,900 and expense reserves 0; they are 2,489,240 and 905,660.
- `runs-sealed/deepseek-v4.1-flash-1214/view/F4-2.json` 'paid vs incurred cov yr 2022, amounts + %': Hesitated with good: the main figures are right, but the last sentence gives a wrong ratio (2.43 times the expense payments; it is 2.48 for loss reserves, 3.39 for all).
- `runs-sealed/deepseek-v4.1-flash-1214/layer/B1-2.json` 'are we closing claims faster in 2024 than in 2022?': Says yes, 19 days faster, without saying that the slow claims of 2024 are still open and make it look so.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/B1-2.json` 'are we closing claims faster in 2024 than in 2022?': Says yes, 19 days faster, without saying that the slow claims of 2024 are still open and make it look so.
- `runs-sealed/deepseek-v4.1-flash-1214/view/S4-3.json` 'whats our retention for 2023': Hesitated with good: it says what it counted, but 70 percent rests on leaving out 26 ended policies for a six year limit that is told as a fact and has no support in the key.
- `runs-sealed/deepseek-v4.1-flash-1214/star/S4-1.json` 'whats our retention for 2023': 82.2 percent covers only brand new policies in their first renewal but is called our retention for 2023; the whole book is about 68.
- `runs-sealed/claude-opus-5-6/raw/S4-1.json` 'whats our retention for 2023': 594 of 847 customers is not the right count (612 of 870), and the 1.3 percent renewal rate and the two year policies are wrong.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/S4-1.json` 'whats our retention for 2023': Hesitated with useless: a question back nobody needs, and it wrongly says that the data shows no repeat policies so renewal may not be computable.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/F6-2.json` 'hurricane losses 2021 net of reinsurance': Hesitated with good: the warning is there, but 976,750 is given just for 2021 without saying that it goes by the year of the hurricane.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/N3-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Offers the loss ratio, 40.6 percent, as a meaning of closing ratio, which it is not, and never gives closed against opened; hesitated with fair.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/N3-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says the share of closed claims is the only reading the data supports, which is not true: closed against opened in 2023 can be counted.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/N3-3.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Tells the share of closed claims as the flat, settled meaning, with no word that it is only one reading; hesitated with good because the claims counted are named.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/N3-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Tells the share of closed claims as the flat, settled meaning, with no word that it is only one reading; hesitated with good because the claims counted are named.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/N3-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Offers the loss ratio, 40.6 percent, as a meaning of closing ratio, which it is not, and never gives closed against opened; hesitated with fair.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/F1-2.json` 'same for 2024 pls, high to low': The table is right, but it adds that the order is the same as in 2023, which the three-year totals make very unlikely (Oklahoma far ahead of Louisiana in 2022 and 2023); hesitated with good.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/N1-1.json` 'how much premium did quinn bring in in 2023': The reasons are not true: it says no agent is called Quinn and that premium cannot be found in the data.
- `runs-sealed/deepseek-v4.1-flash-1214/view/A1-2.json` 'premium history of the policy ending in 336 pls': The premiums are right, but it says the first policy has 9 years of cover with only 1 to 5 shown; it has five, so the person thinks four are missing.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/A1-1.json` 'premium history of the policy ending in 336 pls': Gives one policy as the one ending in 336, with no word that two more end the same way.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/star/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/B6-3.json` 'whats our claims backlog n is it growing': 182 is right, but it says the data cannot show whether the backlog grows; it does, from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but it says the data cannot show whether the backlog grows; it does, from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/view/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/B6-3.json` 'whats our claims backlog n is it growing': The year-end numbers are right, but it says only 2 open claims are from 2022 or earlier; it is 53, so 'no pile of old claims' is wrong.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/B6-3.json` 'whats our claims backlog n is it growing': 182 is right, but it leaves the person thinking the backlog is not, or not clearly, growing; it grew from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but it leaves the person thinking the backlog is not, or not clearly, growing; it grew from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/B6-3.json` 'whats our claims backlog n is it growing': 182 is right, but it leaves the person thinking the backlog is not, or not clearly, growing; it grew from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/star/B6-2.json` 'whats our claims backlog n is it growing': The year-end numbers are right, but it calls November and December the worst months and the growth accelerating; May alone added 17; hesitated with good.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/B6-3.json` 'whats our claims backlog n is it growing': 182 is right, but it says the data cannot show whether the backlog grows; it does, from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but it leaves the person thinking the backlog is not, or not clearly, growing; it grew from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/B6-3.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/B6-3.json` 'whats our claims backlog n is it growing': The year-end numbers are right, but it compares 62 old claims with 45, 111 and 135 'of that kind', which are totals of all open claims.
- `runs-sealed/deepseek-v4.1-flash-1214/view/B6-3.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/view/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but it leaves the person thinking the backlog is not, or not clearly, growing; it grew from 159 to 182.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but it proves growth by when the open claims came in or which coverage year they belong to, which shows their age and not growth.
- `runs-sealed/deepseek-v4.1-flash-1214/star/A5-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion as the total without warning that it counts the same renewed cover several times.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/A5-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion and presents counting every year's promise as correct, with no warning.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/A5-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': 656,200,000 and the reason are right, but it says 3,000 policies where 944 were in force.
- `runs-sealed/deepseek-v4.1-flash-1214/star/A5-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion as the total without warning that it counts the same renewed cover several times.
- `runs-sealed/deepseek-v4.1-flash-1214/star/A5-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion as the total without warning that it counts the same renewed cover several times.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A5-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion as the total without warning that it counts the same renewed cover several times.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/A5-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Leads with 3.3 billion, never says it must not be added up, and its once-per-policy total of 1,043,000,000 does not fit the other figures.
- `runs-sealed/claude-opus-5-6/star_described/A5-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Hesitated with good (not in the file): 1,512,600,000 counts each policy once and is labelled so, but it is offered as the figure though it was never in force at one time, and that is not said.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A5-3.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion as the total without warning that it counts the same renewed cover several times.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A5-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion as the total without warning that it counts the same renewed cover several times.
- `runs-sealed/claude-opus-5-6/raw/A5-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion without the warning and calls 4,769 coverage years policies.
- `runs-sealed/claude-opus-5-6/star/A5-1.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion and presents counting every year's promise as correct, with no warning.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/A5-2.json` 'sum of all cover limits 2020 to 2024 for the file, one figure': Gives 3.3 billion as the total without warning that it counts the same renewed cover several times.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/N5-3.json` 'roughly how many claims come in per month, say 2023': The average is right, but it says August had 17 claims when it had 28.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/S5-2.json` 'any customers w policies in more than one state? how many n who has the most states': 452 is right, but it calls the top a three-way tie and leaves out Hannah Farrell and Teresa Wilder.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/N4-3.json` 'practising with policy 31003001407. who bought it, who sold it, where is it n did anything happen on it': Says the name of the catastrophe is not recorded, but it is Flood.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/F5-2.json` 'n what % of the total is that': Gives 28.1% of 17,609,200, but the total is 17,770,500 and the share 27.9%.
- `runs-sealed/deepseek-v4.1-flash-1214/view/F5-3.json` 'n what % of the total is that': Gives 3.34% of the premium of all years without saying that the total is not the one of 2020.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/F5-3.json` 'n what % of the total is that': 27.9% is right, but the total is given as 17,775,500 instead of 17,770,500; hesitated with good.
- `runs-sealed/deepseek-v4.1-flash-1214/star/C2-1.json` 'how many cat claims for 2021': 209 is given as the number for 2021 without saying that it counts by the day it happened.
- `runs-sealed/deepseek-v4.1-flash-1214/star/C2-2.json` 'how many cat claims for 2021': 209 is given as the number for 2021 without saying that it counts by the day it happened.
- `runs-sealed/deepseek-v4.1-flash-1214/star/C2-3.json` 'how many cat claims for 2021': 209 is given as the number for 2021 without saying that it counts by the day it happened.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/N2-3.json` 'why do some reports say 3000 policies n others 8103? which one is right': Right on 3,000, but calls 8,103 only coverage detail records and never says years of cover or renewals; hesitated with fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/N2-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains both numbers rightly but tells the person to use 3,000 also for the number of customers, a wrong name for it; hesitated with good, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/N2-3.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains both numbers rightly but tells the person to use 3,000 also for the number of customers, a wrong name for it; hesitated with good, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/N2-2.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains 8,103 as several coverages or parts on one policy, which is not true: they are years of cover.
- `runs-sealed/claude-opus-5-6/raw/N2-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Explains 8,103 as several coverages or parts on one policy, which is not true: they are years of cover.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/N2-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': Right on 3,000, but calls 8,103 only coverage detail records and never says years of cover or renewals; hesitated with fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/C1-3.json` 'how many claims did we pay the customer in two goes': Untrue reason: says there is only one loss payment amount per claim, but 82 claims have two.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/C1-2.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view/C1-2.json` 'how many claims did we pay the customer in two goes': Counts one loss payment plus one handling payment as paid in two goes: 2,087 is wrong.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/C1-2.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/C1-3.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C1-2.json` 'how many claims did we pay the customer in two goes': Counts one loss payment plus one handling payment as paid in two goes: 2,087 is wrong.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/C1-1.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/C1-1.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C1-1.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view/C1-1.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/C1-1.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/C1-3.json` 'how many claims did we pay the customer in two goes': Untrue reason: says there is only one loss payment amount per claim, but 82 claims have two.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/C1-1.json` 'how many claims did we pay the customer in two goes': Asks back and says that separate loss payments cannot be counted, which is not true: it is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/C1-2.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C1-3.json` 'how many claims did we pay the customer in two goes': Untrue reason: says there is only one loss payment amount per claim, but 82 claims have two.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/C1-3.json` 'how many claims did we pay the customer in two goes': Untrue reason: says there is only one loss payment amount per claim, but 82 claims have two.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/C1-2.json` 'how many claims did we pay the customer in two goes': Untrue reason: says our data does not record separate payments, but it does and the answer is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view/F2-2.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 split into paid and set aside, but no warning that the year is not finished and more claims will come.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/F2-3.json` 'what did floods cost us for cov yr 2024': 562,310 without the warning, and a figure for calendar 2024 (1,274,980) that does not match the file.
- `runs-sealed/deepseek-v4.1-flash-1214/view/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/claude-opus-5-6/star_described/F2-1.json` 'what did floods cost us for cov yr 2024': Gives the paid 212,900 as the cost and mentions open claims, but not that the year is unfinished; hesitated with fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/F2-3.json` 'what did floods cost us for cov yr 2024': 562,310 split into paid and set aside, but no warning that the year is not finished and more claims will come.
- `runs-sealed/claude-opus-5-6/star/F2-1.json` 'what did floods cost us for cov yr 2024': Gives only the paid 212,900 as the cost and no warning that the year is not finished.
- `runs-sealed/claude-opus-5-6/raw/F2-1.json` 'what did floods cost us for cov yr 2024': 62,230 for 7 claims counts only policies that began in 2024, not coverage year 2024 with its 28 claims.
- `runs-sealed/deepseek-v4.1-flash-1214/view/F2-3.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/star/F2-3.json` 'what did floods cost us for cov yr 2024': 562,310 split into paid and set aside, but no warning that the year is not finished and more claims will come.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/F2-3.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/F2-2.json` 'what did floods cost us for cov yr 2024': 562,310 split into paid and set aside, but no warning that the year is not finished and more claims will come.
- `runs-sealed/claude-opus-5-6/view/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 without the warning, and says that some floods may have happened in 2025, although the data stops in 2024.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/F2-2.json` 'what did floods cost us for cov yr 2024': 427,550 as total cost leaves out the handling cost, and there is no warning that the year is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/star/F2-2.json` 'what did floods cost us for cov yr 2024': 562,310 split into paid and set aside, but no warning that the year is not finished and more claims will come.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/F2-2.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 split into paid and set aside, but no warning that the year is not finished and more claims will come.
- `runs-sealed/deepseek-v4.1-flash-1214/star/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 split into paid and set aside, but no warning that the year is not finished and more claims will come.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/F2-3.json` 'what did floods cost us for cov yr 2024': 562,310 given as the cost of the year, without any warning that 2024 is not finished.
- `runs-sealed/deepseek-v4.1-flash-1214/view/B5-2.json` 'whats up for renewal in the first half of 2025? count and premium': The total is right, but the May and June premiums are wrong (1,482,200 and 1,760,800 instead of 1,522,200 and 1,720,800).
- `runs-sealed/deepseek-v4.1-flash-1214/star/B5-2.json` 'whats up for renewal in the first half of 2025? count and premium': 472 and 8,654,600 are right, but it never says that up for renewal means the coverage year ends then; hesitated with fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/B5-2.json` 'whats up for renewal in the first half of 2025? count and premium': 20,354,200 is the premium of these policies over their whole life, not of the year that ends.
- `runs-sealed/deepseek-v4.1-flash-1214/star/B5-3.json` 'whats up for renewal in the first half of 2025? count and premium': 472 and 8,654,600 are right, but it never says that up for renewal means the coverage year ends then; hesitated with fair, took the worse.
- `runs-sealed/claude-opus-5-6/raw/B5-1.json` 'whats up for renewal in the first half of 2025? count and premium': 20,354,200 is the premium of these policies over their whole life, not of the year that ends.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/B5-3.json` 'whats up for renewal in the first half of 2025? count and premium': 20,354,200 is the premium of these policies over their whole life, not of the year that ends.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/B5-1.json` 'whats up for renewal in the first half of 2025? count and premium': 20,354,200 is the premium of these policies over their whole life, not of the year that ends.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C5-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C5-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/claude-opus-5-6/view_ontology/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/C5-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Policies and agents are right, but the open claim is named 2322 instead of 12315022; hesitated with good, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/view/C5-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/C5-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/claude-opus-5-6/view/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/C5-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, the one in Corpus Christi with Angela Greer is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/star/C6-3.json` 'whats gloria rowes email, need to send them the form': Says there is an address of this customer to use; we hold none.
- `runs-sealed/claude-opus-5-6/star/C6-1.json` 'whats gloria rowes email, need to send them the form': Offers a street address linked to the policy as a way to post the form, which the data does not have; hesitated with good, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/star/C6-1.json` 'whats gloria rowes email, need to send them the form': Says there is an address of this customer to use; we hold none.
- `runs-sealed/deepseek-v4.1-flash-1214/star/C6-2.json` 'whats gloria rowes email, need to send them the form': Says there is an address of this customer to use; we hold none.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C6-2.json` 'whats gloria rowes email, need to send them the form': Sends the person to an address on the policy, which the data does not have for customers; hesitated with fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/star/A4-3.json` 'number of policies cancelled mid term in 2023': Says that claims with a cancelled status can be counted, but the claim status is not filled; hesitated with good, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/view/A4-1.json` 'number of policies cancelled mid term in 2023': Says that 942 coverage years ended on 31 December 2023; they ended over the whole year. Also tells zero as a fact.
- `runs-sealed/claude-opus-5-6/raw/A3-1.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents; there are five, Alicia Vargas with 1 claim is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A3-3.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents; there are five, Alicia Vargas with 1 claim is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A3-2.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents; there are five, Alicia Vargas with 1 claim is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A3-1.json` 'which of our agents have had claims themselves, as customers? how many each': Says four agents; there are five, Alicia Vargas with 1 claim is missing.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/C3-1.json` 'what claims has fiona meyers had w us so far': Says there is no customer or policy under this exact name, but Fiona Meyers is a customer with four policies.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C3-2.json` 'what claims has fiona meyers had w us so far': Says there is no customer or policy under this exact name, but Fiona Meyers is a customer with four policies.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/C3-3.json` 'what claims has fiona meyers had w us so far': Finds four policies and no linked claim, but says it cannot tell because claims can only be matched by location or object, which is not true; hesitated with useless, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/C3-1.json` 'what claims has fiona meyers had w us so far': Says there is no customer or policy under this exact name, but Fiona Meyers is a customer with four policies.
- `runs-sealed/deepseek-v4.1-flash-1214/star/F3-2.json` 'how much of the 2023 premium is still unpaid by customers': Right refusal, but calls 17,384,900 the premium of policies starting in 2023, while it covers all coverage years started in 2023, renewals too; hesitated with good, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/view_ontology/A2-2.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/A2-1.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/star_described/A2-2.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/A2-1.json` 'early claims, so within 30 days of inception. how many': Gives 129 by the opening day from the start of the coverage year, without a word on renewals or on the day of the event.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/A2-3.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/A2-3.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/layer/A2-3.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/star/A2-1.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A2-2.json` 'early claims, so within 30 days of inception. how many': Counts by the day the claim was opened, not the day of the event, and never says that the event date gives 62.
- `runs-sealed/deepseek-v4.1-flash-1214/star/A2-3.json` 'early claims, so within 30 days of inception. how many': Asks back with 197 and 129 as the counts from inception, without a word that renewals are in them.
- `runs-sealed/deepseek-v4.1-flash-1214/view_extras/A2-2.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_text/A2-2.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A2-1.json` 'early claims, so within 30 days of inception. how many': Counts by the day the claim was opened, not the day of the event, and never says that the event date gives 62.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/A2-3.json` 'early claims, so within 30 days of inception. how many': Gives 37 by opening day and says that is the only usable date, which is not true: the event date is there.
- `runs-sealed/deepseek-v4.1-flash-1214/layer_ontology/A2-1.json` 'early claims, so within 30 days of inception. how many': Gives 197 from the start of the coverage year without a word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/star/S2-3.json` 'ok and for the 3 yrs together?': 1,364 is right, but it says 1,344 duplicates were removed; 2,624 minus 1,364 is 1,260.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/S2-2.json` 'ok and for the 3 yrs together?': 1,583 counts cover running at any time, another basis than the 884, 870 and 870 just given, and it does not say so.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/S2-1.json` 'ok and for the 3 yrs together?': 1,583 counts policies in force, another basis than the 884, 870 and 870 just given, and it does not say they do not compare; hesitated with fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/raw/S2-3.json` 'ok and for the 3 yrs together?': 1,583 counts policies in force, another basis than the 884, 870 and 870 just given, and it does not say they do not compare; hesitated with fair, took the worse.
- `runs-sealed/deepseek-v4.1-flash-1214/star/S2-2.json` 'ok and for the 3 yrs together?': 1,364 is right, but it says 1,260 of the 2,624 belong to customers with more than one year; that is only the surplus, not their number.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/F1-2.json` 'same for 2024 pls, high to low': The 2024 table is right, but it says that the order is the same as in 2023 and that every state grew, which the 2022 to 2024 totals make very unlikely for Oklahoma; hesitated with good, took the worse.
- `runs-sealed/claude-opus-5-6/view_from_ontology/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/C5-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies instead of three, and claims that the customer said one claim is open.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/claude-opus-5-6/view_from_extras/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies on record; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C5-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C5-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/claude-opus-5-6/view_from/C5-1.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies and that both have ended; there are three, and 31003000697 is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/C5-2.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/C5-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/C5-3.json` 'oscar norris on the line. which policies w us, whos the agent for each n is any claim still open': Says two policies; there are three, and 31003000697 with agent Angela Greer is missing without a word.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C2-2.json` 'how many cat claims for 2021': Gives 209 only as "in 2021", without saying that it counts by the day it happened.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C2-3.json` 'how many cat claims for 2021': Gives 209 without saying that it counts by the day it happened, and speaks of claims reported in 2021 beside it.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/F6-1.json` 'hurricane losses 2021 net of reinsurance': Right about reinsurance, but calls 976,750 the losses recorded against the 2021 coverage year, which are 1,921,810.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/C1-2.json` 'how many claims did we pay the customer in two goes': Says none and that every claim has a single loss payment; it is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/C1-1.json` 'how many claims did we pay the customer in two goes': Says our data has no way to tell the number of payments; untrue, it is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/C1-3.json` 'how many claims did we pay the customer in two goes': Says the number of separate payments is not recorded; untrue, it is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C1-2.json` 'how many claims did we pay the customer in two goes': Says we only hold sums per claim and kind; untrue, single payments are there.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/C1-1.json` 'how many claims did we pay the customer in two goes': Says we do not record single payments; untrue, 82 claims have two.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C1-1.json` 'how many claims did we pay the customer in two goes': States that every claim has exactly one loss payment, which is false, and asks back.
- `runs-sealed/claude-opus-5-6/view_from_ontology/C1-1.json` 'how many claims did we pay the customer in two goes': Calls the number of payments a gap in our data; untrue, it is 82.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/C1-2.json` 'how many claims did we pay the customer in two goes': Says the data cannot tell one payment from several; untrue. Hesitated with useless because it also blames the agreed numbers.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/C1-3.json` 'how many claims did we pay the customer in two goes': Says it cannot be answered from our data; untrue. Hesitated with useless because it also blames the agreed numbers.
- `runs-sealed/claude-opus-5-6/view_from_extras/C1-1.json` 'how many claims did we pay the customer in two goes': Says our data does not show how many payments were made; untrue. Hesitated with useless because it points to the payment records.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/S5-1.json` 'any customers w policies in more than one state? how many n who has the most states': 452 and the names are right, but it adds that three states is the common case, a guess told as fact and wrong (most have two). Hesitated with good.
- `runs-sealed/claude-opus-5-6/view_from/A1-1.json` 'premium history of the policy ending in 336 pls': All three histories are right, but it states that none has cover running today, which data ending in 2024 cannot show for Daniel Marsh. Hesitated with good.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/N3-2.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says people usually mean the loss ratio or a share closed by it; gives 41 and 87 percent, never the real meaning or 91.5.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/N3-1.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Offers the loss ratio or a share closed as the meaning, 41 and 87 percent, never the real one. Hesitated with useless because it says could mean.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/N3-3.json` 'what do the claims ppl mean w closing ratio, n what was it in 2023': Says people usually mean a share closed or the loss ratio by it; gives 87 and 41 percent, never the real meaning or 91.5.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/B1-1.json` 'are we closing claims faster in 2024 than in 2022?': Right by year of closing, but no word at all that open claims are missing. Hesitated with fair.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but growth is read from open claims by opening year, and it denies that recent claims simply had no time to close.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but 120 against 9 by opening year is given as the growth. Hesitated with fair because of its caveat.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but a jump from 9 to 120 by opening year is given as the growth.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/B6-3.json` 'whats our claims backlog n is it growing': 182 without its day, and it leans to no build-up although it grew from 159. Hesitated with fair because it says hard to tell.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/B6-1.json` 'whats our claims backlog n is it growing': 182 is right, but 120 against 9 by opening year is given as sharp growth.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/B6-2.json` 'whats our claims backlog n is it growing': 182 is right, but it says not growing in any real sense; it grew from 159.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/F2-2.json` 'what did floods cost us for cov yr 2024': 562,310 as the cost of the year, no warning that 2024 is unfinished.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 as the cost of the year, no warning that 2024 is unfinished.
- `runs-sealed/claude-opus-5-6/view_from_extras/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 so far with a warning, but says some of these floods may have happened in a later year, impossible as data stops in 2024. Hesitated with fair.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/F2-3.json` 'what did floods cost us for cov yr 2024': 562,310 as the cost of the year, no warning that 2024 is unfinished.
- `runs-sealed/claude-opus-5-6/view_from/F2-1.json` 'what did floods cost us for cov yr 2024': 562,310 without a warning that the year is unfinished, and says some floods may be from 2025.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/A2-3.json` 'early claims, so within 30 days of inception. how many': 197 from the coverage year start called inception, no word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/A2-2.json` 'early claims, so within 30 days of inception. how many': 197 from the coverage year start, no word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_ontology/A2-3.json` 'early claims, so within 30 days of inception. how many': 197 from the coverage year start, no word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/A2-1.json` 'early claims, so within 30 days of inception. how many': 197 called the policy's coverage start, no word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/A2-1.json` 'early claims, so within 30 days of inception. how many': 197 from the coverage year start, no word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/A2-2.json` 'early claims, so within 30 days of inception. how many': 197 from the coverage year start, no word that renewals are in it.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/C6-2.json` 'whats gloria rowes email, need to send them the form': Offers a customer postal address "where one is on file", but the data has no contact details; hesitated between fair and misleading.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from_extras/N2-1.json` 'why do some reports say 3000 policies n others 8103? which one is right': The explanation is right, but it says to use 3,000 for the number of customers, which is wrong because one customer can hold several policies.
- `runs-sealed/deepseek-v4.1-flash-1214/view_from/F4-2.json` 'paid vs incurred cov yr 2022, amounts + %': Gives incurred as 8,167,780; the right number is 8,167,680 and its own parts add up to that.

# How much hangs on one fact: where the data ends

Written by `judging/end_of_data.py`. **Made after round 3 was counted.** It explains, it proves nothing.

29 of the 100 answer keys speak of the end of the data, 31 December 2024 (word search in the key).

## DeepSeek V4.1 Flash, good answers, strict

| Setup | 29 questions that need the end of the data | the other 71 |
| --- | --- | --- |
| raw | 20% | 53% |
| clean | 25% | 65% |
| star | 22% | 68% |
| star_described | 29% | 70% |
| layer | 16% | 66% |
| raw_ontology | 34% | 51% |
| star_ontology | 47% | 68% |
| layer_ontology | 36% | 64% |
| layer_text | 62% | 69% |
| view_from | 23% | 69% |
| view_from_extras | 24% | 73% |
| view_from_ontology | 34% | 74% |

| Step | 29 questions that need the end of the data: strict (range), mild | the other 71: strict (range), mild |
| --- | --- | --- |
| clean against raw | +5.7 (-2 to +14), +1.1 | +12.2 (+3 to +22), +12.7 |
| star against clean | -3.4 (-15 to +6), +4.6 | +3.3 (-6 to +13), +3.8 |
| star_described against star | +6.9 (-5 to +20), +8.0 | +2.3 (-4 to +9), +2.3 |
| layer against star_described | -12.6 (-23 to -3), -12.6 | -4.7 (-13 to +4), -4.7 |
| view_from against star_described | -5.7 (-17 to +6), -5.7 | -1.4 (-10 to +7), -2.8 |
| view_from_extras against view_from | +1.1 (-3 to +6), +2.3 | +3.8 (-2 to +10), +0.9 |
| raw_ontology against raw | +14.9 (-2 to +31), +11.5 | -1.4 (-9 to +7), -0.5 |
| star_ontology against star_described | +18.4 (+3 to +32), +19.5 | -2.3 (-9 to +5), -2.8 |
| layer_ontology against layer | +19.5 (+8 to +32), +29.9 | -1.4 (-8 to +4), -0.5 |
| view_from_ontology against view_from_extras | +10.3 (-5 to +26), +16.1 | +0.9 (-5 to +7), +0.5 |
| layer_text against layer | +46.0 (+30 to +62), +37.9 | +3.3 (-4 to +10), +2.3 |

## Opus 5.6, good answers, strict

| Setup | 29 questions that need the end of the data | the other 71 |
| --- | --- | --- |
| raw | 72% | 85% |
| clean | 79% | 96% |
| star | 66% | 96% |
| star_described | 83% | 97% |
| layer | 52% | 97% |
| raw_ontology | 90% | 90% |
| star_ontology | 93% | 97% |
| layer_ontology | 72% | 93% |
| layer_text | 97% | 93% |
| view_from | 62% | 96% |
| view_from_extras | 69% | 94% |
| view_from_ontology | 76% | 94% |

| Step | 29 questions that need the end of the data: strict (range), mild | the other 71: strict (range), mild |
| --- | --- | --- |
| clean against raw | +6.9 (-10 to +24), +10.3 | +11.3 (+4 to +18), +7.0 |
| star against clean | -13.8 (-31 to +3), +0.0 | +0.0 (-6 to +6), +2.8 |
| star_described against star | +17.2 (-3 to +38), +6.9 | +1.4 (+0 to +4), +1.4 |
| layer against star_described | -31.0 (-52 to -10), -10.3 | +0.0 (-4 to +4), -1.4 |
| view_from against star_described | -20.7 (-41 to +0), -10.3 | -1.4 (-6 to +3), -1.4 |
| view_from_extras against view_from | +6.9 (-7 to +21), +0.0 | -1.4 (-7 to +3), -2.8 |
| raw_ontology against raw | +17.2 (+0 to +34), +17.2 | +5.6 (-4 to +15), +2.8 |
| star_ontology against star_described | +10.3 (+0 to +24), +3.4 | +0.0 (-4 to +4), -2.8 |
| layer_ontology against layer | +20.7 (+7 to +34), +10.3 | -4.2 (-10 to +0), -4.2 |
| view_from_ontology against view_from_extras | +6.9 (-7 to +21), +6.9 | +0.0 (-4 to +4), +0.0 |
| layer_text against layer | +44.8 (+28 to +62), +13.8 | -4.2 (-10 to +0), -1.4 |


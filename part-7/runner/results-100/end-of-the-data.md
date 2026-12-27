# How much hangs on one fact: where the data ends

Written by `judging/end_of_data.py`. **Made after round 3 was counted.** It explains, it proves nothing.

29 of the 100 answer keys speak of the end of the data, 31 December 2024 (word search in the key).

## DeepSeek V4.1 Flash, good answers, strict

| Setup | 29 questions that need the end of the data | the other 71 |
| --- | --- | --- |
| raw | 15% | 56% |
| clean | 24% | 68% |
| star | 17% | 67% |
| star_described | 25% | 73% |
| layer | 16% | 68% |
| raw_ontology | 28% | 51% |
| star_ontology | 47% | 77% |
| layer_ontology | 32% | 72% |
| layer_text | 64% | 75% |
| view_from | 14% | 65% |
| view_from_extras | 39% | 72% |
| view_from_ontology | 45% | 72% |

| Step | 29 questions that need the end of the data: strict (range), mild | the other 71: strict (range), mild |
| --- | --- | --- |
| clean against raw | +9.2 (-2 to +21), +8.0 | +11.7 (+4 to +20), +17.8 |
| star against clean | -6.9 (-18 to +5), -8.0 | -0.5 (-9 to +8), -2.3 |
| star_described against star | +8.0 (-3 to +18), +14.9 | +5.6 (-0 to +11), +6.1 |
| layer against star_described | -9.2 (-20 to +1), -3.4 | -5.2 (-13 to +2), -6.1 |
| view_from against star_described | -11.5 (-25 to +1), -19.5 | -7.5 (-15 to +0), -7.0 |
| view_from_extras against view_from | +25.3 (+11 to +39), +25.3 | +7.0 (+1 to +13), +4.7 |
| raw_ontology against raw | +12.6 (-1 to +26), +18.4 | -5.2 (-14 to +4), -0.5 |
| star_ontology against star_described | +21.8 (+9 to +36), +21.8 | +4.7 (-3 to +12), +1.4 |
| layer_ontology against layer | +16.1 (+3 to +28), +14.9 | +4.2 (-1 to +10), +3.8 |
| view_from_ontology against view_from_extras | +5.7 (-8 to +20), +11.5 | -0.5 (-6 to +5), -0.5 |
| layer_text against layer | +48.3 (+31 to +64), +32.2 | +7.5 (+1 to +14), +4.7 |

## Opus 5.6, good answers, strict

| Setup | 29 questions that need the end of the data | the other 71 |
| --- | --- | --- |
| raw | 76% | 82% |
| clean | 79% | 92% |
| star | 76% | 94% |
| star_described | 83% | 96% |
| layer | 48% | 96% |
| raw_ontology | 90% | 94% |
| star_ontology | 97% | 97% |
| layer_ontology | 69% | 94% |
| layer_text | 97% | 94% |
| view_from | 66% | 94% |
| view_from_extras | 93% | 93% |
| view_from_ontology | 90% | 94% |

| Step | 29 questions that need the end of the data: strict (range), mild | the other 71: strict (range), mild |
| --- | --- | --- |
| clean against raw | +3.4 (-10 to +17), +6.9 | +9.9 (+1 to +18), +8.5 |
| star against clean | -3.4 (-28 to +17), +0.0 | +2.8 (-4 to +10), +0.0 |
| star_described against star | +6.9 (-10 to +28), +10.3 | +1.4 (-3 to +6), +4.2 |
| layer against star_described | -34.5 (-55 to -14), -13.8 | +0.0 (-6 to +6), -2.8 |
| view_from against star_described | -17.2 (-38 to +3), -13.8 | -1.4 (-7 to +4), -2.8 |
| view_from_extras against view_from | +27.6 (+14 to +45), +10.3 | -1.4 (-7 to +4), -1.4 |
| raw_ontology against raw | +13.8 (-3 to +31), +10.3 | +12.7 (+3 to +23), +7.0 |
| star_ontology against star_described | +13.8 (+3 to +28), +0.0 | +1.4 (-3 to +7), -1.4 |
| layer_ontology against layer | +20.7 (+7 to +34), +10.3 | -1.4 (-4 to +0), -1.4 |
| view_from_ontology against view_from_extras | -3.4 (-10 to +0), +0.0 | +1.4 (-3 to +7), +0.0 |
| layer_text against layer | +48.3 (+28 to +69), +10.3 | -1.4 (-7 to +3), -1.4 |


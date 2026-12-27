# Three checks side by side

Written by `judging/compare.py` from 4,800 answers.

- Judge A and judge B: the same on good or not good for 89.2 percent of all answers, the same verdict for 84.9 percent (kappa 0.71). They differ on 520 answers, all in `a-and-b-differ.csv`.
- Program C can check 31 of 100 questions. It confirms 1168 of 1488 answers there. Judge A called 1034 of the confirmed ones good.

## Is a judge kind to its own kind?

| Answers of | answers | good by A (Opus) | good by B (DeepSeek) | A minus B, strict | A minus B, mild | same on good or not good | kappa |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 3600 | 56.5% | 58.6% | **-2.2** | -2.1 | 88.5% | 0.76 |
| Opus 5.6 | 1200 | 88.3% | 84.2% | **+4.2** | +5.0 | 91.2% | 0.63 |

If A were kind to Opus, A minus B would be larger for the answers of Opus than for those of DeepSeek. If B were kind to DeepSeek, it would be smaller for the answers of DeepSeek.

## DeepSeek against Opus, 100 questions

DeepSeek / Opus, and in brackets Opus minus DeepSeek in points.

| Setup | A strict | A mild | B strict | B mild | C confirmed |
| --- | --- | --- | --- | --- | --- |
| raw | 40% / 82% (+41.7) | 52% / 88% (+36.3) | 44% / 73% (+29.3) | 55% / 78% (+23.3) | 65% / 90% (+25.8) |
| clean | 55% / 89% (+33.7) | 70% / 91% (+21.0) | 57% / 78% (+20.7) | 68% / 78% (+9.7) | 74% / 84% (+9.7) |
| star | 52% / 84% (+31.7) | 63% / 90% (+27.3) | 54% / 78% (+24.0) | 64% / 82% (+18.0) | 73% / 87% (+14.0) |
| star_described | 55% / 95% (+40.0) | 71% / 98% (+26.7) | 55% / 84% (+28.7) | 68% / 89% (+20.7) | 85% / 77% (-7.5) |
| layer | 52% / 85% (+33.0) | 68% / 93% (+24.7) | 54% / 85% (+31.0) | 71% / 94% (+23.3) | 74% / 87% (+12.9) |
| raw_ontology | 49% / 92% (+43.3) | 62% / 94% (+32.3) | 51% / 85% (+34.3) | 66% / 90% (+24.3) | 59% / 90% (+31.2) |
| star_ontology | 65% / 95% (+29.7) | 77% / 98% (+21.0) | 71% / 92% (+21.0) | 81% / 95% (+14.3) | 85% / 90% (+5.4) |
| layer_ontology | 61% / 84% (+23.0) | 79% / 92% (+12.7) | 62% / 85% (+23.0) | 80% / 89% (+9.0) | 72% / 87% (+15.1) |
| layer_text | 70% / 95% (+24.7) | 81% / 97% (+16.3) | 70% / 95% (+24.7) | 84% / 96% (+12.3) | 80% / 90% (+10.8) |
| view_from | 58% / 88% (+29.7) | 73% / 94% (+20.7) | 62% / 83% (+20.7) | 76% / 89% (+13.3) | 83% / 90% (+7.5) |
| view_from_extras | 57% / 83% (+25.7) | 68% / 91% (+23.0) | 59% / 87% (+27.7) | 74% / 91% (+17.0) | 81% / 90% (+9.7) |
| view_from_ontology | 62% / 88% (+26.3) | 75% / 95% (+19.7) | 64% / 85% (+21.3) | 78% / 90% (+11.7) | 73% / 94% (+20.4) |
| **all twelve** | +31.9 (+26 to +37) | +23.5 (+19 to +28) | +25.5 (+21 to +31) | +16.4 (+12 to +21) | +12.9 (+8 to +19) |

- Over all twelve setups the checks point the same way.
- Setups where two checks contradict each other by more than five points each: star_described.
- **So sentences about the two AIs are NOT allowed.**

## DeepSeek against Opus, only the questions that program C can check, 31 questions

DeepSeek / Opus, and in brackets Opus minus DeepSeek in points.

| Setup | A strict | A mild | B strict | B mild | C confirmed |
| --- | --- | --- | --- | --- | --- |
| raw | 66% / 94% (+28.0) | 73% / 97% (+23.7) | 62% / 81% (+18.3) | 71% / 81% (+9.7) | 65% / 90% (+25.8) |
| clean | 77% / 97% (+19.4) | 88% / 100% (+11.8) | 75% / 81% (+5.4) | 84% / 81% (-3.2) | 74% / 84% (+9.7) |
| star | 78% / 94% (+15.1) | 88% / 100% (+11.8) | 72% / 84% (+11.8) | 81% / 87% (+6.5) | 73% / 87% (+14.0) |
| star_described | 85% / 97% (+11.8) | 97% / 100% (+3.2) | 80% / 87% (+7.5) | 90% / 94% (+3.2) | 85% / 77% (-7.5) |
| layer | 69% / 81% (+11.8) | 81% / 94% (+12.9) | 73% / 87% (+14.0) | 83% / 94% (+10.8) | 74% / 87% (+12.9) |
| raw_ontology | 57% / 97% (+39.8) | 67% / 97% (+30.1) | 60% / 90% (+30.1) | 68% / 90% (+22.6) | 59% / 90% (+31.2) |
| star_ontology | 81% / 97% (+16.1) | 91% / 100% (+8.6) | 88% / 94% (+5.4) | 97% / 94% (-3.2) | 85% / 90% (+5.4) |
| layer_ontology | 68% / 77% (+9.7) | 78% / 87% (+8.6) | 76% / 84% (+7.5) | 87% / 87% (+0.0) | 72% / 87% (+15.1) |
| layer_text | 77% / 97% (+19.4) | 88% / 97% (+8.6) | 84% / 97% (+12.9) | 91% / 97% (+5.4) | 80% / 90% (+10.8) |
| view_from | 73% / 87% (+14.0) | 83% / 94% (+10.8) | 80% / 87% (+7.5) | 88% / 90% (+2.2) | 83% / 90% (+7.5) |
| view_from_extras | 72% / 81% (+8.6) | 82% / 90% (+8.6) | 74% / 87% (+12.9) | 84% / 90% (+6.5) | 81% / 90% (+9.7) |
| view_from_ontology | 70% / 84% (+14.0) | 81% / 97% (+16.1) | 74% / 84% (+9.7) | 82% / 90% (+8.6) | 73% / 94% (+20.4) |
| **all twelve** | +17.3 (+11 to +24) | +12.9 (+8 to +18) | +11.9 (+7 to +17) | +5.7 (+1 to +10) | +12.9 (+8 to +19) |

- Over all twelve setups the checks point the same way.
- Setups where two checks contradict each other by more than five points each: star_described.
- **So sentences about the two AIs are NOT allowed.**

## The second bet: cheap AI with data work against the expensive AI on raw data

| DeepSeek with |  | good, DeepSeek / Opus on raw | A strict | A mild | B strict | B mild | C confirmed | ahead (A strict) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text | the best of DeepSeek in round 3 | 70.3% / 82.0% | -11.7 (-23 to -1) | -7.3 (-17 to +2) | -2.7 (-14 to +8) | +5.7 (-5 to +16) | -10.8 (-26 to +4) | the expensive AI |
| layer_text | the best of rounds 1 and 2 | 70.3% / 82.0% | -11.7 (-23 to -1) | -7.3 (-17 to +2) | -2.7 (-14 to +8) | +5.7 (-5 to +16) | -10.8 (-26 to +4) | the expensive AI |
| layer_ontology | the best with an ontology in rounds 1 and 2 | 61.0% / 82.0% | -21.0 (-32 to -10) | -8.7 (-18 to +0) | -11.0 (-22 to +0) | +2.0 (-8 to +12) | -18.3 (-34 to -1) | the expensive AI |

## DeepSeek V4.1 Flash: the single steps

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| clean against raw | +15.0 (+9 to +21) | +18.3 (+12 to +25) | +13.7 / +13.7 | +15.9 / +17.5 | +14.4 / +19.0 | proven, better |  | +13.2 / +17.0 |
| star against clean | -3.0 (-9 to +3) | -7.3 (-13 to -1) | -3.3 / -4.3 | -5.6 / -6.3 | -1.1 / -8.0 | a draw | five points or less in one count; range of judge A holds zero | -2.2 / -8.2 |
| star_described against star | +2.7 (-2 to +8) | +8.7 (+3 to +14) | +1.3 / +4.3 | +5.6 / +9.5 | +0.6 / +8.0 | a draw | five points or less in one count; range of judge A holds zero | +3.7 / +10.4 |
| layer against star_described | -3.0 (-10 to +3) | -3.0 (-10 to +4) | -1.3 / +2.3 | -3.2 / -4.8 | -2.9 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | -3.6 / -4.0 |
| view_from against star_described | +3.3 (-3 to +10) | +2.0 (-5 to +9) | +7.0 / +7.3 | +6.3 / +0.0 | +1.1 / +3.4 | a draw | five points or less in one count; range of judge A holds zero | +2.2 / +1.4 |
| view_from_extras against view_from | -1.0 (-7 to +5) | -5.3 (-11 to +0) | -3.0 / -1.7 | -5.6 / -6.3 | +2.3 / -4.6 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | -1.7 / -6.0 |
| raw_ontology against raw | +8.3 (+1 to +16) | +10.0 (+2 to +18) | +7.0 / +11.0 | +5.6 / +10.3 | +10.3 / +9.8 | proven, better |  | +11.4 / +12.5 |
| star_ontology against star_described | +10.3 (+3 to +18) | +5.7 (-1 to +13) | +15.7 / +12.3 | +6.3 / +2.4 | +13.2 / +8.0 | points that way, not proven | range of judge A holds zero | +9.2 / +5.3 |
| layer_ontology against layer | +9.0 (+3 to +16) | +11.0 (+5 to +18) | +8.0 / +9.3 | +10.3 / +11.1 | +8.0 / +10.9 | proven, better |  | +8.2 / +10.6 |
| view_from_ontology against view_from_extras | +4.3 (-2 to +11) | +7.3 (+1 to +14) | +4.3 / +4.3 | +0.8 / +3.2 | +6.9 / +10.3 | a draw | five points or less in one count; range of judge A holds zero | +3.9 / +7.7 |

## DeepSeek V4.1 Flash: beside them

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text against layer | +18.3 (+11 to +26) | +12.3 (+5 to +20) | +16.3 / +13.0 | +20.6 / +15.9 | +16.7 / +9.8 | proven, better |  | +17.3 / +12.4 |
| layer_ontology against layer_text | -9.3 (-16 to -3) | -1.3 (-8 to +5) | -8.3 / -3.7 | -10.3 / -4.8 | -8.6 / +1.1 | points that way, not proven | five points or less in one count; range of judge A holds zero; known and unseen differ | -9.9 / -2.7 |
| star against raw | +12.0 (+4 to +20) | +11.0 (+3 to +19) | +10.3 / +9.3 | +10.3 / +11.1 | +13.2 / +10.9 | points that way, not proven | without the hinting replies: range of judge A holds zero | +11.1 / +9.0 |
| star_described against clean | -0.3 (-6 to +5) | +1.3 (-5 to +7) | -2.0 / +0.0 | -0.0 / +3.2 | -0.6 / -0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.5 / +1.0, a draw |
| layer against star | -0.3 (-7 to +6) | +5.7 (-2 to +13) | -0.0 / +6.7 | +2.4 / +4.8 | -2.3 / +6.3 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -0.2 / +5.8 |
| star_ontology against layer | +13.3 (+6 to +21) | +8.7 (+2 to +16) | +17.0 / +10.0 | +9.5 / +7.1 | +16.1 / +9.8 | proven, better |  | +12.0 / +8.8 |
| layer_ontology against star_ontology | -4.3 (-10 to +2) | +2.3 (-4 to +8) | -9.0 / -0.7 | +0.8 / +4.0 | -8.0 / +1.1 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | -3.7 / +1.8 |
| raw_ontology against star_described | -6.3 (-14 to +2) | -9.7 (-18 to -1) | -4.7 / -2.7 | -10.3 / -10.3 | -3.4 / -9.2 | points that way, not proven | range of judge A holds zero | -3.3 / -6.6, a draw |
| view_from against layer | +6.3 (+1 to +12) | +5.0 (-1 to +11) | +8.3 / +5.0 | +9.5 / +4.8 | +4.0 / +5.2 | points that way, not proven | five points or less in one count; range of judge A holds zero | +6.5 / +5.6 |
| view_from_ontology against layer_ontology | +0.7 (-6 to +7) | -4.0 (-10 to +3) | +1.7 / -1.7 | -5.6 / -9.5 | +5.2 / -0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.0 / -2.8 |

## Opus 5.6: the single steps

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| clean against raw | +7.0 (+0 to +14) | +3.0 (-5 to +11) | +5.0 / +0.0 | +9.5 / +7.1 | +5.2 / +0.0 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +7.0 / +3.5 |
| star against clean | -5.0 (-13 to +3) | -1.0 (-8 to +6) | +0.0 / +4.0 | -2.4 / +0.0 | -6.9 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -5.4 / -1.1, points that way, not proven |
| star_described against star | +11.0 (+5 to +17) | +8.0 (+3 to +14) | +6.0 / +7.0 | +7.1 / +7.1 | +13.8 / +8.6 | proven, better |  | +10.2 / +7.1 |
| layer against star_described | -10.0 (-17 to -3) | -5.0 (-11 to +1) | +1.0 / +5.0 | -7.1 / -4.8 | -12.1 / -5.2 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction | -9.3 / -4.1 |
| view_from against star_described | -7.0 (-14 to -1) | -4.0 (-10 to +1) | -1.0 / +0.0 | -7.1 / -4.8 | -6.9 / -3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction | -7.3 / -4.2 |
| view_from_extras against view_from | -5.0 (-10 to -1) | -3.0 (-8 to +1) | +4.0 / +2.0 | -2.4 / -2.4 | -6.9 / -3.4 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | -3.2 / -1.1 |
| raw_ontology against raw | +10.0 (+2 to +18) | +6.0 (-2 to +14) | +12.0 / +12.0 | +16.7 / +11.9 | +5.2 / +1.7 | points that way, not proven | range of judge A holds zero | +10.5 / +7.0 |
| star_ontology against star_described | +0.0 (-4 to +4) | +0.0 (-4 to +4) | +8.0 / +6.0 | +2.4 / +0.0 | -1.7 / +0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.0 / +0.0 |
| layer_ontology against layer | -1.0 (-6 to +4) | -1.0 (-6 to +3) | +0.0 / -5.0 | -2.4 / +0.0 | +0.0 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.0 / -1.0, a draw |
| view_from_ontology against view_from_extras | +5.0 (-1 to +12) | +4.0 (-2 to +10) | -2.0 / -1.0 | +7.1 / +7.1 | +3.4 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | +4.2 / +3.1 |

## Opus 5.6: beside them

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text against layer | +10.0 (+3 to +18) | +4.0 (-1 to +10) | +10.0 / +2.0 | +11.9 / +4.8 | +8.6 / +3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero | +10.3 / +4.1 |
| layer_ontology against layer_text | -11.0 (-19 to -4) | -5.0 (-10 to +0) | -10.0 / -7.0 | -14.3 / -4.8 | -8.6 / -5.2 | points that way, not proven | five points or less in one count; range of judge A holds zero | -10.3 / -5.2 |
| star against raw | +2.0 (-7 to +11) | +2.0 (-6 to +10) | +5.0 / +4.0 | +7.1 / +7.1 | -1.7 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +2.2 / +2.2 |
| star_described against clean | +6.0 (+0 to +13) | +7.0 (+1 to +14) | +6.0 / +11.0 | +4.8 / +7.1 | +6.9 / +6.9 | points that way, not proven | range of judge A holds zero | +5.3 / +6.4 |
| layer against star | +1.0 (-7 to +9) | +3.0 (-4 to +10) | +7.0 / +12.0 | +0.0 / +2.4 | +1.7 / +3.4 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +1.0 / +3.1 |
| star_ontology against layer | +10.0 (+3 to +17) | +5.0 (+0 to +10) | +7.0 / +1.0 | +9.5 / +4.8 | +10.3 / +5.2 | points that way, not proven | five points or less in one count; range of judge A holds zero | +9.4 / +4.2 |
| layer_ontology against star_ontology | -11.0 (-18 to -5) | -6.0 (-11 to -2) | -7.0 / -6.0 | -11.9 / -4.8 | -10.3 / -6.9 | proven, worse |  | -9.3 / -5.2 |
| raw_ontology against star_described | -3.0 (-9 to +3) | -4.0 (-10 to +1) | +1.0 / +1.0 | +2.4 / -2.4 | -6.9 / -5.2 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -2.1 / -2.1 |
| view_from against layer | +3.0 (+0 to +7) | +1.0 (-2 to +5) | -2.0 / -5.0 | +0.0 / +0.0 | +5.2 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +3.2 / +1.1 |
| view_from_ontology against layer_ontology | +4.0 (+0 to +9) | +3.0 (-1 to +7) | +0.0 / +1.0 | +7.1 / +4.8 | +1.7 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | +3.1 / +2.1 |


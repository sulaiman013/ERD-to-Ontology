# Three checks side by side

Written by `judging/compare.py` from 4,800 answers.

- Judge A and judge B: the same on good or not good for 89.5 percent of all answers, the same verdict for 85.1 percent (kappa 0.71). They differ on 503 answers, all in `a-and-b-differ.csv`.
- Program C can check 31 of 100 questions. It confirms 1160 of 1488 answers there. Judge A called 1021 of the confirmed ones good.

## Is a judge kind to its own kind?

| Answers of | answers | good by A (Opus) | good by B (DeepSeek) | A minus B, strict | A minus B, mild | same on good or not good | kappa |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 3600 | 55.7% | 59.2% | **-3.5** | -0.9 | 88.7% | 0.77 |
| Opus 5.6 | 1200 | 88.8% | 85.4% | **+3.3** | +4.1 | 92.0% | 0.65 |

If A were kind to Opus, A minus B would be larger for the answers of Opus than for those of DeepSeek. If B were kind to DeepSeek, it would be smaller for the answers of DeepSeek.

## DeepSeek against Opus, 100 questions

DeepSeek / Opus, and in brackets Opus minus DeepSeek in points.

| Setup | A strict | A mild | B strict | B mild | C confirmed |
| --- | --- | --- | --- | --- | --- |
| raw | 43% / 81% (+38.0) | 57% / 85% (+28.0) | 48% / 77% (+29.3) | 57% / 79% (+21.7) | 70% / 87% (+17.2) |
| clean | 53% / 91% (+37.7) | 66% / 93% (+26.7) | 57% / 83% (+26.3) | 65% / 86% (+21.3) | 75% / 84% (+8.6) |
| star | 55% / 87% (+32.3) | 70% / 95% (+24.7) | 58% / 80% (+22.3) | 67% / 84% (+17.3) | 78% / 84% (+5.4) |
| star_described | 58% / 93% (+34.7) | 74% / 98% (+23.7) | 58% / 82% (+23.7) | 70% / 88% (+18.3) | 83% / 81% (-2.2) |
| layer | 51% / 84% (+32.7) | 67% / 94% (+26.7) | 54% / 84% (+30.0) | 69% / 92% (+23.0) | 72% / 90% (+18.3) |
| raw_ontology | 46% / 90% (+43.7) | 60% / 92% (+32.0) | 49% / 88% (+39.3) | 63% / 92% (+28.7) | 60% / 87% (+26.9) |
| star_ontology | 62% / 96% (+34.0) | 78% / 97% (+19.0) | 66% / 94% (+27.7) | 80% / 96% (+16.3) | 81% / 84% (+3.2) |
| layer_ontology | 56% / 87% (+31.0) | 76% / 94% (+18.3) | 60% / 84% (+23.7) | 78% / 90% (+11.7) | 68% / 87% (+19.4) |
| layer_text | 67% / 94% (+27.0) | 80% / 97% (+17.0) | 72% / 92% (+19.7) | 85% / 94% (+8.7) | 80% / 87% (+7.5) |
| view_from | 56% / 86% (+30.3) | 71% / 94% (+23.3) | 59% / 88% (+28.7) | 73% / 91% (+18.0) | 76% / 94% (+17.2) |
| view_from_extras | 59% / 87% (+28.3) | 72% / 92% (+20.0) | 63% / 87% (+24.3) | 75% / 93% (+17.7) | 78% / 90% (+11.8) |
| view_from_ontology | 62% / 89% (+26.7) | 77% / 94% (+17.0) | 66% / 86% (+19.7) | 78% / 91% (+13.3) | 78% / 87% (+8.6) |
| **all twelve** | +33.0 (+28 to +39) | +23.0 (+18 to +28) | +26.2 (+21 to +31) | +18.0 (+14 to +22) | +11.8 (+5 to +19) |

- Over all twelve setups the checks point the same way.
- Setups where two checks contradict each other by more than five points each: none.
- **So sentences about the two AIs are allowed.**

## DeepSeek against Opus, only the questions that program C can check, 31 questions

DeepSeek / Opus, and in brackets Opus minus DeepSeek in points.

| Setup | A strict | A mild | B strict | B mild | C confirmed |
| --- | --- | --- | --- | --- | --- |
| raw | 68% / 90% (+22.6) | 75% / 90% (+15.1) | 68% / 97% (+29.0) | 73% / 97% (+23.7) | 70% / 87% (+17.2) |
| clean | 77% / 100% (+22.6) | 84% / 100% (+16.1) | 76% / 94% (+17.2) | 82% / 94% (+11.8) | 75% / 84% (+8.6) |
| star | 77% / 94% (+16.1) | 89% / 100% (+10.8) | 78% / 87% (+8.6) | 86% / 90% (+4.3) | 78% / 84% (+5.4) |
| star_described | 85% / 97% (+11.8) | 94% / 100% (+6.5) | 81% / 84% (+3.2) | 89% / 90% (+1.1) | 83% / 81% (-2.2) |
| layer | 63% / 84% (+20.4) | 77% / 97% (+19.4) | 72% / 94% (+21.5) | 83% / 94% (+10.8) | 72% / 90% (+18.3) |
| raw_ontology | 59% / 90% (+31.2) | 67% / 90% (+23.7) | 59% / 84% (+24.7) | 69% / 84% (+15.1) | 60% / 87% (+26.9) |
| star_ontology | 74% / 97% (+22.6) | 85% / 100% (+15.1) | 81% / 90% (+9.7) | 90% / 94% (+3.2) | 81% / 84% (+3.2) |
| layer_ontology | 68% / 84% (+16.1) | 83% / 94% (+10.8) | 80% / 77% (-2.2) | 89% / 87% (-2.2) | 68% / 87% (+19.4) |
| layer_text | 74% / 97% (+22.6) | 83% / 97% (+14.0) | 82% / 94% (+11.8) | 87% / 94% (+6.5) | 80% / 87% (+7.5) |
| view_from | 72% / 84% (+11.8) | 84% / 97% (+12.9) | 76% / 94% (+17.2) | 86% / 94% (+7.5) | 76% / 94% (+17.2) |
| view_from_extras | 75% / 87% (+11.8) | 87% / 94% (+6.5) | 82% / 90% (+8.6) | 90% / 94% (+3.2) | 78% / 90% (+11.8) |
| view_from_ontology | 68% / 87% (+19.4) | 81% / 94% (+12.9) | 74% / 84% (+9.7) | 85% / 87% (+2.2) | 78% / 87% (+8.6) |
| **all twelve** | +19.1 (+11 to +27) | +13.6 (+7 to +21) | +13.3 (+8 to +19) | +7.3 (+1 to +13) | +11.8 (+5 to +19) |

- Over all twelve setups the checks point the same way.
- Setups where two checks contradict each other by more than five points each: none.
- **So sentences about the two AIs are allowed.**

## The second bet: cheap AI with data work against the expensive AI on raw data

| DeepSeek with |  | good, DeepSeek / Opus on raw | A strict | A mild | B strict | B mild | C confirmed | ahead (A strict) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text | the best of DeepSeek in round 3 | 67.0% / 81.0% | -14.0 (-24 to -4) | -5.0 (-14 to +4) | -4.7 (-16 to +7) | +6.3 (-4 to +17) | -7.5 (-25 to +10) | the expensive AI |
| layer_text | the best of rounds 1 and 2 | 67.0% / 81.0% | -14.0 (-24 to -4) | -5.0 (-14 to +4) | -4.7 (-16 to +7) | +6.3 (-4 to +17) | -7.5 (-25 to +10) | the expensive AI |
| layer_ontology | the best with an ontology in rounds 1 and 2 | 56.0% / 81.0% | -25.0 (-36 to -14) | -9.3 (-19 to +0) | -16.7 (-28 to -5) | -0.7 (-10 to +9) | -19.4 (-39 to +0) | the expensive AI |

## DeepSeek V4.1 Flash: the single steps

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| clean against raw | +10.3 (+3 to +17) | +9.3 (+2 to +16) | +9.0 / +7.3 | +1.6 / +3.2 | +16.7 / +13.8 | points that way, not proven | without the hinting replies: five points or less in one count; range of judge A holds zero; known and unseen differ | +4.8 / +3.5, a draw |
| star against clean | +1.3 (-6 to +9) | +4.0 (-3 to +11) | +1.0 / +2.0 | +6.3 / +7.1 | -2.3 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +0.5 / +5.0 |
| star_described against star | +3.7 (-2 to +10) | +4.0 (-2 to +10) | +0.7 / +3.0 | +3.2 / +5.6 | +4.0 / +2.9 | a draw | five points or less in one count; range of judge A holds zero | +5.2 / +4.1, points that way, not proven |
| layer against star_described | -7.0 (-14 to -0) | -7.0 (-14 to -1) | -4.3 / -0.7 | -7.1 / -8.7 | -6.9 / -5.7 | proven, worse |  | -8.2 / -7.9 |
| view_from against star_described | -2.7 (-10 to +4) | -3.7 (-10 to +3) | +1.0 / +3.3 | -2.4 / -4.8 | -2.9 / -2.9 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | -4.3 / -4.4 |
| view_from_extras against view_from | +3.0 (-2 to +8) | +1.3 (-4 to +6) | +3.3 / +2.3 | +2.4 / +1.6 | +3.4 / +1.1 | a draw | five points or less in one count; range of judge A holds zero | +4.7 / +2.8 |
| raw_ontology against raw | +3.3 (-4 to +11) | +3.0 (-5 to +11) | +1.0 / +6.0 | -0.8 / +0.8 | +6.3 / +4.6 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +3.1 / +2.8 |
| star_ontology against star_described | +3.7 (-3 to +10) | +3.7 (-3 to +10) | +8.0 / +10.0 | +6.3 / +3.2 | +1.7 / +4.0 | a draw | five points or less in one count; range of judge A holds zero | +4.1 / +4.3 |
| layer_ontology against layer | +4.7 (-1 to +10) | +8.3 (+2 to +15) | +6.3 / +9.3 | +3.2 / +4.8 | +5.7 / +10.9 | a draw | five points or less in one count; range of judge A holds zero | +4.6 / +8.5 |
| view_from_ontology against view_from_extras | +3.7 (-2 to +10) | +5.0 (-1 to +11) | +3.7 / +2.3 | +3.2 / +7.1 | +4.0 / +3.4 | a draw | five points or less in one count; range of judge A holds zero | +3.2 / +4.3 |

## DeepSeek V4.1 Flash: beside them

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text against layer | +15.7 (+8 to +24) | +12.7 (+5 to +20) | +18.3 / +16.3 | +15.1 / +12.7 | +16.1 / +12.6 | proven, better |  | +16.8 / +13.9 |
| layer_ontology against layer_text | -11.0 (-18 to -4) | -4.3 (-11 to +2) | -12.0 / -7.0 | -11.9 / -7.9 | -10.3 / -1.7 | points that way, not proven | five points or less in one count; range of judge A holds zero | -11.7 / -5.8 |
| star against raw | +11.7 (+5 to +19) | +13.3 (+6 to +21) | +10.0 / +9.3 | +7.9 / +10.3 | +14.4 / +15.5 | proven, better |  | +8.7 / +11.6 |
| star_described against clean | +5.0 (-1 to +11) | +8.0 (+2 to +14) | +1.7 / +5.0 | +9.5 / +12.7 | +1.7 / +4.6 | a draw | five points or less in one count; range of judge A holds zero | +6.8 / +10.7, proven, better |
| layer against star | -3.3 (-10 to +4) | -3.0 (-10 to +4) | -3.7 / +2.3 | -4.0 / -3.2 | -2.9 / -2.9 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | -1.9 / -2.4 |
| star_ontology against layer | +10.7 (+4 to +18) | +10.7 (+3 to +18) | +12.3 / +10.7 | +13.5 / +11.9 | +8.6 / +9.8 | proven, better |  | +11.4 / +11.6 |
| layer_ontology against star_ontology | -6.0 (-12 to -0) | -2.3 (-9 to +4) | -6.0 / -1.3 | -10.3 / -7.1 | -2.9 / +1.1 | points that way, not proven | five points or less in one count; range of judge A holds zero; known and unseen differ | -7.0 / -3.2 |
| raw_ontology against star_described | -12.0 (-20 to -4) | -14.3 (-22 to -6) | -9.7 / -6.3 | -11.9 / -15.1 | -12.1 / -13.8 | proven, worse |  | -10.0 / -12.5 |
| view_from against layer | +4.3 (-2 to +11) | +3.3 (-3 to +9) | +5.3 / +4.0 | +4.8 / +4.0 | +4.0 / +2.9 | a draw | five points or less in one count; range of judge A holds zero | +4.2 / +2.4 |
| view_from_ontology against layer_ontology | +6.3 (+0 to +12) | +1.3 (-5 to +8) | +6.0 / -0.7 | +7.1 / +7.9 | +5.7 / -3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +6.1 / +0.3 |

## Opus 5.6: the single steps

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| clean against raw | +10.0 (+3 to +17) | +8.0 (+1 to +16) | +6.0 / +7.0 | +16.7 / +19.0 | +5.2 / +0.0 | points that way, not proven | known and unseen differ | +11.2 / +9.0, proven, better |
| star against clean | -4.0 (-11 to +3) | +2.0 (-3 to +8) | -3.0 / -2.0 | -4.8 / -2.4 | -3.4 / +5.2 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | -5.3 / +1.1, points that way, not proven |
| star_described against star | +6.0 (+0 to +12) | +3.0 (-1 to +8) | +2.0 / +4.0 | +2.4 / +2.4 | +8.6 / +3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero | +6.2 / +3.1 |
| layer against star_described | -9.0 (-16 to -3) | -4.0 (-10 to +1) | +2.0 / +4.0 | -11.9 / -4.8 | -6.9 / -3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction | -7.2 / -2.1 |
| view_from against star_described | -7.0 (-14 to +0) | -4.0 (-9 to +0) | +6.0 / +3.0 | -7.1 / -4.8 | -6.9 / -3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction | -7.4 / -4.3 |
| view_from_extras against view_from | +1.0 (-4 to +6) | -2.0 (-6 to +2) | -1.0 / +2.0 | +0.0 / -2.4 | +1.7 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +1.1 / -2.1 |
| raw_ontology against raw | +9.0 (+0 to +18) | +7.0 (-1 to +16) | +11.0 / +13.0 | +14.3 / +14.3 | +5.2 / +1.7 | points that way, not proven | range of judge A holds zero | +10.1 / +7.9 |
| star_ontology against star_described | +3.0 (-1 to +7) | -1.0 (-5 to +2) | +12.0 / +8.0 | +2.4 / +0.0 | +3.4 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +3.1 / -1.0 |
| layer_ontology against layer | +3.0 (-3 to +9) | +0.0 (-5 to +5) | +0.0 / -2.0 | +9.5 / +2.4 | -1.7 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +2.1 / -1.0 |
| view_from_ontology against view_from_extras | +2.0 (-3 to +7) | +2.0 (-3 to +7) | -1.0 / -2.0 | +2.4 / +2.4 | +1.7 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | +3.2 / +3.2 |

## Opus 5.6: beside them

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text against layer | +10.0 (+3 to +18) | +3.0 (-1 to +8) | +8.0 / +2.0 | +14.3 / +4.8 | +6.9 / +1.7 | points that way, not proven | five points or less in one count; range of judge A holds zero | +10.3 / +3.1 |
| layer_ontology against layer_text | -7.0 (-14 to +0) | -3.0 (-7 to +1) | -8.0 / -4.0 | -4.8 / -2.4 | -8.6 / -3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero | -6.2 / -2.1 |
| star against raw | +6.0 (-3 to +15) | +10.0 (+4 to +17) | +3.0 / +5.0 | +11.9 / +16.7 | +1.7 / +5.2 | points that way, not proven | range of judge A holds zero | +9.1 / +11.4 |
| star_described against clean | +2.0 (-5 to +9) | +5.0 (+0 to +11) | -1.0 / +2.0 | -2.4 / +0.0 | +5.2 / +8.6 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +2.1 / +5.2 |
| layer against star | -3.0 (-9 to +3) | -1.0 (-6 to +4) | +4.0 / +8.0 | -9.5 / -2.4 | +1.7 / +0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -1.0 / +1.0 |
| star_ontology against layer | +12.0 (+5 to +19) | +3.0 (-3 to +9) | +10.0 / +4.0 | +14.3 / +4.8 | +10.3 / +1.7 | points that way, not proven | five points or less in one count; range of judge A holds zero | +10.5 / +1.1 |
| layer_ontology against star_ontology | -9.0 (-15 to -4) | -3.0 (-8 to +1) | -10.0 / -6.0 | -4.8 / -2.4 | -12.1 / -3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero | -9.5 / -3.2 |
| raw_ontology against star_described | -3.0 (-10 to +4) | -6.0 (-12 to +0) | +6.0 / +4.0 | +0.0 / -4.8 | -5.2 / -6.9 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -2.0 / -5.1 |
| view_from against layer | +2.0 (-3 to +8) | +0.0 (-5 to +5) | +4.0 / -1.0 | +4.8 / +0.0 | +0.0 / +0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.0 / -2.2, a draw |
| view_from_ontology against layer_ontology | +2.0 (-3 to +8) | +0.0 (-5 to +5) | +2.0 / +1.0 | -2.4 / -2.4 | +5.2 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +2.0 / +0.0 |


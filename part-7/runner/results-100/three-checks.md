# Three checks side by side

Written by `judging/compare.py` from 4,800 answers.

- Judge A and judge B: the same on good or not good for 91.0 percent of all answers, the same verdict for 85.6 percent (kappa 0.73). They differ on 431 answers, all in `a-and-b-differ.csv`.
- Program C can check 31 of 100 questions. It confirms 1148 of 1488 answers there. Judge A called 1023 of the confirmed ones good.

## Is a judge kind to its own kind?

| Answers of | answers | good by A (Opus) | good by B (DeepSeek) | A minus B, strict | A minus B, mild | same on good or not good | kappa |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek V4.1 Flash | 3600 | 57.1% | 58.0% | **-0.9** | +3.4 | 90.6% | 0.81 |
| Opus 5.6 | 1200 | 89.6% | 85.6% | **+4.0** | +5.5 | 92.3% | 0.65 |

If A were kind to Opus, A minus B would be larger for the answers of Opus than for those of DeepSeek. If B were kind to DeepSeek, it would be smaller for the answers of DeepSeek.

## DeepSeek against Opus, 100 questions

DeepSeek / Opus, and in brackets Opus minus DeepSeek in points.

| Setup | A strict | A mild | B strict | B mild | C confirmed |
| --- | --- | --- | --- | --- | --- |
| raw | 44% / 80% (+36.0) | 59% / 86% (+27.3) | 47% / 75% (+28.3) | 59% / 79% (+20.3) | 71% / 87% (+16.1) |
| clean | 55% / 88% (+33.0) | 74% / 94% (+20.3) | 53% / 81% (+28.0) | 66% / 83% (+17.0) | 74% / 84% (+9.7) |
| star | 53% / 89% (+36.3) | 70% / 94% (+24.3) | 53% / 82% (+28.7) | 65% / 83% (+17.7) | 80% / 84% (+4.3) |
| star_described | 59% / 92% (+33.0) | 78% / 100% (+21.7) | 60% / 83% (+23.3) | 69% / 89% (+20.0) | 81% / 84% (+3.2) |
| layer | 53% / 82% (+29.3) | 73% / 94% (+21.0) | 53% / 80% (+26.7) | 71% / 88% (+17.0) | 72% / 90% (+18.3) |
| raw_ontology | 44% / 93% (+49.0) | 64% / 94% (+30.3) | 44% / 88% (+44.0) | 61% / 91% (+30.3) | 52% / 87% (+35.5) |
| star_ontology | 69% / 97% (+28.3) | 86% / 99% (+13.3) | 69% / 93% (+24.0) | 83% / 95% (+11.7) | 78% / 87% (+8.6) |
| layer_ontology | 60% / 87% (+26.7) | 80% / 96% (+16.0) | 62% / 86% (+24.3) | 77% / 91% (+14.0) | 73% / 87% (+14.0) |
| layer_text | 72% / 95% (+23.0) | 86% / 96% (+10.3) | 70% / 92% (+21.7) | 82% / 97% (+14.7) | 77% / 90% (+12.9) |
| view_from | 50% / 86% (+35.7) | 68% / 94% (+26.3) | 53% / 82% (+29.3) | 67% / 88% (+21.3) | 74% / 94% (+19.4) |
| view_from_extras | 63% / 93% (+30.3) | 78% / 96% (+17.7) | 65% / 94% (+29.3) | 77% / 95% (+18.0) | 74% / 90% (+16.1) |
| view_from_ontology | 64% / 93% (+29.0) | 81% / 96% (+14.7) | 67% / 91% (+23.7) | 78% / 94% (+15.7) | 76% / 90% (+14.0) |
| **all twelve** | +32.5 (+27 to +38) | +20.3 (+16 to +25) | +27.6 (+23 to +33) | +18.1 (+14 to +22) | +14.3 (+9 to +20) |

- Over all twelve setups the checks point the same way.
- Setups where two checks contradict each other by more than five points each: none.
- **So sentences about the two AIs are allowed.**

## DeepSeek against Opus, only the questions that program C can check, 31 questions

DeepSeek / Opus, and in brackets Opus minus DeepSeek in points.

| Setup | A strict | A mild | B strict | B mild | C confirmed |
| --- | --- | --- | --- | --- | --- |
| raw | 68% / 87% (+19.4) | 82% / 90% (+8.6) | 68% / 87% (+19.4) | 77% / 87% (+9.7) | 71% / 87% (+16.1) |
| clean | 72% / 97% (+24.7) | 87% / 97% (+9.7) | 69% / 90% (+21.5) | 85% / 90% (+5.4) | 74% / 84% (+9.7) |
| star | 73% / 94% (+20.4) | 85% / 100% (+15.1) | 74% / 90% (+16.1) | 85% / 90% (+5.4) | 80% / 84% (+4.3) |
| star_described | 78% / 87% (+8.6) | 95% / 100% (+5.4) | 78% / 81% (+2.2) | 87% / 87% (+0.0) | 81% / 84% (+3.2) |
| layer | 66% / 81% (+15.1) | 80% / 94% (+14.0) | 72% / 84% (+11.8) | 86% / 90% (+4.3) | 72% / 90% (+18.3) |
| raw_ontology | 56% / 97% (+40.9) | 70% / 97% (+26.9) | 57% / 90% (+33.3) | 67% / 90% (+23.7) | 52% / 87% (+35.5) |
| star_ontology | 76% / 97% (+20.4) | 89% / 100% (+10.8) | 80% / 94% (+14.0) | 88% / 94% (+5.4) | 78% / 87% (+8.6) |
| layer_ontology | 68% / 81% (+12.9) | 82% / 94% (+11.8) | 75% / 81% (+5.4) | 85% / 90% (+5.4) | 73% / 87% (+14.0) |
| layer_text | 80% / 97% (+17.2) | 87% / 97% (+9.7) | 83% / 97% (+14.0) | 87% / 97% (+9.7) | 77% / 90% (+12.9) |
| view_from | 66% / 84% (+18.3) | 76% / 94% (+17.2) | 71% / 84% (+12.9) | 76% / 90% (+14.0) | 74% / 94% (+19.4) |
| view_from_extras | 68% / 90% (+22.6) | 77% / 90% (+12.9) | 72% / 94% (+21.5) | 81% / 94% (+12.9) | 74% / 90% (+16.1) |
| view_from_ontology | 67% / 87% (+20.4) | 77% / 90% (+12.9) | 77% / 87% (+9.7) | 81% / 90% (+9.7) | 76% / 90% (+14.0) |
| **all twelve** | +20.1 (+13 to +28) | +12.9 (+7 to +19) | +15.1 (+10 to +21) | +8.8 (+5 to +13) | +14.3 (+9 to +20) |

- Over all twelve setups the checks point the same way.
- Setups where two checks contradict each other by more than five points each: none.
- **So sentences about the two AIs are allowed.**

## The second bet: cheap AI with data work against the expensive AI on raw data

| DeepSeek with |  | good, DeepSeek / Opus on raw | A strict | A mild | B strict | B mild | C confirmed | ahead (A strict) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text | the best of DeepSeek in round 3 | 72.0% / 80.0% | -8.0 (-18 to +2) | -0.3 (-9 to +8) | -4.7 (-15 to +6) | +3.3 (-7 to +14) | -9.7 (-24 to +5) | the expensive AI |
| layer_text | the best of rounds 1 and 2 | 72.0% / 80.0% | -8.0 (-18 to +2) | -0.3 (-9 to +8) | -4.7 (-15 to +6) | +3.3 (-7 to +14) | -9.7 (-24 to +5) | the expensive AI |
| layer_ontology | the best with an ontology in rounds 1 and 2 | 60.3% / 80.0% | -19.7 (-31 to -8) | -6.0 (-16 to +3) | -13.3 (-24 to -3) | -2.0 (-12 to +8) | -14.0 (-30 to +2) | the expensive AI |

## DeepSeek V4.1 Flash: the single steps

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| clean against raw | +11.0 (+4 to +18) | +15.0 (+9 to +22) | +6.3 / +7.3 | +15.1 / +11.9 | +8.0 / +17.2 | proven, better |  | +8.9 / +12.9 |
| star against clean | -2.3 (-9 to +5) | -4.0 (-10 to +2) | +0.3 / -0.7 | -6.3 / -4.0 | +0.6 / -4.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -4.0 / -5.6 |
| star_described against star | +6.3 (+1 to +12) | +8.7 (+4 to +14) | +6.3 / +3.7 | +6.3 / +8.7 | +6.3 / +8.6 | proven, better |  | +7.5 / +10.8 |
| layer against star_described | -6.3 (-13 to -0) | -5.3 (-12 to +1) | -6.3 / +2.0 | -4.8 / -6.3 | -7.5 / -4.6 | points that way, not proven | range of judge A holds zero; judge B another direction | -6.5 / -5.5 |
| view_from against star_described | -8.7 (-15 to -2) | -10.7 (-18 to -4) | -7.0 / -2.3 | -5.6 / -12.7 | -10.9 / -9.2 | points that way, not proven | without the hinting replies: range of judge A holds zero; judge B another direction | -5.8 / -6.5 |
| view_from_extras against view_from | +12.3 (+6 to +19) | +10.7 (+5 to +17) | +12.0 / +10.3 | +4.8 / +7.9 | +17.8 / +12.6 | proven, better |  | +10.9 / +7.5 |
| raw_ontology against raw | +0.0 (-8 to +8) | +5.0 (-4 to +14) | -2.7 / +2.0 | +0.0 / +0.8 | +0.0 / +8.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | +2.8 / +12.3 |
| star_ontology against star_described | +9.7 (+3 to +17) | +7.3 (+1 to +14) | +9.3 / +14.3 | +11.9 / +8.7 | +8.0 / +6.3 | points that way, not proven | without the hinting replies: range of judge A holds zero | +8.8 / +6.0 |
| layer_ontology against layer | +7.7 (+2 to +13) | +7.0 (+2 to +12) | +8.3 / +6.0 | +4.0 / +4.8 | +10.3 / +8.6 | proven, better |  | +7.5 / +6.5 |
| view_from_ontology against view_from_extras | +1.3 (-4 to +7) | +3.0 (-2 to +8) | +2.7 / +1.3 | +7.1 / +5.6 | -2.9 / +1.1 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +0.5 / +2.4 |

## DeepSeek V4.1 Flash: beside them

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text against layer | +19.3 (+12 to +27) | +12.7 (+6 to +20) | +17.0 / +11.3 | +20.6 / +18.3 | +18.4 / +8.6 | proven, better |  | +18.2 / +11.7 |
| layer_ontology against layer_text | -11.7 (-18 to -5) | -5.7 (-11 to -0) | -8.7 / -5.3 | -16.7 / -13.5 | -8.0 / -0.0 | points that way, not proven | without the hinting replies: range of judge A holds zero; known and unseen differ | -10.7 / -5.2 |
| star against raw | +8.7 (+1 to +16) | +11.0 (+4 to +19) | +6.7 / +6.7 | +8.7 / +7.9 | +8.6 / +13.2 | points that way, not proven | without the hinting replies: five points or less in one count; range of judge A holds zero | +4.6 / +7.1, a draw |
| star_described against clean | +4.0 (-2 to +10) | +4.7 (-1 to +10) | +6.7 / +3.0 | +0.0 / +4.8 | +6.9 / +4.6 | a draw | five points or less in one count; range of judge A holds zero | +3.3 / +5.0 |
| layer against star | -0.0 (-7 to +7) | +3.3 (-4 to +11) | -0.0 / +5.7 | +1.6 / +2.4 | -1.1 / +4.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +1.7 / +6.1, a draw |
| star_ontology against layer | +16.0 (+9 to +24) | +12.7 (+6 to +20) | +15.7 / +12.3 | +16.7 / +15.1 | +15.5 / +10.9 | proven, better |  | +15.3 / +11.5 |
| layer_ontology against star_ontology | -8.3 (-15 to -2) | -5.7 (-12 to -0) | -7.3 / -6.3 | -12.7 / -10.3 | -5.2 / -2.3 | points that way, not proven | without the hinting replies: five points or less in one count; range of judge A holds zero | -7.8 / -5.0 |
| raw_ontology against star_described | -15.0 (-24 to -6) | -14.7 (-23 to -6) | -15.7 / -8.3 | -15.1 / -15.9 | -14.9 / -13.8 | points that way, not proven | without the hinting replies: range of judge A holds zero | -11.1 / -7.4 |
| view_from against layer | -2.3 (-8 to +3) | -5.3 (-12 to +1) | -0.7 / -4.3 | -0.8 / -6.3 | -3.4 / -4.6 | a draw | five points or less in one count; range of judge A holds zero | +0.9 / -0.9, a draw |
| view_from_ontology against layer_ontology | +3.7 (-2 to +9) | +1.3 (-4 to +7) | +5.7 / +1.3 | +7.1 / +2.4 | +1.1 / +0.6 | a draw | five points or less in one count; range of judge A holds zero | +3.7 / +1.5 |

## Opus 5.6: the single steps

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| clean against raw | +8.0 (+0 to +16) | +8.0 (+1 to +15) | +6.0 / +4.0 | +9.5 / +11.9 | +6.9 / +5.2 | points that way, not proven | range of judge A holds zero | +7.7 / +8.8 |
| star against clean | +1.0 (-7 to +9) | +0.0 (-5 to +6) | +1.0 / +0.0 | -2.4 / -2.4 | +3.4 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +2.1 / +0.0 |
| star_described against star | +3.0 (-3 to +9) | +6.0 (+2 to +11) | +1.0 / +6.0 | +0.0 / +7.1 | +5.2 / +5.2 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +3.1 / +6.2 |
| layer against star_described | -10.0 (-18 to -2) | -6.0 (-11 to -2) | -3.0 / -1.0 | -7.1 / -4.8 | -12.1 / -6.9 | proven, worse |  | -9.4 / -5.2 |
| view_from against star_described | -6.0 (-13 to +1) | -6.0 (-11 to -2) | -1.0 / -1.0 | +0.0 / -7.1 | -10.3 / -5.2 | points that way, not proven | range of judge A holds zero; known and unseen differ | -6.4 / -6.4 |
| view_from_extras against view_from | +7.0 (+0 to +14) | +2.0 (-3 to +7) | +12.0 / +7.0 | +4.8 / +2.4 | +8.6 / +1.7 | points that way, not proven | five points or less in one count; range of judge A holds zero | +8.6 / +3.2 |
| raw_ontology against raw | +13.0 (+4 to +22) | +8.0 (+0 to +16) | +13.0 / +12.0 | +14.3 / +11.9 | +12.1 / +5.2 | points that way, not proven | range of judge A holds zero | +14.4 / +8.9 |
| star_ontology against star_described | +5.0 (+0 to +10) | -1.0 (-3 to +0) | +10.0 / +6.0 | +9.5 / +0.0 | +1.7 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +5.1 / -1.0, points that way, not proven |
| layer_ontology against layer | +5.0 (+0 to +10) | +2.0 (-2 to +6) | +6.0 / +3.0 | +7.1 / +2.4 | +3.4 / +1.7 | a draw | five points or less in one count; range of judge A holds zero | +5.2 / +2.1, points that way, not proven |
| view_from_ontology against view_from_extras | +0.0 (-4 to +4) | +0.0 (-3 to +3) | -3.0 / -1.0 | -2.4 / +0.0 | +1.7 / +0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -1.1 / -1.1, a draw |

## Opus 5.6: beside them

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| layer_text against layer | +13.0 (+5 to +21) | +2.0 (-3 to +8) | +12.0 / +9.0 | +16.7 / +2.4 | +10.3 / +1.7 | points that way, not proven | five points or less in one count; range of judge A holds zero | +13.8 / +2.1 |
| layer_ontology against layer_text | -8.0 (-15 to -2) | +0.0 (-4 to +4) | -6.0 / -6.0 | -9.5 / +0.0 | -6.9 / +0.0 | points that way, not proven | five points or less in one count; range of judge A holds zero; known and unseen differ | -8.4 / +0.0 |
| star against raw | +9.0 (+0 to +18) | +8.0 (+2 to +15) | +7.0 / +4.0 | +7.1 / +9.5 | +10.3 / +6.9 | points that way, not proven | range of judge A holds zero | +8.8 / +7.7 |
| star_described against clean | +4.0 (-4 to +12) | +6.0 (+2 to +11) | +2.0 / +6.0 | -2.4 / +4.8 | +8.6 / +6.9 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +5.2 / +6.2, points that way, not proven |
| layer against star | -7.0 (-15 to +0) | +0.0 (-6 to +6) | -2.0 / +5.0 | -7.1 / +2.4 | -6.9 / -1.7 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -6.3 / +1.1 |
| star_ontology against layer | +15.0 (+8 to +23) | +5.0 (+0 to +10) | +13.0 / +7.0 | +16.7 / +4.8 | +13.8 / +5.2 | points that way, not proven | five points or less in one count; range of judge A holds zero | +14.6 / +4.2 |
| layer_ontology against star_ontology | -10.0 (-16 to -5) | -3.0 (-7 to +0) | -7.0 / -4.0 | -9.5 / -2.4 | -10.3 / -3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero | -9.4 / -2.1 |
| raw_ontology against star_described | +1.0 (-6 to +8) | -6.0 (-11 to -2) | +5.0 / +2.0 | +7.1 / -4.8 | -3.4 / -6.9 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +1.1 / -6.3 |
| view_from against layer | +4.0 (-1 to +10) | +0.0 (-5 to +5) | +2.0 / +0.0 | +7.1 / -2.4 | +1.7 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +4.3 / +0.0 |
| view_from_ontology against layer_ontology | +6.0 (+1 to +12) | +0.0 (-4 to +4) | +5.0 / +3.0 | +2.4 / -2.4 | +8.6 / +1.7 | points that way, not proven | five points or less in one count; range of judge A holds zero; known and unseen differ | +6.2 / +0.0 |


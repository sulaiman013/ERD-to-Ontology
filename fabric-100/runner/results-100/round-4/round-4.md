# One more sentence, both AIs

A round of its own. Not part of the table of the twelve. Planned and frozen before the first answer on Fabric.

- Answers: 1200. Anchors of round 3: 88 of 89 the same on good or not good, kappa 0.97. Equally strict.
- Second judge: 58 of 60 the same verdict.

| Setup | DeepSeek good + right but not complete | misleading | good by judge B | Opus good + right but not complete | misleading | good by judge B |
| --- | --- | --- | --- | --- | --- | --- |
| clean | 55 + 15 | 28 | 57 | 89 + 2 | 9 | 78 |
| star | 52 + 10 | 35 | 54 | 84 + 6 | 10 | 78 |
| star_note | 58 + 13 | 28 | 60 | 94 + 2 | 4 | 83 |
| star_described | 55 + 16 | 26 | 55 | 95 + 3 | 2 | 84 |
| layer | 52 + 16 | 30 | 54 | 85 + 8 | 7 | 85 |
| layer_note | 54 + 14 | 30 | 57 | 91 + 7 | 1 | 88 |
| layer_ontology | 61 + 18 | 19 | 62 | 84 + 8 | 7 | 85 |
| layer_text | 70 + 10 | 16 | 70 | 95 + 2 | 1 | 95 |
| view_from | 58 + 15 | 24 | 62 | 88 + 6 | 6 | 83 |
| view_note | 58 + 14 | 25 | 61 | 94 + 5 | 1 | 87 |
| view_from_extras | 57 + 11 | 30 | 59 | 83 + 8 | 8 | 87 |

Good answers on the 29 questions that need the end of the data, and on the other 71. This split was made after round 3 was counted.

| Setup | DeepSeek, the 29 | the 71 | Opus, the 29 | the 71 |
| --- | --- | --- | --- | --- |
| star | 20 | 66 | 66 | 92 |
| star_note | 32 | 69 | 97 | 93 |
| star_described | 23 | 68 | 90 | 97 |
| layer | 20 | 65 | 59 | 96 |
| layer_note | 30 | 64 | 79 | 96 |
| layer_text | 63 | 73 | 97 | 94 |
| view_from | 22 | 73 | 66 | 97 |
| view_note | 31 | 69 | 90 | 96 |
| view_from_extras | 26 | 70 | 62 | 92 |

## DeepSeek V4.1 Flash: what the sentence adds

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against star | +6.0 (-0 to +12) | +8.7 (+2 to +15) | +6.0 / +6.0 | +7.1 / +8.7 | +5.2 / +8.6 | points that way, not proven | range of judge A holds zero | +4.8 / +8.8, a draw |
| layer_note against layer | +2.3 (-3 to +7) | -0.3 (-7 to +6) | +3.3 / +2.0 | +2.4 / +1.6 | +2.3 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +0.7 / -0.5 |
| view_note against view_from | +0.0 (-5 to +5) | -1.0 (-7 to +5) | -1.7 / -2.0 | -6.3 / -3.2 | +4.6 / +0.6 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -1.0 / -1.7, a draw |

## DeepSeek V4.1 Flash: the steps of round 3 when both sides have it

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against clean | +3.0 (-4 to +10) | +1.3 (-5 to +8) | +2.7 / +1.7 | +1.6 / +2.4 | +4.0 / +0.6 | a draw | five points or less in one count; range of judge A holds zero | +3.0 / +1.0 |
| star_described against star_note | -3.3 (-10 to +3) | -0.0 (-7 to +7) | -4.7 / -1.7 | -1.6 / +0.8 | -4.6 / -0.6 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | -2.1 / +0.5 |
| layer_note against star_described | -0.7 (-8 to +7) | -3.3 (-11 to +5) | +2.0 / +4.3 | -0.8 / -3.2 | -0.6 / -3.4 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | -2.1 / -4.0 |
| layer_note against star_note | -4.0 (-12 to +4) | -3.3 (-12 to +5) | -2.7 / +2.7 | -2.4 / -2.4 | -5.2 / -4.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | -3.6 / -2.9 |
| view_note against star_described | +3.3 (-4 to +10) | +1.0 (-7 to +9) | +5.3 / +5.3 | +0.0 / -3.2 | +5.7 / +4.0 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +2.2 / +0.7 |
| view_note against layer_note | +4.0 (-2 to +10) | +4.3 (-2 to +11) | +3.3 / +1.0 | +0.8 / +0.0 | +6.3 / +7.5 | a draw | five points or less in one count; range of judge A holds zero | +4.7 / +5.1 |
| layer_ontology against layer_note | +6.7 (-1 to +14) | +11.3 (+4 to +19) | +4.7 / +7.3 | +7.9 / +9.5 | +5.7 / +12.6 | points that way, not proven | range of judge A holds zero | +7.6 / +11.1, proven, better |
| layer_text against layer_note | +16.0 (+8 to +24) | +12.7 (+6 to +19) | +13.0 / +11.0 | +18.3 / +14.3 | +14.4 / +11.5 | proven, better |  | +17.5 / +13.8 |
| view_from_extras against view_note | -1.0 (-7 to +5) | -4.3 (-10 to +1) | -1.3 / +0.3 | +0.8 / -3.2 | -2.3 / -5.2 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -0.7 / -4.2 |

## Opus 5.6: what the sentence adds

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against star | +10.0 (+3 to +17) | +6.0 (+0 to +12) | +5.0 / +6.0 | +9.5 / +4.8 | +10.3 / +6.9 | points that way, not proven | range of judge A holds zero | +9.3 / +5.2 |
| layer_note against layer | +6.0 (-1 to +13) | +5.0 (+0 to +10) | +3.0 / -3.0 | +0.0 / +4.8 | +10.3 / +5.2 | points that way, not proven | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +7.2 / +5.2 |
| view_note against view_from | +6.0 (+1 to +12) | +5.0 (+1 to +10) | +4.0 / +4.0 | +7.1 / +4.8 | +5.2 / +5.2 | points that way, not proven | five points or less in one count | +6.2 / +5.2, proven, better |

## Opus 5.6: the steps of round 3 when both sides have it

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against clean | +5.0 (-2 to +12) | +5.0 (-1 to +11) | +5.0 / +10.0 | +7.1 / +4.8 | +3.4 / +5.2 | a draw | five points or less in one count; range of judge A holds zero | +4.3 / +4.3 |
| star_described against star_note | +1.0 (-3 to +5) | +2.0 (-2 to +6) | +1.0 / +1.0 | -2.4 / +2.4 | +3.4 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +1.0 / +2.1 |
| layer_note against star_described | -4.0 (-10 to +1) | +0.0 (-4 to +4) | +4.0 / +2.0 | -7.1 / +0.0 | -1.7 / +0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -3.1 / +0.0 |
| layer_note against star_note | -3.0 (-10 to +3) | +2.0 (-3 to +7) | +5.0 / +3.0 | -9.5 / +2.4 | +1.7 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -1.0 / +3.1 |
| view_note against star_described | -1.0 (-5 to +3) | +1.0 (-2 to +4) | +3.0 / +4.0 | +0.0 / +0.0 | -1.7 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -1.0 / +1.0 |
| view_note against layer_note | +3.0 (-1 to +8) | +1.0 (+0 to +3) | -1.0 / +2.0 | +7.1 / +0.0 | +0.0 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +2.0 / +1.0 |
| layer_ontology against layer_note | -7.0 (-14 to -1) | -6.0 (-12 to -1) | -3.0 / -2.0 | -2.4 / -4.8 | -10.3 / -6.9 | proven, worse |  | -7.2 / -6.2 |
| layer_text against layer_note | +4.0 (-1 to +10) | -1.0 (-3 to +0) | +7.0 / +5.0 | +11.9 / +0.0 | -1.7 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +3.1 / -1.0 |
| view_from_extras against view_note | -11.0 (-18 to -5) | -8.0 (-14 to -3) | +0.0 / -2.0 | -9.5 / -7.1 | -12.1 / -8.6 | points that way, not proven | judge B another direction | -9.4 / -6.2 |


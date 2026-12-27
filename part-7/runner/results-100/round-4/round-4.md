# Round 4: one more sentence

Added after the results of round 3 were seen. Not part of its table.

- Answers: 1200. Anchors of round 3: 88 of 92 the same on good or not good, kappa 0.90. Equally strict.
- Second judge: 57 of 60 the same verdict.
- The ten first judges, who had read what the round hoped to show, against the isolated one: the same on good or not good for 1161 of 1200. Good by them 787, by the isolated judge 786.

| Setup | DeepSeek good + right but not complete | misleading | Opus good + right but not complete | misleading |
| --- | --- | --- | --- | --- |
| clean | 55 + 19 | 25 | 88 + 6 | 5 |
| star | 53 + 17 | 27 | 89 + 5 | 6 |
| star_note | 57 + 13 | 29 | 93 + 5 | 2 |
| star_described | 59 + 19 | 19 | 92 + 8 | 0 |
| layer | 53 + 20 | 24 | 82 + 12 | 6 |
| layer_note | 54 + 16 | 26 | 94 + 3 | 3 |
| layer_ontology | 60 + 20 | 18 | 87 + 9 | 3 |
| layer_text | 72 + 14 | 13 | 95 + 1 | 2 |
| view_from | 50 + 17 | 24 | 86 + 8 | 6 |
| view_note | 57 + 13 | 23 | 94 + 2 | 4 |
| view_from_extras | 63 + 16 | 17 | 93 + 3 | 3 |

Good answers on the 29 questions that need the end of the data, and on the other 71. This split was made after round 3 was counted.

| Setup | DeepSeek, the 29 | the 71 | Opus, the 29 | the 71 |
| --- | --- | --- | --- | --- |
| star | 17 | 67 | 76 | 94 |
| star_note | 23 | 70 | 93 | 93 |
| star_described | 25 | 73 | 83 | 96 |
| layer | 16 | 68 | 48 | 96 |
| layer_note | 24 | 67 | 86 | 97 |
| layer_text | 64 | 75 | 97 | 94 |
| view_from | 14 | 65 | 66 | 94 |
| view_note | 36 | 66 | 90 | 96 |
| view_from_extras | 39 | 72 | 93 | 93 |

## DeepSeek V4.1 Flash: what the sentence adds

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against star | +4.0 (-1 to +9) | +0.0 (-5 to +5) | +5.0 / +2.7 | +7.1 / +3.2 | +1.7 / -2.3 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +5.6 / +1.7, points that way, not proven |
| layer_note against layer | +1.7 (-3 to +7) | -2.7 (-8 to +2) | +2.3 / +0.3 | +1.6 / +0.0 | +1.7 / -4.6 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +2.2 / -2.7 |
| view_note against view_from | +7.0 (+2 to +13) | +3.0 (-3 to +9) | +7.3 / +4.3 | +9.5 / +7.1 | +5.2 / +0.0 | points that way, not proven | five points or less in one count; range of judge A holds zero | +5.4 / +0.5 |

## DeepSeek V4.1 Flash: the steps of round 3 when both sides have it

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against clean | +1.7 (-5 to +8) | -4.0 (-10 to +3) | +5.3 / +2.0 | +0.8 / -0.8 | +2.3 / -6.3 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +1.5 / -3.7 |
| star_described against star_note | +2.3 (-2 to +7) | +8.7 (+4 to +14) | +1.3 / +1.0 | -0.8 / +5.6 | +4.6 / +10.9 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +1.9 / +8.8 |
| layer_note against star_described | -4.7 (-11 to +1) | -8.0 (-15 to -1) | -4.0 / +2.3 | -3.2 / -6.3 | -5.7 / -9.2 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | -4.4 / -8.2 |
| layer_note against star_note | -2.3 (-8 to +3) | +0.7 (-6 to +7) | -2.7 / +3.3 | -4.0 / -0.8 | -1.1 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -2.6 / +0.5 |
| view_note against star_described | -1.7 (-8 to +5) | -7.7 (-15 to -1) | +0.3 / +2.0 | +4.0 / -5.6 | -5.7 / -9.2 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.0 / -5.4, a draw |
| view_note against layer_note | +3.0 (-3 to +9) | +0.3 (-6 to +7) | +4.3 / -0.3 | +7.1 / +0.8 | +0.0 / +0.0 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | +4.4 / +2.9 |
| layer_ontology against layer_note | +6.0 (-1 to +13) | +9.7 (+4 to +16) | +6.0 / +5.7 | +2.4 / +4.8 | +8.6 / +13.2 | points that way, not proven | range of judge A holds zero | +5.4 / +9.3 |
| layer_text against layer_note | +17.7 (+9 to +26) | +15.3 (+8 to +23) | +14.7 / +11.0 | +19.0 / +18.3 | +16.7 / +13.2 | proven, better |  | +16.2 / +14.5 |
| view_from_extras against view_note | +5.3 (-1 to +11) | +7.7 (+1 to +14) | +4.7 / +6.0 | -4.8 / +0.8 | +12.6 / +12.6 | points that way, not proven | range of judge A holds zero; known and unseen differ | +5.0 / +6.4, a draw |

## Opus 5.6: what the sentence adds

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against star | +4.0 (-2 to +10) | +4.0 (+1 to +8) | -5.0 / +1.0 | +7.1 / +4.8 | +1.7 / +3.4 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | +4.2 / +4.2 |
| layer_note against layer | +12.0 (+5 to +19) | +3.0 (-2 to +8) | +11.0 / +7.0 | +9.5 / -2.4 | +13.8 / +6.9 | points that way, not proven | five points or less in one count; range of judge A holds zero; known and unseen differ | +12.8 / +3.2 |
| view_note against view_from | +8.0 (+2 to +14) | +2.0 (-2 to +6) | +8.0 / +6.0 | +2.4 / +0.0 | +12.1 / +3.4 | points that way, not proven | five points or less in one count; range of judge A holds zero; known and unseen differ | +8.4 / +2.1 |

## Opus 5.6: the steps of round 3 when both sides have it

| Step | judge A strict (range) | judge A mild (range) | judge B strict / mild | known | unseen | says | what is missing for proven | without hinting replies, strict / mild |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| star_note against clean | +5.0 (-1 to +11) | +4.0 (+1 to +8) | -4.0 / +1.0 | +4.8 / +2.4 | +5.2 / +5.2 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction | +5.3 / +4.3, points that way, not proven |
| star_described against star_note | -1.0 (-8 to +5) | +2.0 (+0 to +5) | +6.0 / +5.0 | -7.1 / +2.4 | +3.4 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | -1.0 / +2.1 |
| layer_note against star_described | +2.0 (-3 to +7) | -3.0 (-7 to +0) | +8.0 / +6.0 | +2.4 / -7.1 | +1.7 / +0.0 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +2.1 / -3.1 |
| layer_note against star_note | +1.0 (-5 to +7) | -1.0 (-6 to +3) | +14.0 / +11.0 | -4.8 / -4.8 | +5.2 / +1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +1.1 / -1.1 |
| view_note against star_described | +2.0 (-3 to +8) | -4.0 (-8 to -1) | +7.0 / +5.0 | +2.4 / -7.1 | +1.7 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +2.0 / -4.1 |
| view_note against layer_note | +0.0 (-4 to +4) | -1.0 (-5 to +2) | -1.0 / -1.0 | +0.0 / +0.0 | +0.0 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.0 / -1.0 |
| layer_ontology against layer_note | -7.0 (-14 to -1) | -1.0 (-5 to +3) | -5.0 / -4.0 | -2.4 / +4.8 | -10.3 / -5.2 | points that way, not proven | five points or less in one count; range of judge A holds zero; known and unseen differ | -7.4 / -1.1 |
| layer_text against layer_note | +1.0 (-4 to +6) | -1.0 (-5 to +3) | +1.0 / +2.0 | +7.1 / +4.8 | -3.4 / -5.2 | a draw | five points or less in one count; range of judge A holds zero; known and unseen differ | +1.1 / -1.1 |
| view_from_extras against view_note | -1.0 (-5 to +3) | +0.0 (-4 to +4) | +4.0 / +1.0 | +2.4 / +2.4 | -3.4 / -1.7 | a draw | five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ | +0.0 / +1.0, a draw |


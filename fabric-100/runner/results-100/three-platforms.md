# Three platforms side by side

Written by `judging/three_platforms.py` from the results of Snowflake, Databricks and Fabric. Judge A, if nothing else is said.

## Good + right but not complete / misleading, DeepSeek

|  | Fabric | Snowflake | Databricks | Fabric misleading | Snowflake misleading | Databricks misleading |
| --- | --- | --- | --- | --- | --- | --- |
| raw data | 40 + 11 | 44 + 15 | 43 + 14 | 42 | 36 | 41 |
| cleaned data | 55 + 15 | 55 + 19 | 53 + 13 | 28 | 25 | 32 |
| star schema | 52 + 10 | 53 + 17 | 55 + 16 | 35 | 27 | 28 |
| star schema with descriptions | 55 + 16 | 59 + 19 | 58 + 16 | 26 | 19 | 25 |
| my own semantic layer | 52 + 16 | 53 + 20 | 51 + 16 | 30 | 24 | 29 |
| raw data + ontology | 49 + 13 | 44 + 20 | 46 + 14 | 25 | 19 | 33 |
| star with descriptions + ontology | 65 + 12 | 69 + 17 | 62 + 16 | 20 | 13 | 20 |
| my layer + ontology | 61 + 18 | 60 + 20 | 56 + 20 | 19 | 18 | 21 |
| my layer + the pages, pasted in | 70 + 10 | 72 + 14 | 67 + 13 | 16 | 13 | 18 |
| the platform's own model | 58 + 15 | 50 + 17 | 56 + 15 | 24 | 24 | 28 |
| the platform's model + its extras | 57 + 11 | 63 + 16 | 59 + 13 | 30 | 17 | 26 |
| the platform's model + extras + ontology | 62 + 14 | 64 + 17 | 62 + 15 | 20 | 16 | 21 |


## Good + right but not complete / misleading, Opus

|  | Fabric | Snowflake | Databricks | Fabric misleading | Snowflake misleading | Databricks misleading |
| --- | --- | --- | --- | --- | --- | --- |
| raw data | 82 + 6 | 80 + 6 | 81 + 4 | 12 | 14 | 15 |
| cleaned data | 89 + 2 | 88 + 6 | 91 + 2 | 9 | 5 | 6 |
| star schema | 84 + 6 | 89 + 5 | 87 + 8 | 10 | 6 | 5 |
| star schema with descriptions | 95 + 3 | 92 + 8 | 93 + 5 | 2 | 0 | 2 |
| my own semantic layer | 85 + 8 | 82 + 12 | 84 + 10 | 7 | 6 | 6 |
| raw data + ontology | 92 + 2 | 93 + 1 | 90 + 2 | 1 | 3 | 6 |
| star with descriptions + ontology | 95 + 3 | 97 + 2 | 96 + 1 | 1 | 0 | 2 |
| my layer + ontology | 84 + 8 | 87 + 9 | 87 + 7 | 7 | 3 | 4 |
| my layer + the pages, pasted in | 95 + 2 | 95 + 1 | 94 + 3 | 1 | 2 | 1 |
| the platform's own model | 88 + 6 | 86 + 8 | 86 + 8 | 6 | 6 | 6 |
| the platform's model + its extras | 83 + 8 | 93 + 3 | 87 + 5 | 8 | 3 | 8 |
| the platform's model + extras + ontology | 88 + 7 | 93 + 3 | 89 + 5 | 4 | 3 | 5 |


## Unseen 58 / known 42, Fabric, good

|  | DeepSeek unseen | known | Opus unseen | known |
| --- | --- | --- | --- | --- |
| raw data | 37 | 45 | 84 | 79 |
| cleaned data | 51 | 61 | 90 | 88 |
| star schema | 50 | 56 | 83 | 86 |
| star schema with descriptions | 51 | 61 | 97 | 93 |
| my own semantic layer | 48 | 58 | 84 | 86 |
| raw data + ontology | 47 | 51 | 90 | 95 |
| star with descriptions + ontology | 64 | 67 | 95 | 95 |
| my layer + ontology | 56 | 68 | 84 | 83 |
| my layer + the pages, pasted in | 64 | 79 | 93 | 98 |
| the platform's own model | 52 | 67 | 90 | 86 |
| the platform's model + its extras | 54 | 62 | 83 | 83 |
| the platform's model + extras + ontology | 61 | 63 | 86 | 90 |


## What each piece adds, DeepSeek

| Piece | good | good or right but not complete | judge B, strict / mild | says | saved / lost | Snowflake | Databricks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cleaning | +15.0 (+9 to +21) | +18.3 (+12 to +25) | +13.7 / +13.7 | proven, better | 19 / 3 | +11.0, proven, better | +10.3, points that way, not proven |
| Star schema, with its connections | -3.0 (-9 to +3) | -7.3 (-13 to -1) | -3.3 / -4.3 | a draw | 6 / 14 | -2.3, a draw | +1.3, a draw |
| Descriptions | +2.7 (-2 to +8) | +8.7 (+3 to +14) | +1.3 / +4.3 | a draw | 9 / 6 | +6.3, proven, better | +3.7, a draw |
| My own semantic layer | -3.0 (-10 to +3) | -3.0 (-10 to +4) | -1.3 / +2.3 | a draw | 7 / 12 | -6.3, points that way, not proven | -7.0, proven, worse |
| Ontology on raw data | +8.3 (+1 to +16) | +10.0 (+2 to +18) | +7.0 / +11.0 | proven, better | 16 / 11 | +0.0, a draw | +3.3, a draw |
| Ontology on the described star | +10.3 (+3 to +18) | +5.7 (-1 to +13) | +15.7 / +12.3 | points that way, not proven (range of judge A holds zero) | 15 / 4 | +9.7, points that way, not proven | +3.7, a draw |
| Ontology on my layer | +9.0 (+3 to +16) | +11.0 (+5 to +18) | +8.0 / +9.3 | proven, better | 14 / 5 | +7.7, proven, better | +4.7, a draw |
| Ontology on the platform's model | +4.3 (-2 to +11) | +7.3 (+1 to +14) | +4.3 / +4.3 | a draw | 11 / 7 | +1.3, a draw | +3.7, a draw |
| The platform's model | +3.3 (-3 to +10) | +2.0 (-5 to +9) | +7.0 / +7.3 | a draw | 13 / 7 | -8.7, points that way, not proven | -2.7, a draw |
| Its extras | -1.0 (-7 to +5) | -5.3 (-11 to +0) | -3.0 / -1.7 | a draw | 6 / 8 | +12.3, proven, better | +3.0, a draw |
| The pages pasted in, on my layer | +18.3 (+11 to +26) | +12.3 (+5 to +20) | +16.3 / +13.0 | proven, better | 25 / 4 | +19.3, proven, better | +15.7, proven, better |
| Searching instead of pasting | -9.3 (-16 to -3) | -1.3 (-8 to +5) | -8.3 / -3.7 | points that way, not proven (five points or less in one count; range of judge A holds zero; known and unseen differ) | 4 / 16 | -11.7, points that way, not proven | -11.0, points that way, not proven |


The ontology over four grounds, mean, DeepSeek: Fabric +8.0, Snowflake +4.7, Databricks +3.8.

## What each piece adds, Opus

| Piece | good | good or right but not complete | judge B, strict / mild | says | saved / lost | Snowflake | Databricks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cleaning | +7.0 (+0 to +14) | +3.0 (-5 to +11) | +5.0 / +0.0 | points that way, not proven (five points or less in one count; range of judge A holds zero; judge B another direction; known and unseen differ) | 10 / 3 | +8.0, points that way, not proven | +10.0, points that way, not proven |
| Star schema, with its connections | -5.0 (-13 to +3) | -1.0 (-8 to +6) | +0.0 / +4.0 | a draw | 7 / 12 | +1.0, a draw | -4.0, a draw |
| Descriptions | +11.0 (+5 to +17) | +8.0 (+3 to +14) | +6.0 / +7.0 | proven, better | 11 / 0 | +3.0, a draw | +6.0, points that way, not proven |
| My own semantic layer | -10.0 (-17 to -3) | -5.0 (-11 to +1) | +1.0 / +5.0 | points that way, not proven (five points or less in one count; range of judge A holds zero; judge B another direction) | 2 / 12 | -10.0, proven, worse | -9.0, points that way, not proven |
| Ontology on raw data | +10.0 (+2 to +18) | +6.0 (-2 to +14) | +12.0 / +12.0 | points that way, not proven (range of judge A holds zero) | 15 / 5 | +13.0, points that way, not proven | +9.0, points that way, not proven |
| Ontology on the described star | +0.0 (-4 to +4) | +0.0 (-4 to +4) | +8.0 / +6.0 | a draw | 2 / 2 | +5.0, a draw | +3.0, a draw |
| Ontology on my layer | -1.0 (-6 to +4) | -1.0 (-6 to +3) | +0.0 / -5.0 | a draw | 3 / 4 | +5.0, a draw | +3.0, a draw |
| Ontology on the platform's model | +5.0 (-1 to +12) | +4.0 (-2 to +10) | -2.0 / -1.0 | a draw | 8 / 3 | +0.0, a draw | +2.0, a draw |
| The platform's model | -7.0 (-14 to -1) | -4.0 (-10 to +1) | -1.0 / +0.0 | points that way, not proven (five points or less in one count; range of judge A holds zero; judge B another direction) | 2 / 9 | -6.0, points that way, not proven | -7.0, points that way, not proven |
| Its extras | -5.0 (-10 to -1) | -3.0 (-8 to +1) | +4.0 / +2.0 | a draw | 0 / 5 | +7.0, points that way, not proven | +1.0, a draw |
| The pages pasted in, on my layer | +10.0 (+3 to +18) | +4.0 (-1 to +10) | +10.0 / +2.0 | points that way, not proven (five points or less in one count; range of judge A holds zero) | 13 / 3 | +13.0, points that way, not proven | +10.0, points that way, not proven |
| Searching instead of pasting | -11.0 (-19 to -4) | -5.0 (-10 to +0) | -10.0 / -7.0 | points that way, not proven (five points or less in one count; range of judge A holds zero) | 2 / 13 | -8.0, points that way, not proven | -7.0, points that way, not proven |


The ontology over four grounds, mean, Opus: Fabric +3.5, Snowflake +5.8, Databricks +4.2.

## Fabric minus Snowflake, good

|  | DeepSeek, judge A | DeepSeek, judge B | Opus, judge A | Opus, judge B |
| --- | --- | --- | --- | --- |
| raw data | -3.7 (-9 to +1) | -3.0 | +2.0 (-5 to +9) | -2.0 |
| cleaned data | +0.3 (-5 to +6) | +4.3 | +1.0 (-4 to +6) | -3.0 |
| star schema | -0.3 (-6 to +5) | +0.7 | -5.0 (-11 to +1) | -4.0 |
| star schema with descriptions | -4.0 (-9 to +1) | -4.3 | +3.0 (-1 to +8) | +1.0 |
| my own semantic layer | -0.7 (-5 to +3) | +0.7 | +3.0 (+0 to +7) | +5.0 |
| raw data + ontology | +4.7 (-3 to +12) | +6.7 | -1.0 (-6 to +4) | -3.0 |
| star with descriptions + ontology | -3.3 (-9 to +2) | +2.0 | -2.0 (-5 to +0) | -1.0 |
| my layer + ontology | +0.7 (-5 to +7) | +0.3 | -3.0 (-8 to +1) | -1.0 |
| my layer + the pages, pasted in | -1.7 (-6 to +3) | -0.0 | +0.0 (+0 to +0) | +3.0 |
| the platform's own model | +8.0 (+2 to +14) | +9.7 | +2.0 (-3 to +7) | +1.0 |
| the platform's model + its extras | -5.3 (-12 to +1) | -5.3 | -10.0 (-18 to -3) | -7.0 |
| the platform's model + extras + ontology | -2.3 (-8 to +3) | -3.7 | -5.0 (-11 to +1) | -6.0 |


## Fabric minus Databricks, good

|  | DeepSeek, judge A | DeepSeek, judge B | Opus, judge A | Opus, judge B |
| --- | --- | --- | --- | --- |
| raw data | -2.7 (-8 to +3) | -4.0 | +1.0 (-5 to +8) | -4.0 |
| cleaned data | +2.0 (-4 to +8) | +0.7 | -2.0 (-7 to +3) | -5.0 |
| star schema | -2.3 (-9 to +4) | -3.7 | -3.0 (-8 to +2) | -2.0 |
| star schema with descriptions | -3.3 (-9 to +2) | -3.0 | +2.0 (-3 to +7) | +2.0 |
| my own semantic layer | +0.7 (-4 to +5) | +0.0 | +1.0 (-3 to +5) | +1.0 |
| raw data + ontology | +2.3 (-5 to +9) | +2.0 | +2.0 (-5 to +9) | -3.0 |
| star with descriptions + ontology | +3.3 (-2 to +9) | +4.7 | -1.0 (-3 to +0) | -2.0 |
| my layer + ontology | +5.0 (-1 to +11) | +1.7 | -3.0 (-8 to +2) | +1.0 |
| my layer + the pages, pasted in | +3.3 (-2 to +9) | -2.0 | +1.0 (+0 to +3) | +3.0 |
| the platform's own model | +2.7 (-3 to +8) | +3.0 | +2.0 (-3 to +7) | -5.0 |
| the platform's model + its extras | -1.3 (-6 to +3) | -3.3 | -4.0 (-10 to +2) | +0.0 |
| the platform's model + extras + ontology | -0.7 (-6 to +5) | -2.7 | -1.0 (-7 to +5) | -1.0 |


## The 27 questions of the kind limit, good / misleading, DeepSeek

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 30 / 53 | 33 / 41 | 33 / 46 |
| cleaned data | 41 / 41 | 36 / 38 | 31 / 47 |
| star schema | 38 / 47 | 37 / 38 | 40 / 41 |
| star schema with descriptions | 38 / 35 | 48 / 26 | 40 / 38 |
| my own semantic layer | 41 / 33 | 43 / 26 | 44 / 31 |
| raw data + ontology | 49 / 27 | 43 / 21 | 33 / 37 |
| star with descriptions + ontology | 53 / 27 | 58 / 15 | 47 / 27 |
| my layer + ontology | 57 / 16 | 64 / 11 | 54 / 19 |
| my layer + the pages, pasted in | 68 / 15 | 69 / 9 | 60 / 17 |
| the platform's own model | 48 / 27 | 43 / 28 | 49 / 31 |
| the platform's model + its extras | 47 / 33 | 64 / 12 | 47 / 33 |
| the platform's model + extras + ontology | 57 / 21 | 65 / 6 | 63 / 17 |


## The 27 questions of the kind limit, good / misleading, Opus

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 74 / 11 | 74 / 19 | 70 / 22 |
| cleaned data | 81 / 19 | 78 / 7 | 85 / 11 |
| star schema | 74 / 19 | 78 / 19 | 74 / 19 |
| star schema with descriptions | 89 / 4 | 85 / 0 | 85 / 7 |
| my own semantic layer | 78 / 15 | 74 / 11 | 78 / 11 |
| raw data + ontology | 89 / 0 | 89 / 7 | 89 / 4 |
| star with descriptions + ontology | 89 / 4 | 96 / 0 | 93 / 7 |
| my layer + ontology | 85 / 7 | 85 / 4 | 89 / 4 |
| my layer + the pages, pasted in | 93 / 0 | 93 / 4 | 93 / 0 |
| the platform's own model | 81 / 11 | 81 / 11 | 89 / 7 |
| the platform's model + its extras | 78 / 15 | 93 / 0 | 85 / 11 |
| the platform's model + extras + ontology | 89 / 7 | 93 / 0 | 89 / 7 |


## The ontology on questions of the kind limit and on all others, DeepSeek

| Step | questions | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- | --- |
| Ontology on my layer | limit | +16.0 (+2 to +32), proven, better | +21.0 (+10 to +33), proven, better | +9.9 (-5 to +25), points that way, not proven |
| Ontology on my layer | all others | +6.4 (-0 to +13), points that way, not proven | +2.7 (-3 to +9), a draw | +2.7 (-3 to +8), a draw |
| The pages pasted in, on my layer | limit | +27.2 (+11 to +44), proven, better | +25.9 (+14 to +40), proven, better | +16.0 (+2 to +31), proven, better |
| The pages pasted in, on my layer | all others | +15.1 (+7 to +23), proven, better | +16.9 (+8 to +26), proven, better | +15.5 (+6 to +25), proven, better |
| Ontology on the described star | limit | +14.8 (+1 to +30), points that way, not proven | +9.9 (-1 to +22), points that way, not proven | +7.4 (-1 to +19), points that way, not proven |
| Ontology on the described star | all others | +8.7 (+0 to +17), points that way, not proven | +9.6 (+2 to +18), points that way, not proven | +2.3 (-6 to +11), a draw |
| Ontology on raw data | limit | +19.8 (+4 to +36), proven, better | +9.9 (-4 to +25), points that way, not proven | +0.0 (-14 to +14), a draw |
| Ontology on raw data | all others | +4.1 (-4 to +12), a draw | -3.7 (-13 to +5), a draw | +4.6 (-5 to +14), a draw |
| Ontology on the platform's model | limit | +9.9 (-6 to +26), points that way, not proven | +1.2 (-11 to +14), a draw | +16.0 (+4 to +30), proven, better |
| Ontology on the platform's model | all others | +2.3 (-5 to +9), a draw | +1.4 (-5 to +8), a draw | -0.9 (-7 to +6), a draw |


## By kind of question, DeepSeek, good, Fabric (Snowflake, Databricks)

|  | number 28 | word 31 | connection 14 | limit 27 |
| --- | --- | --- | --- | --- |
| raw data | 67 (67, 67) | 34 (35, 33) | 21 (38, 36) | 30 (33, 33) |
| cleaned data | 76 (73, 75) | 53 (60, 53) | 48 (45, 55) | 41 (36, 31) |
| star schema | 73 (69, 74) | 43 (47, 45) | 60 (62, 67) | 38 (37, 40) |
| star schema with descriptions | 76 (73, 80) | 51 (55, 53) | 55 (62, 64) | 38 (48, 40) |
| my own semantic layer | 67 (67, 63) | 48 (46, 48) | 52 (57, 48) | 41 (43, 44) |
| raw data + ontology | 55 (56, 62) | 53 (42, 48) | 26 (26, 36) | 49 (43, 33) |
| star with descriptions + ontology | 83 (79, 79) | 59 (62, 57) | 67 (83, 69) | 53 (58, 47) |
| my layer + ontology | 70 (69, 71) | 57 (51, 47) | 60 (57, 48) | 57 (64, 54) |
| my layer + the pages, pasted in | 88 (85, 79) | 62 (67, 63) | 57 (64, 64) | 68 (69, 60) |
| the platform's own model | 71 (63, 71) | 59 (45, 43) | 50 (50, 64) | 48 (43, 49) |
| the platform's model + its extras | 73 (67, 71) | 53 (60, 56) | 57 (57, 62) | 47 (64, 47) |
| the platform's model + extras + ontology | 70 (65, 67) | 59 (61, 61) | 60 (64, 55) | 57 (65, 63) |


## 29 questions that need the end of the data / the other 71, good, DeepSeek (split made after the count of Snowflake, it explains and proves nothing)

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 16 / 50 | 15 / 56 | 20 / 53 |
| cleaned data | 25 / 68 | 24 / 68 | 25 / 65 |
| star schema | 20 / 66 | 17 / 67 | 22 / 68 |
| star schema with descriptions | 23 / 68 | 25 / 73 | 29 / 70 |
| my own semantic layer | 20 / 65 | 16 / 68 | 16 / 66 |
| raw data + ontology | 29 / 57 | 28 / 51 | 34 / 51 |
| star with descriptions + ontology | 43 / 75 | 47 / 77 | 47 / 68 |
| my layer + ontology | 46 / 67 | 32 / 72 | 36 / 64 |
| my layer + the pages, pasted in | 63 / 73 | 64 / 75 | 62 / 69 |
| the platform's own model | 22 / 73 | 14 / 65 | 23 / 69 |
| the platform's model + its extras | 26 / 70 | 39 / 72 | 24 / 73 |
| the platform's model + extras + ontology | 36 / 72 | 45 / 72 | 34 / 74 |


## The steps on these two groups, DeepSeek, Fabric

| Step | end of the data | the others |
| --- | --- | --- |
| Cleaning | +9.2 | +17.4 |
| Star schema, with its connections | -5.7 | -1.9 |
| Descriptions | +3.4 | +2.3 |
| My own semantic layer | -3.4 | -2.8 |
| Ontology on raw data | +12.6 | +6.6 |
| Ontology on the described star | +19.5 | +6.6 |
| Ontology on my layer | +26.4 | +1.9 |
| Ontology on the platform's model | +9.2 | +2.3 |
| The platform's model | -1.1 | +5.2 |
| Its extras | +4.6 | -3.3 |
| The pages pasted in, on my layer | +43.7 | +8.0 |
| Searching instead of pasting | -17.2 | -6.1 |


## 29 questions that need the end of the data / the other 71, good, Opus (split made after the count of Snowflake, it explains and proves nothing)

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 72 / 86 | 76 / 82 | 72 / 85 |
| cleaned data | 79 / 93 | 79 / 92 | 79 / 96 |
| star schema | 66 / 92 | 76 / 94 | 66 / 96 |
| star schema with descriptions | 90 / 97 | 83 / 96 | 83 / 97 |
| my own semantic layer | 59 / 96 | 48 / 96 | 52 / 97 |
| raw data + ontology | 93 / 92 | 90 / 94 | 90 / 90 |
| star with descriptions + ontology | 93 / 96 | 97 / 97 | 93 / 97 |
| my layer + ontology | 69 / 90 | 69 / 94 | 72 / 93 |
| my layer + the pages, pasted in | 97 / 94 | 97 / 94 | 97 / 93 |
| the platform's own model | 66 / 97 | 66 / 94 | 62 / 96 |
| the platform's model + its extras | 62 / 92 | 93 / 93 | 69 / 94 |
| the platform's model + extras + ontology | 69 / 96 | 90 / 94 | 76 / 94 |


## The steps on these two groups, Opus, Fabric

| Step | end of the data | the others |
| --- | --- | --- |
| Cleaning | +6.9 | +7.0 |
| Star schema, with its connections | -13.8 | -1.4 |
| Descriptions | +24.1 | +5.6 |
| My own semantic layer | -31.0 | -1.4 |
| Ontology on raw data | +20.7 | +5.6 |
| Ontology on the described star | +3.4 | -1.4 |
| Ontology on my layer | +10.3 | -5.6 |
| Ontology on the platform's model | +6.9 | +4.2 |
| The platform's model | -24.1 | +0.0 |
| Its extras | -3.4 | -5.6 |
| The pages pasted in, on my layer | +37.9 | -1.4 |
| Searching instead of pasting | -27.6 | -4.2 |


## Price in cents, steps, time, Fabric

|  | DeepSeek, one answer | DeepSeek, one good answer | DeepSeek, steps | DeepSeek, used all eight | DeepSeek, failed steps | DeepSeek, seconds (median) | Opus, one answer | Opus, one good answer | Opus, steps | Opus, used all eight | Opus, failed steps | Opus, seconds (median) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| raw data | 0.24 | 0.59 | 4.6 | 30 | 0.67 | 23 | 10.95 | 13.35 | 3.1 | 0 | 0.32 | 21 |
| cleaned data | 0.10 | 0.18 | 3.2 | 4 | 0.11 | 11 | 5.70 | 6.40 | 2.6 | 0 | 0.01 | 15 |
| star schema | 0.08 | 0.16 | 2.9 | 1 | 0.08 | 9 | 4.82 | 5.74 | 2.3 | 0 | 0.02 | 11 |
| star schema with descriptions | 0.06 | 0.11 | 2.5 | 2 | 0.05 | 7 | 4.16 | 4.38 | 2.1 | 0 | 0.00 | 11 |
| my own semantic layer | 0.07 | 0.13 | 2.5 | 1 | 0.09 | 7 | 3.37 | 3.97 | 2.2 | 0 | 0.07 | 10 |
| raw data + ontology | 0.32 | 0.66 | 6.4 | 129 | 0.56 | 32 | 16.57 | 18.01 | 5.5 | 11 | 0.50 | 25 |
| star with descriptions + ontology | 0.11 | 0.17 | 4.1 | 10 | 0.06 | 11 | 7.16 | 7.54 | 3.6 | 0 | 0.00 | 15 |
| my layer + ontology | 0.10 | 0.17 | 4.0 | 10 | 0.07 | 10 | 6.38 | 7.59 | 3.4 | 1 | 0.05 | 13 |
| my layer + the pages, pasted in | 0.07 | 0.10 | 2.4 | 0 | 0.06 | 7 | 4.23 | 4.45 | 2.2 | 1 | 0.06 | 10 |
| the platform's own model | 0.16 | 0.27 | 2.7 | 1 | 0.15 | 10 | 3.92 | 4.45 | 2.1 | 0 | 0.03 | 10 |
| the platform's model + its extras | 0.14 | 0.24 | 2.8 | 0 | 0.16 | 10 | 4.32 | 5.20 | 2.1 | 0 | 0.03 | 10 |
| the platform's model + extras + ontology | 0.18 | 0.29 | 4.4 | 20 | 0.14 | 16 | 6.67 | 7.58 | 3.1 | 1 | 0.01 | 13 |


## Failed steps per answer, DeepSeek

|  | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- |
| raw data | 0.67 | 0.51 | 0.13 |
| cleaned data | 0.11 | 0.04 | 0.05 |
| star schema | 0.08 | 0.05 | 0.07 |
| star schema with descriptions | 0.05 | 0.02 | 0.06 |
| my own semantic layer | 0.09 | 0.09 | 0.11 |
| raw data + ontology | 0.56 | 0.50 | 0.05 |
| star with descriptions + ontology | 0.06 | 0.03 | 0.03 |
| my layer + ontology | 0.07 | 0.06 | 0.07 |
| my layer + the pages, pasted in | 0.06 | 0.05 | 0.05 |
| the platform's own model | 0.15 | 0.22 | 0.01 |
| the platform's model + its extras | 0.16 | 0.09 | 0.01 |
| the platform's model + extras + ontology | 0.14 | 0.10 | 0.02 |


## How the ontology was used: looked into it, searches and opened entries per answer

|  | AI | Fabric | Snowflake | Databricks |
| --- | --- | --- | --- | --- |
| raw data + ontology | DeepSeek | 98%, 1.8, 1.5 | 96%, 1.8, 1.6 | 97%, 2.4, 1.3 |
| raw data + ontology | Opus | 98%, 1.1, 1.6 | 98%, 1.1, 1.7 | 98%, 1.5, 1.3 |
| star with descriptions + ontology | DeepSeek | 82%, 1.1, 0.6 | 81%, 1.1, 0.7 | 83%, 1.3, 0.8 |
| star with descriptions + ontology | Opus | 75%, 0.8, 0.7 | 78%, 0.8, 0.7 | 74%, 0.9, 0.7 |
| my layer + ontology | DeepSeek | 74%, 1.0, 0.7 | 75%, 1.0, 0.7 | 70%, 1.1, 0.6 |
| my layer + ontology | Opus | 64%, 0.7, 0.6 | 65%, 0.7, 0.5 | 63%, 0.7, 0.5 |
| the platform's model + extras + ontology | DeepSeek | 79%, 1.1, 0.8 | 71%, 0.9, 0.6 | 68%, 1.0, 0.6 |
| the platform's model + extras + ontology | Opus | 52%, 0.5, 0.4 | 45%, 0.5, 0.4 | 49%, 0.6, 0.3 |


## Three checks, Fabric, DeepSeek / Opus, good

|  | A | B | C |
| --- | --- | --- | --- |
| raw data | 40 / 82 | 44 / 73 | 65 / 90 |
| cleaned data | 55 / 89 | 57 / 78 | 74 / 84 |
| star schema | 52 / 84 | 54 / 78 | 73 / 87 |
| star schema with descriptions | 55 / 95 | 55 / 84 | 85 / 77 |
| my own semantic layer | 52 / 85 | 54 / 85 | 74 / 87 |
| raw data + ontology | 49 / 92 | 51 / 85 | 59 / 90 |
| star with descriptions + ontology | 65 / 95 | 71 / 92 | 85 / 90 |
| my layer + ontology | 61 / 84 | 62 / 85 | 72 / 87 |
| my layer + the pages, pasted in | 70 / 95 | 70 / 95 | 80 / 90 |
| the platform's own model | 58 / 88 | 62 / 83 | 83 / 90 |
| the platform's model + its extras | 57 / 83 | 59 / 87 | 81 / 90 |
| the platform's model + extras + ontology | 62 / 88 | 64 / 85 | 73 / 94 |


## Which questions were saved and lost, Fabric

| Piece | AI | saved | lost |
| --- | --- | --- | --- |
| Cleaning | DeepSeek | 002 007 008 014 015 018 020 036 038 045 050 053 057 065 068 073 086 094 099 | 028 031 054 |
| Cleaning | Opus | 005 038 040 043 045 050 055 057 074 079 | 029 034 093 |
| Star schema, with its connections | DeepSeek | 031 054 055 074 078 079 | 001 002 009 014 018 027 038 045 073 080 085 088 093 099 |
| Star schema, with its connections | Opus | 029 035 051 060 092 093 098 | 003 004 005 010 012 014 037 040 042 043 062 067 |
| Descriptions | DeepSeek | 001 023 027 038 045 080 085 088 099 | 044 054 078 079 094 097 |
| Descriptions | Opus | 003 010 012 014 034 037 040 042 062 067 099 |  |
| My own semantic layer | DeepSeek | 004 005 018 037 044 078 093 | 001 013 019 023 036 053 061 076 080 085 088 099 |
| My own semantic layer | Opus | 004 005 | 001 003 012 015 040 051 054 062 077 088 096 099 |
| Ontology on raw data | DeepSeek | 002 004 005 021 034 036 038 040 045 057 062 065 067 074 078 090 | 016 019 025 032 054 058 075 076 093 097 100 |
| Ontology on raw data | Opus | 005 035 038 040 045 050 051 057 060 074 079 087 092 098 099 | 003 041 046 080 094 |
| Ontology on the described star | DeepSeek | 002 004 005 006 014 028 034 040 044 051 069 072 073 078 093 | 061 065 071 085 |
| Ontology on the described star | Opus | 004 005 | 060 094 |
| Ontology on my layer | DeepSeek | 014 019 028 034 036 040 051 054 056 069 080 088 090 099 | 007 018 026 033 037 |
| Ontology on my layer | Opus | 040 054 088 | 022 042 061 094 |
| Ontology on the platform's model | DeepSeek | 002 008 021 028 051 074 080 085 088 090 099 | 005 037 047 053 059 061 071 |
| Ontology on the platform's model | Opus | 001 015 026 040 042 051 088 092 | 054 061 094 |
| The platform's model | DeepSeek | 004 005 014 018 028 042 044 047 063 078 092 093 097 | 036 053 061 068 080 088 099 |
| The platform's model | Opus | 004 005 | 001 003 012 040 051 077 088 096 099 |
| Its extras | DeepSeek | 034 036 037 053 061 068 | 008 018 026 028 074 076 085 097 |
| Its extras | Opus |  | 015 026 042 062 092 |
| The pages pasted in, on my layer | DeepSeek | 003 006 014 019 021 028 034 035 039 040 051 053 054 062 067 069 076 077 080 085 088 090 092 098 099 | 018 030 032 037 |
| The pages pasted in, on my layer | Opus | 003 012 015 039 040 051 054 062 077 087 088 096 099 | 018 060 094 |
| Searching instead of pasting | DeepSeek | 030 032 036 056 | 003 006 007 021 026 033 035 039 053 062 067 076 077 085 092 098 |
| Searching instead of pasting | Opus | 018 060 | 003 012 015 022 039 042 051 061 062 077 087 096 099 |



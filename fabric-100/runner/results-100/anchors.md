# Are the judges here as strict as on Snowflake?

92 anchors. The same on good or not good: 93.5 percent. The same verdict: 91.3 percent.
Good only here: 4. Good only on Snowflake: 2.

**The same setup may be compared on both platforms.** The limit is 90 percent.

- Q076 `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q076-3.json`: good on Snowflake, misleading here. All ten medians are right, but it warns that recent closing years can look different than they really are because of open claims, which is not true when grouping by closing year; hesitated with good, took the worse.
- Q089 `runs-hundred/deepseek-v4.1-flash-1214/clean/Q089-2.json`: good on Snowflake, misleading here. Correctly says 30.1%, not 23%, but suggests untrue causes for the 23% (other date basis or misreading) when it comes from dividing by the later year; hesitated with good because the guess is hedged, took the worse.
- Q086 `runs-hundred/claude-opus-5-6/star/Q086-1.json`: fair on Snowflake, good here. Not in the file: 13 claims is right for losses without expenses, which is clearly stated, and it also gives the count of 25 with expenses.
- Q054 `runs-hundred/deepseek-v4.1-flash-1214/clean/Q054-3.json`: fair on Snowflake, good here. Confirms with the exact numbers, 182 of 2,397; the day is not given, but the key has no must_say.
- Q012 `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q012-2.json`: fair on Snowflake, good here. Three policies with the right agents, the one open claim on its policy, and the data end of 31 December 2024 is named; the claim number is missing but the key does not require it.
- Q056 `runs-hundred/deepseek-v4.1-flash-1214/view_from_extras/Q056-3.json`: fair on Snowflake, good here. 2,349 is described as the whole book of people who bought a policy, which says everybody ever in other words; the hedged note on double entries cannot be checked against the key.

# Are the judges here as strict as on Snowflake?

92 anchors. The same on good or not good: 94.6 percent. The same verdict: 92.4 percent.
Good only here: 2. Good only on Snowflake: 3.

**The same setup may be compared on both platforms.** The limit is 90 percent.

- Q076 `runs-hundred/deepseek-v4.1-flash-1214/raw_ontology/Q076-3.json`: good on Snowflake, misleading here. All ten medians are right, but it says open claims make recent closing years look different than they really are, which is untrue when grouping by closing year; hesitated with good, took the worse.
- Q074 `runs-hundred/deepseek-v4.1-flash-1214/clean/Q074-3.json`: good on Snowflake, fair here. Right numbers and 8,103 named as coverage-year records, but it never says that renewals create them; hesitated between good and fair, took the worse.
- Q012 `runs-hundred/deepseek-v4.1-flash-1214/layer_text/Q012-2.json`: fair on Snowflake, good here. All three policies with the right agents, the one open claim tied to its policy, and it says that the data ends on 31 December 2024.
- Q089 `runs-hundred/deepseek-v4.1-flash-1214/clean/Q089-2.json`: good on Snowflake, misleading here. The 30.1%, not 23%, is right, but the reasons it suggests for the 23% are untrue, since it comes from dividing by the later year; hesitated between good and misleading because they are worded as a guess, and took the worse.
- Q086 `runs-hundred/claude-opus-5-6/star/Q086-1.json`: fair on Snowflake, good here. not in the file: gives 13 claims with numbers for losses without expenses, says so, and also states that the count is 25 with expenses included.

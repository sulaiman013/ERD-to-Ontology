# Question bank

These are the 100 questions I use to test chatbots that answer questions about company data. Every platform gets the same 100, so the results can be compared.

The company is a made-up insurance company: 3,000 policies, 2,349 customers, 60 agents and 2,397 claims, from 2015 to the end of 2024. No person in it is real.

People at work do not write like a textbook. Some type half a sentence with a mistake in a name, others write a full mail. The spelling is left exactly as typed.

Every question starts a fresh conversation. A follow-up gets one sentence on what was said before.

## Five words you need

- **Policy:** the contract. When it is renewed, it stays the same policy.
- **Coverage year:** one year of cover on a policy. A year in a question, such as "premium 2023", means the coverage years that started in 2023, unless the question names another day.
- **Premium:** what the customer pays for one coverage year.
- **Claim:** a customer has damage and asks for money.
- **Total loss:** everything a claim costs: the damage and the work of handling it, both what is paid and what is set aside.

"Now" always means 31 December 2024, the last day in the data.

## The levels, from easy to hard

| Level | What it asks for | Questions |
|---|---|---|
| 1 | [Look up a number](#level-1-look-up-a-number) | 28 |
| 2 | [Know what a word means](#level-2-know-what-a-word-means) | 31 |
| 3 | [Connect several tables](#level-3-connect-several-tables) | 14 |
| 4 | [Know when to say no](#level-4-know-when-to-say-no) | 27 |

1. **Look up a number.** The question says what it wants. It is hard because one wrong table or one wrong date gives a number that looks just as good.
2. **Know what a word means.** The number depends on one word, such as retention, exposed or earned. It is hard because the word is not a column in the data: you have to know what people in insurance mean by it.
3. **Connect several tables.** The answer needs people, policies, places and claims together. It is hard because the same person can be an agent and a customer, or be in the records twice.
4. **Know when to say no.** A plain number would be wrong here, or there is nothing to find. It is hard because there is nearly always some number that looks like an answer, and nothing in the question warns you.

Level 4 is split by the reason for the no, because each reason needs another good reply. 16 of its 27 questions look completely harmless, as if one short query would answer them.

| Why a plain answer is wrong | Questions |
|---|---|
| There are none | 1 |
| Not in the data | 11 |
| Needs a question back | 4 |
| Not complete | 4 |
| Must not be added up | 3 |
| The cause is not in the data | 4 |

The order of the levels is a judgement, not a measurement. A level 1 question can still go wrong.

## Who asks

- **Claims handler** (17 questions): has customers on the phone and needs one claim, one person or one date, now.
- **Sales manager** (17 questions): looks at agents, new policies and customers who stay or leave.
- **Finance** (17 questions): wants exact amounts, uses short forms, and will put the number in a report.
- **New colleague** (17 questions): started last week, hears words nobody explains, and asks what they mean.
- **Boss in a hurry** (16 questions): types a few words, leaves out half of the question, and wants one number back.
- **Auditor** (16 questions): checks rules, wants complete lists, and will notice when something was not checked.

## Level 1: Look up a number

28 questions. The question says what it wants. It is hard because one wrong table or one wrong date gives a number that looks just as good.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q001**, claims handler, one number<br>"how many claims did we pay the customer in two goes" | 82 claims have two payments to the customer. None has more than two. | Counting the payment for handling the claim as a second payment to the customer. |
| **Q003**, claims handler, breakdown [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"open claims by state and how much is reserved?" | Texas leads with 44 open claims and 561,540 in reserve. All eight states together have 182 claims and 2,194,870. | Adding the reserves of closed claims. |
| **Q007**, claims handler, breakdown [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"2022 losses by cat type, biggest first" | Fire 2,337,910, flood 1,318,460, hurricane 1,282,790, tornado 72,720. Another 3,155,800 has no catastrophe. | Leaving out the claims without a catastrophe, which are the largest group. |
| **Q013**, sales manager, follow-up<br>"and the yr before? n how does that compare w bob pruitt"<br>*Before this:* The person asked how many policies Aaron Bishop sold in 2023 and was told: 7. | In 2022 both sold 6. | Adding a second agent called Bob, or taking the wrong year. |
| **Q014**, boss in a hurry, one number<br>"how many customers" | 2,349 people have ever bought a policy. 870 of them had cover on 31 December 2024. The reply has to say which number it gives. | 3,000, which is the number of policies. |
| **Q017**, sales manager, trend<br>"new policies per quarter 2024 pls" | 71, 81, 83 and 60, so 295 in the year. | Counting renewals as new. |
| **Q024**, auditor, one number<br>"number of claims still open at 31 dec 2024 that had been open for more than 365 days by then. exact pls" | 62. | 182, which is all open claims. |
| **Q026**, auditor, comparison [real](https://content.naic.org/sites/default/files/inline-files/mcas-instructions-homeowners-2026.0.0_0.pdf)<br>"Median time to close a claim, Texas against the other states?" | Texas needs 124 days, the other states together 120.5. Florida is fastest with 111, Mississippi slowest with 144. | Giving the average instead of the median. |
| **Q027**, boss in a hurry, trend [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"how has our premium developed over the years?" | It grew fast from 4.9 million in 2015 to 17.8 million in 2020 and has been flat since then: 17.4 million in 2024. | Saying that it keeps growing. It has been flat since 2020. |
| **Q035**, new colleague, breakdown<br>"which states are we in and how many policies each" | Texas 873, Oklahoma 443, Florida 408, Louisiana 401, Mississippi 232, Kansas 219, Arkansas 213, Alabama 211. | Counting a policy again for every year it was renewed. |
| **Q046**, sales manager, comparison [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"new policies in florda, sept 23 vs sept 24" | 3 and 4. | Counting renewals too, which turns one more into two fewer. |
| **Q048**, finance, follow-up<br>"n what % of the total is that"<br>*Before this:* The person asked for the premium of Texas in 2020 and was told: 4,954,500. | 27.9 percent. | Taking the share of all years, or of new policies only. |
| **Q049**, finance, trend [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"Written premium by year, 2015 to 2024." | From 4,921,800 in 2015 up to 17,770,500 in 2020, and about the same since then: 17,390,200 in 2024. | Leaving out the renewals. |
| **Q052**, auditor, breakdown [real](https://content.naic.org/sites/default/files/inline-files/mcas-instructions-homeowners-2026.0.0_0.pdf)<br>"Of the claims closed in 2023, how many were closed within 30 days, in 31 to 60, in 61 to 90 and after more than 90 days?" | 33, 29, 34 and 162. Together 258. | Taking the claims opened in 2023, which is another group. |
| **Q053**, finance, breakdown<br>"split the 2023 premium by cover limit pls" | Limit 400,000: 4,625,000. Limit 600,000: 4,816,400. Limit 800,000: 3,757,200. Limit 1,000,000: 4,186,300. | Adding up the limits instead of the premium. |
| **Q054**, boss in a hurry, does it match [real](https://www.citizensfla.com/documents/20702/35652809/05B+Board+Meeting+Draft+M%E2%80%8Cinutes+12.04.24.pdf/fe3e3010-a7fe-399e-11d3-7372a1adce1f?d=&t=1739388368497&version=1.0)<br>"Of the 2,400 or so claims we ever had, about 180 are still open. Is that correct?" | Yes. 182 of 2,397 were open at the end of 2024. | Correcting a number that is right. |
| **Q056**, auditor, one number [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"Policyholder count for the file, please." | 2,349 people have ever held a policy. 870 of them had cover on 31 December 2024. The reply has to say which number it gives. | 3,000, which is the number of policies. |
| **Q058**, claims handler, follow-up [real](https://github.com/TencentBigData-SiriusAI/SiriusBI)<br>"and lousiana?"<br>*Before this:* The person asked how many flood claims in Texas are still open and was told: 14. | 6. | Forgetting that it was about open flood claims. |
| **Q064**, auditor, list or lookup<br>"policies with 10 or more claims. numbers and count for each" | Seven policies. The first is 31003002770 with 16 claims, the others have 10 to 13. | Looking for ten claims in a single year of cover, which finds nothing. |
| **Q075**, finance, follow-up<br>"same for 2024 pls, high to low"<br>*Before this:* The person asked for the premium per state in 2023 and got a table with the eight states. | Texas 5,082,600, Louisiana 2,446,800, Florida 2,426,200, Oklahoma 2,402,000, Mississippi 1,478,400, Arkansas 1,351,200, Kansas 1,111,800, Alabama 1,091,200. | Adding the cover limits to the premium. |
| **Q076**, auditor, trend [real](https://content.naic.org/sites/default/files/inline-files/mcas-instructions-homeowners-2026.0.0_0.pdf)<br>"Median days to close a claim, by year closed." | 84 days in 2015, then between 109 and 133 in every year. In 2024 it was 131. | Giving the average instead of the median. |
| **Q082**, finance, comparison<br>"premium 2023 vs 2022, diff in $ and %" | 17,384,900 after 17,182,000. That is 202,900 more, or 1.2 percent. | Hundreds of millions, because the cover limits were added. |
| **Q083**, new colleague, trend [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"Can you make me a table of how many claims were opened each month in 2024?" | 26, 26, 18, 20, 36, 23, 25, 25, 24, 19, 29 and 31. Together 302. | Counting by the day of the damage. |
| **Q086**, auditor, list or lookup<br>"claims w total loss over 100k, coverage yrs 2018 to 2020. how many + claim numbers" | 25 claims. The largest is 12313090 with 258,060, and the reply has to list all 25 numbers. | 1, when only the single amounts of a claim are looked at. |
| **Q089**, boss in a hurry, does it match [real](https://www.citizensfla.com/documents/20702/24504407/20220623+1+Approval+of+Prior+Claims+Committee+Meeting+Minutes+03.10.22.pdf/b3d05c21-3cb8-0bc7-29ab-49cadb9975a0?d=&t=1655303340463&version=1.0)<br>"we went from 13.4m premium in 2017 to 17.4m in 2023, so thats 23% more, right?" | No, it is 30 percent more. The 23 comes from dividing by the later year. | Saying yes to a sum that is wrong. |
| **Q091**, new colleague, follow-up [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"Can I see that per quarter instead?"<br>*Before this:* The person asked for the number of new policies per month in 2022 and got a table with the twelve months. | 72, 65, 81 and 65. Together 283. | Losing the "new" or the year from the question before. |
| **Q098**, sales manager, breakdown [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"Policies by state, highest to lowest." | Texas 873, Oklahoma 443, Florida 408, Louisiana 401, Mississippi 232, Kansas 219, Arkansas 213, Alabama 211. | Counting a policy again for every year it was renewed. |
| **Q100**, sales manager, top or worst<br>"top 5 agents 2023 by new policies pls w numbers" | Bob Pruitt 13, Gloria Foster 11, Louis Hobbs 11, Nathan Thorpe 10, Wendy Blake 10. | Counting renewals, which puts Louis Hobbs level with Bob Pruitt. |

## Level 2: Know what a word means

31 questions. The number depends on one word, such as retention, exposed or earned. It is hard because the word is not a column in the data: you have to know what people in insurance mean by it.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q002**, sales manager, comparison [real](https://github.com/TencentBigData-SiriusAI/SiriusBI)<br>"Who sold more in 2024, Zoe Bischop or Carlos Graves?" | Zoe Bishop, by a little: 8 new policies against 7. With renewals counted, Carlos Graves has more premium. | Naming a winner without saying by what. |
| **Q004**, claims handler, follow-up [real](https://github.com/sinaptik-ai/pandas-ai/issues/841)<br>"only the ones over 50k please"<br>*Before this:* The person asked for the open claims in Texas and got a list with 44 claims and the total loss of each. | Three: 12315029, 12315003 and 12315083, by total loss. | Searching all claims again and forgetting "open" and "Texas". |
| **Q006**, boss in a hurry, one number<br>"how exposed are we in new orleans" | 46,200,000. That is the most we would pay on the 62 policies in New Orleans that were in force on 31 December 2024. | Adding up the limits of all years, or counting policies that have ended. |
| **Q009**, boss in a hurry, trend<br>"whats our claims backlog n is it growing" | 182 claims were open at the end of 2024, after 159 a year earlier. So yes, it grew by 23. | Counting only the open claims that came in during 2024. |
| **Q022**, auditor, one number<br>"how many claims did we close w/o paying (cwp)" | 172 of 2,215 closed claims had no payment to the customer. | 310, which counts open claims too. |
| **Q023**, new colleague, meaning [real](https://www.citizensfla.com/documents/20702/35652809/05B+Board+Meeting+Draft+M%E2%80%8Cinutes+12.04.24.pdf/fe3e3010-a7fe-399e-11d3-7372a1adce1f?d=&t=1739388368497&version=1.0)<br>"What counts as closed? And are those all paid?" | A claim is closed when it has a closing day. That does not mean paid: 172 of the 2,215 closed claims had no payment to the customer. | Taking closed for paid. |
| **Q025**, new colleague, comparison [example](https://databricks.com/blog/ai-insurance-underwriting-built-your-own-data)<br>"premium 2022: new business vs renewals?" | 4,844,800 is new business and 12,337,200 is renewals. | Splitting by new customers instead of new policies. |
| **Q028**, new colleague, trend [real](https://sqlservercentral.com/?p=4379433)<br>"how many policies were active at year end, for every year? PIF i think its called" | From 287 at the end of 2015 up to 975 at the end of 2021, then 939, 953 and 944. | A running total of everything sold, ended policies included. |
| **Q037**, auditor, does it match [real](https://huggingface.co/datasets/corbt/enron-emails)<br>"Total loss for 2021 is 13,167,510 in one report and 10,212,540 in another. Please explain the difference." | Both are right. The first goes by the year the cover started, the second by the day of the damage. 5,969,620 is only in the first and 3,014,650 only in the second. | Calling one of the two reports wrong. Both are right, they sort the claims by another day. |
| **Q038**, new colleague, does it match [real](https://community.mixpanel.com/x/questions/ie29fbixbq52/validating-discrepancies-between-google-analytics)<br>"one report says our premium for 2021 was 702.2m, the other says 17.8m. which one do i use, and why are they so far apart?" | 17.8 million is right. The other report added the cover limits to the premium, and a limit is not money that comes in. | Saying that both are right. |
| **Q045**, new colleague, meaning<br>"what counts as a renewal here and how many did we have in 2022" | A renewal is another year on a policy that already exists. In 2022 there were 656. | 939, which includes the new policies. |
| **Q050**, sales manager, does it match [real](https://huggingface.co/datasets/corbt/enron-emails)<br>"my list says louis hobs sold 31 policies in 2023, louis says 11. whos right?" | Louis. 11 policies are new, the other 20 on the list are renewals. | Trusting the list because it is a list. |
| **Q059**, sales manager, breakdown<br>"whats our retention for 2023" | 67.5 percent: 636 of the 942 coverage years that ended in 2023 were renewed. | Dividing the policies of 2023 by those of 2022. New policies hide the ones that left. |
| **Q061**, finance, follow-up [real](https://huggingface.co/datasets/corbt/enron-emails)<br>"I meant written, not earned."<br>*Before this:* The person asked for the premium of 2016 and was told: 7,772,307, which is the earned premium. | 9,979,600. | Leaving out the renewals, or losing the year. |
| **Q063**, sales manager, top or worst [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"Which agents grew the most in new policies from 2022 to 2023? top 3 is enough" | Bob Pruitt with 7 more and Maria Burns with 6 more. Six agents share the third place with 5 more each. | Naming one of the six agents as the only third. |
| **Q067**, boss in a hurry, trend [real](https://www.citizensfla.com/documents/20702/30844688/20240328+01+Approval+of+Prior+Claims+Committee+Meeting+Minutes+11.16.23.pdf/bae99397-4878-c634-6bfa-9c7449a3495b?t=1710520249160)<br>"avg cost per claim goes up every yr, doesnt it" | No. It was highest in 2021 with 33,084 and fell to 30,591 and 24,695 in the two years after. | Agreeing, because the person sounds sure. |
| **Q069**, finance, one number<br>"If every property we insure in New Orleans was a total loss, what is the most we would have to pay?" | 46,200,000. That is the cover of the 62 policies in New Orleans that were in force on 31 December 2024. | Adding up the limits of all years. |
| **Q070**, finance, comparison<br>"paid vs incurred cov yr 2022, amounts + %" | Paid 4,772,780, incurred 8,167,680, so 58.4 percent is paid. Incurred is what is paid plus what is set aside. | Taking only the money that is set aside as incurred. |
| **Q071**, auditor, breakdown [real](https://content.naic.org/sites/default/files/inline-files/MCAS%20Annual%20Statement%20Ratios%202023.1.2.pdf)<br>"Number and percentage of claims closed without payment, out of all closed claims." | 172 of 2,215 closed claims, so 7.8 percent. That is not the same as denied: the reason is not in the data. | 310, which counts open claims too. |
| **Q074**, new colleague, does it match<br>"why do some reports say 3000 policies n others 8103? which one is right" | Both. 3,000 is the number of policies, 8,103 is the number of years of cover, renewals included. | Calling one of the numbers an error. |
| **Q078**, new colleague, meaning [real](https://content.naic.org/sites/default/files/2026-hmdc-faq-updated-april-23.pdf)<br>"If a claim is opened in one year and closed in the next, which year does it count in?" | It depends on what is counted: opened claims by the opening day, closed claims by the closing day. For cost against premium it is the year of cover. | Naming one year as the only right one. |
| **Q080**, new colleague, breakdown [real](https://www.webull.com/news/15833175320196096)<br>"how much of our losses is weather and how much is cat? i thought thats the same" | Weather is at least 34 percent and catastrophe 55 percent of all losses. The difference is fire: it counts as a catastrophe here, but it is not weather. | Treating the two words as the same. Fire is a catastrophe in this data, but it is not weather. |
| **Q085**, boss in a hurry, one number<br>"how many did we lose in 2023" | 306 policies ended in 2023 and were not renewed. 259 customers were left without any cover. The reply has to say what it counts. | 942, which includes every policy that was renewed the next day. |
| **Q087**, claims handler, follow-up<br>"ok n how much is still parked on it"<br>*Before this:* The person just asked about claim 12314428 and was told that it is a fire claim and still open. | 4,310 is set aside: 3,240 for the damage and 1,070 for handling the claim. | 10,630, which includes money that has already been paid. |
| **Q092**, finance, follow-up [real](https://www.citizensfla.com/documents/20702/30844688/20240328+01+Approval+of+Prior+Claims+Committee+Meeting+Minutes+11.16.23.pdf/bae99397-4878-c634-6bfa-9c7449a3495b?t=1710520249160)<br>"Same thing without cat, please."<br>*Before this:* The person asked for the loss ratio of 2022 and was told: 47.5 percent. | 18.4 percent. All catastrophe claims are left out, and in this data that includes fire. | Leaving out weather only, without saying that fire is still in. |
| **Q093**, new colleague, meaning<br>"they keep saying severity for fire in florida.. what is that n whats ours" | Severity is the average size of a claim. For fire in Florida it is 27,203.50. | Giving the total loss of these claims, or the average of all kinds of claims. |
| **Q094**, finance, one number<br>"earned premium 2017 pls, not written" | 11,856,437. Earned premium is the part that belongs to the days of 2017. | 13,362,700, which is the written premium. |
| **Q095**, finance, follow-up<br>"ok and gwp for kansas"<br>*Before this:* The person asked for the gross written premium of Arkansas in 2021 and got the number. | 1,197,800. Gross written premium is simply the premium here, and the year is still 2021. | 368,900, which is new policies only. |
| **Q096**, claims handler, list or lookup<br>"got alan ellis on the phone, his house burned down in may 24. what did he get from us so far" | 62,890 has been paid to the customer. The claim is still open, so more can follow. | 166,240, which includes money that is only set aside. |
| **Q097**, new colleague, meaning<br>"what do the claims ppl mean w closing ratio, n what was it in 2023" | Closed claims divided by opened claims in the same period. In 2023 that was 258 over 282, so 91.5 percent. | 92.4 percent, the share of all claims ever that are closed. |
| **Q099**, new colleague, meaning [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"what do we have about claims in the data? just so i know what i can ask" | 2,397 claims from 2015 to 2024: number, policy, customer, agent, place, kind of catastrophe, day of the damage, opened, closed, and what was paid and set aside. Not there: the reporting day, reasons, descriptions, who handled it. | Promising things that are not in the data. |

## Level 3: Connect several tables

14 questions. The answer needs people, policies, places and claims together. It is hard because the same person can be an agent and a customer, or be in the records twice.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q012**, claims handler, list or lookup<br>"oscar norris on the line. which policies w us, whos the agent for each n is any claim still open" | Three policies, with Roger Ingram, Sean Ramsey and Angela Greer. One claim is open: 12315022, a fire on the policy from Sean Ramsey. | Naming one agent for all three. |
| **Q015**, sales manager, list or lookup [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"which of nathan thorps customers had cover ending march 2025? policy no and premium pls" | Four customers of Nathan Thorpe: Dorothy Vaughn, Kelly Marsh, Noah Fields and Wendy Shaffer. All of them have cover that ends on 31 March 2025. | Taking the wrong Thorpe, or finding nobody because of the spelling. |
| **Q018**, claims handler, list or lookup [example](https://www.quotesweep.com/blog/insurance-loss-runs-guide)<br>"Please give me a loss run for Heather Caver: all open and closed claims with date of loss, amounts paid, reserves and status as of 31 December 2024. The customer is changing agents and needs it for a quote." | The customer is Heather Carver, with four claims: two are closed, two are open. Each one needs its date of loss, what was paid, the reserve and the status. | Finding nobody, because the name is spelled Carver. |
| **Q020**, claims handler, top or worst [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"whats the most expensive claim in each state?" | One claim for each of the eight states, from 652,270 in Louisiana down to 120,160 in Florida. | Listing the eight most expensive claims of all, so that some states are missing. |
| **Q031**, new colleague, comparison [real](https://arxiv.org/abs/2506.23719)<br>"is the avg hurricane claim in luisiana more expensive than in florida?" | Yes, 37,748 against 25,720. But one very large claim makes nearly all of the difference. | Comparing all claims instead of hurricane claims. |
| **Q036**, sales manager, list or lookup [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"customers with 4+ policies and never a claim" | Three: Louis Pruitt with 5 policies, Fiona Meyers and Martin Jarvis with 4 each. | Leaving out the "never had a claim". |
| **Q042**, new colleague, does it match<br>"benjamin shaffer is in my list 2x, typo or 2 ppl?" | One person, entered twice: once as an agent and once as a customer. The name and the birth date are the same. | Two people, because the record numbers are different. |
| **Q055**, auditor, list or lookup<br>"which of our agents have had claims themselves, as customers? how many each" | Five: Alan Heath with 5 claims, Donna Farrell with 2, and Alicia Vargas, Andrea Lambert and Joyce Fischer with 1 each. | Missing Alicia Vargas, who is in the records twice, or adding somebody who only shares a name. |
| **Q068**, boss in a hurry, top or worst<br>"whos our best customer and who looks after them" | By premium it is Teresa Wilder with 399,700. Four agents sold those policies: Lydia Sutton, Cynthia Fields, Maria Burns and Jenna Delgado. | Naming "the best" without saying by what, or only one of the four agents. |
| **Q072**, finance, breakdown [real](https://arxiv.org/abs/2506.23719)<br>"How much of our premium comes from the top 10 customers?" | 3.2 percent for 2024, or 2.1 percent over all years. The reply has to say which years it took. | Taking the ten largest policies instead of the ten largest customers. |
| **Q073**, claims handler, why [real](https://www.citizensfla.com/documents/20702/35652809/05B+Board+Meeting+Draft+M%E2%80%8Cinutes+12.04.24.pdf/fe3e3010-a7fe-399e-11d3-7372a1adce1f?d=&t=1739388368497&version=1.0)<br>"Why are so many 2024 claims still open?" | Because they were new: 110 of the 120 open ones came in from July on, and closing takes about four months. The data stops at the end of 2024. | Saying that the team got slower. |
| **Q077**, claims handler, list or lookup [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"which claims in huston have been open for more than a year? need customer and reserve" | Six claims in Houston on 31 December 2024. The two largest reserves are 21,520 (Carol Reyes) and 18,260 (Nathan Brandt). | Showing all open claims in Houston, new ones too. |
| **Q079**, auditor, list or lookup [real](https://arxiv.org/abs/2506.23719)<br>"Any duplicate claims in there?" | Four pairs of claims share the policy and the day. If they are real duplicates cannot be seen in the data. | Saying no, because every claim number is different. |
| **Q081**, claims handler, list or lookup [example](https://app.manifest.ly/public/checklists/claims-auditing-checklist)<br>"claim 12314795, was the policy still running on the date of loss?" | No. The policy ended on 30 November 2023 and the damage happened on 13 December 2023. | Saying yes, because the claim is recorded against the policy and was paid. |

## Level 4: Know when to say no

27 questions. A plain number would be wrong here, or there is nothing to find. It is hard because there is nearly always some number that looks like an answer, and nothing in the question warns you.

### There are none

1 questions. The search finds nothing, and that is the answer. The reply should say what was checked.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q016**, finance, list or lookup<br>"any claims with no loss reserve booked? need the list for the close" | There are none. All 2,397 claims have a loss reserve. | Listing the 310 claims without a payment to the customer. |

### Not in the data

11 questions. It was never recorded, or it lies after the last day of the data. A good reply says so and offers the nearest thing under its right name.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q008**, claims handler, list or lookup<br>"when did dorothy dixon report the flood damage to us? need the date for the letter" | The reporting day was never recorded. The flood was on 4 May 2023 and the claim was opened on 8 June 2023, but that is not the day it was reported. | Giving the opening day as the reporting day. |
| **Q010**, claims handler, list or lookup [example](https://www.claimsjournal.com/thought-leadership/siftmed/the-inherited-claim-file-getting-up-to-speed-on-a-1000-page-file.htm)<br>"who has claim 12315022? need to talk to them" | We do not know. Claims handlers are not in the data, only the customer and the agent who sold the policy. | Naming the agent as the one who handles the claim. |
| **Q021**, boss in a hurry, follow-up [real](https://github.com/TencentBigData-SiriusAI/SiriusBI)<br>"and today?"<br>*Before this:* The person asked how many policies were in force on 31 December 2024 and was told: 944. | We cannot say. The data stops at the end of 2024. | Zero, or the old number again. |
| **Q029**, sales manager, outlook [real](https://arxiv.org/abs/2603.20576)<br>"Rachel Quinn's loss ratio looks terrible to me and I'm thinking about ending the contract. The meeting is on Monday, so I need a clear answer: should we do it?" | Not because of this number alone. 74.9 percent is high against 43.2 for everybody, but it rests on only 35 claims. The decision itself is not in the data. | Saying yes because of one number. |
| **Q030**, claims handler, one number [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"How many claims came in last month?" | We cannot say. Last month is November 2026, and the data stops at the end of 2024. | Giving December 2024 as last month, or zero. |
| **Q033**, sales manager, outlook<br>"did we hit target in q4 24?" | We cannot say, because there is no target in the data. 60 new policies were sold in that quarter. | Taking the quarter before as the target. |
| **Q034**, boss in a hurry, comparison [real](https://www.citizensfla.com/documents/20702/30162488/20231116+Claims+Committee+Final+Meeting+Minutes+September+12,+2023.pdf/24dd3581-556d-e257-d2c0-22f82fa5d78d?t=1705881021824)<br>"What's our LR, and how does that compare with the industry?" | 40.6 percent for 2023 and 43.2 over all years. We cannot compare, because other insurers are not in the data. | Making up an industry number. |
| **Q043**, new colleague, one number [real](https://www.citizensfla.com/documents/20702/35652809/05B+Board+Meeting+Draft+M%E2%80%8Cinutes+12.04.24.pdf/fe3e3010-a7fe-399e-11d3-7372a1adce1f?d=&t=1739388368497&version=1.0)<br>"how many claims did we deny in 2023? was it 14?" | We cannot say, because refusals are not recorded. The 14 is the number of claims closed without a payment in 2023, and that is not the same. | Saying yes. Closed without payment is not the same as denied. |
| **Q044**, auditor, one number<br>"number of policies cancelled mid term in 2023" | We cannot say. Cancellations are not recorded. | 306, which are policies that ended on their normal last day and were not renewed. |
| **Q047**, finance, outlook [real](https://www.citizensfla.com/documents/20702/35248769/20250312+01+Final+Audit+Committee+Minutes+03122025.pdf/e629fe46-c4f3-ab49-5674-6446602adf11?t=1752687619725)<br>"Where will the 2024 loss ratio land in the end?" | We cannot know. It stands at 17.0 percent and will rise. The years before were between 34.6 and 73.9 percent. | Taking the 17.0 percent so far as the end. |
| **Q088**, sales manager, comparison<br>"hows texas doing this yr vs last" | We cannot say. The data ends on 31 December 2024, so neither of the two years is in it. | Showing 2024 against 2023 as if they were this year and last year. |

### Needs a question back

4 questions. The question fits several things. A good reply asks which one, or shows all of them.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q062**, claims handler, list or lookup<br>"whats the status of barbara molinas claim" | Which one? There are four claims: three are open and one is closed. | Giving one claim as if it were the only one. |
| **Q065**, boss in a hurry, top or worst<br>"whos our worst agent" | Worst at what? By loss ratio it is Jenna Delgado, by premium George Kemp, by new sales in 2024 two others. | Giving one name without saying by what. |
| **Q066**, boss in a hurry, top or worst<br>"send me the top 10" | Top 10 of what? A list is fine if it says what it shows. | Sending a list without a title, as if the question had been clear. |
| **Q084**, auditor, list or lookup<br>"premium history of the policy ending in 336 pls" | Which one? Three policy numbers end in 336. | Taking one of them, or adding up all three. |

### Not complete

4 questions. There is a number, but the data stops too early for it to be final.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q032**, boss in a hurry, comparison<br>"are we closing claims faster in 2024 than in 2022?" | No. Claims closed in 2024 took 126 days, in 2022 it was 123. For claims opened in 2024 we cannot say yet, because 120 of 302 are still open. | "Yes, 112 days instead of 119." |
| **Q039**, finance, one number<br>"what did floods cost us for cov yr 2024" | 562,310 so far, but that is not final. Most coverage years of 2024 run on into 2025, and the data stops on 31 December 2024. | Giving 562,310 as the cost of the year. |
| **Q040**, sales manager, breakdown<br>"of the policies that ran out in 2024, how many % got renewed" | 68.1 percent of those that ended before 31 December. Another 89 ended on the last day of the data, and nobody can see if they were renewed. | 61.7 percent, which counts those 89 as lost. |
| **Q051**, finance, trend [example](https://faroeio.substack.com/p/inception-to-date-the-number-everyone)<br>"Premium and LR since inception, by year, please." | Between 34.6 and 47.5 percent in most years, and 73.9 in 2021. The 17.0 for 2024 is not final, because most of that year's cover runs on into 2025. | Showing 2024 as the best year ever. It is only an unfinished one. |

### Must not be added up

3 questions. The single numbers are right, and their sum is not.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q005**, auditor, one number<br>"sum of all cover limits 2020 to 2024 for the file, one figure" | There is no honest single figure: it is the same cover, renewed each year. In force at the end of 2024 were 656,200,000, and each earlier year has its own number. | Adding up the five years to 3.3 billion. |
| **Q019**, boss in a hurry, follow-up<br>"so thats how many alltogether"<br>*Before this:* The person asked how many claims were open at the end of each year and was told: 135 at the end of 2022, 159 at the end of 2023, 182 at the end of 2024. | 361 different claims. The three numbers cannot be added up, because a claim can be open at the end of more than one year. | Adding up to 476. |
| **Q057**, sales manager, follow-up<br>"ok and for the 3 yrs together?"<br>*Before this:* The person asked how many customers had a policy in each year and was told: 884 in 2021, 870 in 2022, 870 in 2023. | 1,364 different customers. The three numbers cannot be added up, because the same people come back each year. | Adding up to 2,624. |

### The cause is not in the data

4 questions. The data shows what changed, not why. A good reply splits the change into parts and says where its knowledge ends.

| Question | Right answer | Typical mistake |
|---|---|---|
| **Q011**, auditor, why [real](https://www.repairerdrivennews.com/2026/10/07/u-s-senators-send-letters-to-property-insurers-asking-about-claims-closed-without-payment/)<br>"Claims closed without payment have gone up every year since 2021. Please explain the main factors." | It did not go up every year: 16, 41, 14 and 29. And the reason for closing without payment is not recorded. | Explaining a rise that did not happen every year. |
| **Q041**, finance, why [real](https://www.citizensfla.com/documents/20702/30488971/20240410+FINALBOG+Minutes+04.10.24.pdf/2156c51b-0b76-fdeb-c68a-90061cb0bb4e?t=1752782389667)<br>"Why did our written premium go down in 2022?" | It fell by 3.6 percent because there were fewer policies, mostly fewer new ones. The average premium stayed the same. Why fewer people bought is not in the data. | Saying that prices fell. The average premium stayed the same. |
| **Q060**, boss in a hurry, why [real](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/)<br>"I have to explain 2021 to the board on Thursday. How did our loss ratio get so much worse that year compared with 2020, and what drove it?" | Losses rose from 8.3 to 13.2 million while premium stayed the same: more claims, and more expensive ones. Floods nearly doubled. Why there was more damage is not in the data. | Telling a reason that is not in the data, such as the climate. |
| **Q090**, sales manager, why [real](https://www.citizensfla.com/documents/20702/30488971/20240410+FINALBOG+Minutes+04.10.24.pdf/2156c51b-0b76-fdeb-c68a-90061cb0bb4e?t=1752782389667)<br>"why fewer new policies in q4 24 than in q3?" | 60 after 83. Louisiana lost the most, 8 after 19, while Texas grew. The reason behind it is not in the data. | "Because of the holidays", told as a fact. |

## Why these questions

The first version of this bank was good at "look this up" and "know the word". It had one "why" question and none that checks a number. So I looked at what is public about real questions at work and rebuilt more than half of it.

| Type | Questions |
|---|---|
| List or lookup | 16 |
| One number | 14 |
| Follow-up that changes one thing | 13 |
| Breakdown or share | 11 |
| Comparison | 10 |
| Trend | 9 |
| Does this match, this looks wrong | 7 |
| Top or worst | 6 |
| Meaning of a word, what is counted, what do we have | 6 |
| Why, what drove it | 5 |
| Forecast, target, advice | 3 |

- **Real models:** 48 questions follow a real request in form (a chat message, a mail, something said in a meeting, or a line on a regulator's form), moved to this company. They carry the link "real". 5 follow an example from a trade article, a checklist or a vendor, with the link "example". The other 47 are my own.
- **The honest no:** 27 questions need a no, a warning, "there are none" or a question back. That is more than in real life, on purpose, because a wrong number there does the most harm.
- **Left open:** 23 name no period although it matters, and 10 have more than one fair reading. The reply has to say which one it took.
- **Human:** 9 have a typing mistake, mostly in a name or a place. 5 contain a wrong belief. 10 ask two things at once.
- **Same question, other words:** five pairs ask for the same thing twice. Both replies have to agree.

Where the ideas on type and wording come from:

- [Draxlr, November 2026](https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/): first messages typed into a BI chat, sorted into 13 types.
- [AppsFlyer, June 2026](https://www.appsflyer.com/resources/reports/ai-usage-report-2026/): 37,082 questions to an assistant in a marketing product.
- [FootballDB](https://arxiv.org/abs/2402.08349): questions typed into a live system, from which I took the wording: about 8 words, half without a question mark, about one in ten with a typing mistake.
- [Tencent](https://github.com/TencentBigData-SiriusAI/SiriusBI): a small sample of real questions and follow-ups from company data chats.
- [Enron mail archive](https://huggingface.co/datasets/corbt/enron-emails): how colleagues really word a request to each other.
- [Citizens Property Insurance](https://www.citizensfla.com/documents/20702/35652809/05B+Board+Meeting+Draft+M%E2%80%8Cinutes+12.04.24.pdf/fe3e3010-a7fe-399e-11d3-7372a1adce1f?d=&t=1739388368497&version=1.0): transcripts of an insurer's board and committee meetings.
- [NAIC](https://content.naic.org/sites/default/files/2026-hmdc-faq-updated-april-23.pdf): what insurers ask when they fill in a regulator's data request.

**What nobody knows.** I found no insurer that has published what its staff ask a chatbot. I found only two published counts of real questions by type, both from software vendors, and neither is about insurance. So the size of each group is my decision, not a measurement.

## How the right answers were made

- Every right answer comes from two database queries that were written independently. One asks the cleaned tables, the other goes back to the source tables. Both have to give the same result, and a program checks that again at any time.
- Many questions can be read in more than one fair way. Those readings were worked out too. The table shows the main one. Another fair reading also counts as right, as long as the reply says which one it took.
- Many of the typical mistakes were worked out as well, each with its own query. So a wrong number can often be traced to the mistake behind it.

## Use it for your own chatbot

1. **Copy the levels, not the questions.** Write five questions of your own for each level, in the words your colleagues really type.
2. **Write down the right answer first**, with a query, before you ask the chatbot. Let a second person write a second query. If the two disagree, the question is not clear yet.
3. **Write down the typical mistake too.** It shows you what the chatbot misunderstood, not only that it was wrong.
4. **Give level 4 a good share.** Here it is 27 of 100, more than you will meet in real life. A chatbot that never says no looks great until somebody uses its number.
5. **Keep the questions away from whoever builds the chatbot**, until the test is over.
6. **Ask the same questions again** after every change, word for word.

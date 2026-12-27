# Does the search find the right page?

2026-12-27. Own searches in everyday words, none from a question file. Each went to `ontology_search` as both the user's question and the search query, with `max_results` 10. The number is the place of the right page, "no" means it was not among the results.

| Set | Before | After round 1 | After round 2 |
|---|---|---|---|
| A: 25 searches, used for improving | 18 first, 21 in the first three, of 25 | 22 first, 23 in the first three, of 25 | 22 first, 23 in the first three, of 25 |
| B: 12 more, written before round 1, used for improving in round 2 | | 2 first, 6 in the first three, of 12 | 5 first, 7 in the first three, of 12 |
| C: 12 more, never used for improving | | | 8 first, 8 in the first three, of 12 |

**Set C is the honest number.** In A and B the wording of the pages was changed after seeing what failed. Several fair pages were allowed for some searches, chosen before the run.

## Set A

| Search | Right page | Before | Round 1 | Round 2 |
|---|---|---|---|---|
| twister damage | Storm and weather | 2 | 1 | 1 |
| which policies are still running | Active policy | 1 | 1 | 1 |
| who are our top clients | Size: big and small or Policy holder (customer) or Best and worst | no | no | no |
| how much did we actually hand over to people | Paid out | 1 | 1 | 1 |
| money put aside for the future | Reserves | 1 | 1 | 1 |
| what did lawyers and experts cost us | Claim expenses | 1 | 1 | 1 |
| how bad is a normal claim | Severity and frequency | 1 | 1 | 1 |
| did this salesperson insure himself | Own policy (sold to themselves) | 1 | 1 | 1 |
| is it the same guy with two entries | Same person, entered twice | 1 | 1 | 1 |
| did we earn anything | Profit and running costs | 1 | 1 | 1 |
| figures for this month | Last year, this year, lately or Where our data begins and ends | 1 | 1 | 1 |
| why does 2024 look so good | 2024 is not final | 1 | 1 | 1 |
| max payout if everything burns down | Cover limit | 3 | 1 | 1 |
| customers who walked away | Renewal, retention and lapse | no | 1 | 1 |
| star seller | Best and worst | 1 | 1 | 1 |
| accident happened after the contract ran out | Outside the coverage dates | no | 1 | 1 |
| what do people pay us per year | Average premium or Premium | 1 | 1 | 1 |
| does it smell like fraud | Claims to check (three rules) | 1 | 1 | 1 |
| LR | Loss ratio | 1 | 1 | 1 |
| blazes | Catastrophe | no | no | no |
| who brought in the guy who sold this | Who sold to whom (connected people) | 2 | 2 | 2 |
| home vs car insurance | What we do not know about people and policies | 1 | 1 | 1 |
| why did that claim get turned down | What we do not know about a claim | 1 | 1 | 1 |
| how quick are we with cases | Time to close a claim | 1 | 1 | 1 |
| which part of the country | Place (state and city) | 1 | 1 | 1 |

## Set B

| Search | Right page | Round 1 | Round 2 |
|---|---|---|---|
| gale | Storm and weather | no | no |
| VIP accounts | Size: big and small | no | no |
| what is our turnover | Premium | no | 1 |
| how long have people stayed with us | Renewal, retention and lapse | 1 | 1 |
| money still owed on files | Reserves | 2 | 1 |
| two Marys in the list | Finding a person by name | 2 | 2 |
| is the broker a customer too | Person with two roles | 2 | 1 |
| how often do things go wrong | Severity and frequency | no | 2 |
| zip codes | Place (state and city) | 1 | 1 |
| never filed anything | Policies without claims | 3 | no |
| deals made in spring | New business or Which year is meant | no | no |
| what does a contract bring in altogether | Size: big and small or Average premium | no | no |

## Set C

| Search | Right page | Place | What came |
|---|---|---|---|
| how much are the folks at the coast insured for | Cover limit or Place (state and city) | 1 | Cover limit, Severity and frequency, Policy |
| oldest contracts we have | Policy or Renewal, retention and lapse | 1 | Policy, What we do not know about a claim, What we do not know about people and policies |
| brokers with bad results | Best and worst or Loss ratio | no | nothing |
| claims nobody has finished | Open claim | 1 | Open claim, Claim, Time to close a claim |
| numbers for the coming year | Where our data begins and ends or Last year, this year, lately | 1 | Last year, this year, lately, Where our data begins and ends, 2024 is not final |
| cars or homes | What we do not know about people and policies | 1 | What we do not know about people and policies, Place (state and city) |
| he sold it to his own name | Own policy (sold to themselves) | 1 | Own policy (sold to themselves), Agent (who sold it), Who sold to whom (connected people) |
| how good is our book | Loss ratio | no | Policy |
| the river came into the house | Storm and weather or Catastrophe | no | nothing |
| total bill for the damage | Total loss | 1 | Total loss, Claim, Claim expenses |
| does the result say 0 because we have nothing on it | Zero, none and not known | 1 | Zero, none and not known, What we do not know about a claim, Same person, entered twice |
| claims from the wrong period | Outside the coverage dates | no | Claims to check (three rules), What we do not know about a claim, Claim |

## What we saw

- **At most three pages came back** per search, although `max_results` was 10. The tool says it keeps up to four places for pages.
- **A synonym is no guarantee.** "turnover" and "blaze" alone found nothing while they were only synonyms. "turnover" worked once it stood in the description. "blazes" still finds nothing, although "blaze" now stands in the description too. We do not know how the search weighs the fields.
- **A fuller query helps.** "who are our top clients" finds nothing, "top clients" finds the page. "gale" finds the wrong pages, "gale storm" the right one. "blazes fire claims" finds the page. In the chatbot the AI writes the query itself, so results there can differ from this check.
- **Repeating a search** put the right page in the same place each time (set A, run twice on the unchanged pages). Lower places can change.
- **Speed:** about 2 seconds for one search.
- **Delay (one throwaway page):** a new page was found after 13 seconds, a new synonym after 7, a deleted page was gone after 7. A draft is found by its owner too.

## What else the search returned

Nothing. No learned snippets and no tables, in every search before publishing (3) and after it. The ontology had learned nothing by itself at the time of this check, also not from the star schema or the SQL that had run by then. That can change later: save it again before the first run.

## Links to tables

58 links on 34 pages, each read back over REST. Two separate things went wrong at first:
- While the star was being rebuilt, linking failed with INTERNAL_ERROR on 16 pages. They are linked now.
- Pages with several links seemed to keep only the last. Nothing seems to be lost: in a test page with three links all three were stored, but `ontology_get_asset_info` showed only one. That is the reader the chatbot uses, so it sees one table per page at most. `publish.py` now links over REST and checks every link there.

# Test 4: a second company with real orders

Both agents answered 200 unseen messages about an online marketplace. Both had the same metrics, the same pages and the same model. With the economy model the form agent had 90.0 percent good answers and the loop agent 90.5 (judge A).

**Licence: this folder is under CC BY-NC-SA 4.0, not under the Apache License of the repository.** See [LICENSE.md](LICENSE.md).

| File | What it holds |
|---|---|
| `questions.json` | the 200 messages with their full keys. The fields are explained in [test-3-full-keys](../test-3-full-keys/README.md), only the groups by what a message needs do not exist here |
| `replies.csv` | 1,600 replies: DeepSeek V4.1 Flash three times and GPT-6 Luna once with each agent, with verdicts, reasons, price and seconds. Judge A read the first try of DeepSeek, judge B everything |
| `requests-of-the-loop-agent.zip` | every request of the loop agent with what came back |
| `DECISIONS.md` | what counts as an order, sales, late and so on, and what the data does not hold |
| `pages.json`, `metrics.yml` | the definitions both agents had |
| [RULES.md](RULES.md) | the rules, fixed before a question was written |
| `layer/` | the program that turns a request into SQL, and the instruction of the loop agent. They show how it was done: their paths belong to the working folder, and `metrics.yml` has to lie beside `engine.py` |
| `tables/` | `build.py` and `star.sql` make the tables from the original files |

## Get the data

The original files are not here. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle, unpack it, and run:

```
python tables/build.py <folder with the CSV files>
```

It writes `tables/shop.duckdb`. `fact_order` should have 99,421 rows, `fact_order_item` 112,649 and `fact_payment` 103,866. The numbers for customers, sellers, products and orders (C000001, S0001, P00001, O000001) are given there and do not exist in the original.

## What is left out

- The program of the form agent, its instruction, the forms it filled in, and the settings it needed for this company.
- In the keys, the accepted readings were stored as filled forms. Here they stand in words.

## How sure

- AI agents wrote the messages and the keys. Others solved them without the key, 174 of 200 the same way. An arbiter looked at the rest and added seven readings. No person checked the questions, the keys or the verdicts.
- The judges questioned the key in about a dozen places, mostly for both agents alike.
- The six agents that worked as judge A shared one scratch folder. Three of them saw some entries of another packet, but no verdicts.
- Both judges agree on good or not good in 363 of 400 answers.

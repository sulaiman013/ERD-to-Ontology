# Licence of this folder

Everything in the folder `test-4-second-company` is under the licence **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**: https://creativecommons.org/licenses/by-nc-sa/4.0/

The Apache License 2.0 of the rest of the repository does not apply here.

## Where the data comes from

- **Brazilian E-Commerce Public Dataset by Olist,** published by Olist on Kaggle, 2018: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **Its licence:** CC BY-NC-SA 4.0. Olist published the orders in anonymised form.
- The original files are not part of this repository.

## What was changed

- `tables/star.sql` turns the original files into nine tables. Orders after 31 August 2018 are left out. What was delivered or reviewed later counts as not delivered or not reviewed yet. Customers, sellers, products and orders get short numbers instead of the original keys. The names of the categories are the English ones. All decisions are in `DECISIONS.md`.
- The questions, keys, definitions, replies and results of requests in this folder were made with these tables. They hold numbers worked out from the data, so they carry the same licence.

You may share and change this material if you name the source, say what you changed, use the same licence, and do not use it for commercial purposes. Olist has nothing to do with this test and does not endorse it.

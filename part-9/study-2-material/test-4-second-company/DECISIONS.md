# The second company: an online marketplace with real orders

Public data of Olist (Brazil): about 100,000 real orders from September 2016 to August 2018. Many small sellers offer their products there, customers order, sellers ship, customers write a review. Names of people, shops and products are not in the data, only numbers: customer C000001, seller S0001, product P00001, order O000001.

**Today is Saturday, 1 September 2018. The data ends on 31 August 2018.** So "last month" is August 2018, "yesterday" is 31 August, "last week" is 20 to 26 August, "this year" runs from 1 January to 31 August 2018.

## Decisions

1. **Orders:** a canceled or unavailable order does not count, neither as an order nor in sales. `placed_order_count` counts every order that was placed.
2. **Sales** is the price of the products without shipping (freight). Freight is a number of its own. Both together are `sales_with_freight`.
3. **The usual day is the day the order was placed.** Delivery numbers go by the day of delivery, reviews by the day of the review, shipping time by the day of handover to the carrier.
4. **A customer** is a real person, also with several orders. Where somebody lives is the delivery address of each order, so a person can count in two states.
5. **Late** means delivered after the promised day. The same day is on time. An order that has not arrived is neither.
6. **Repeat** means the second or a later order of the same person that counts, also on the same day.
7. **One review for each order,** the last one that the customer wrote, by the day of writing. Scores go from 1 (bad) to 5 (good). Bad is 1 or 2. Reviews of canceled orders are in all review numbers.
8. **One order can have several products, sellers and categories.** It counts once in each of them, so orders by category add up to more than all orders. Sales do add up.
9. **Payments** are a table of their own: one order can be paid in two ways. Sales cannot be split by the way of payment, `payment_value` can (freight and canceled orders are in it).
10. **The state on 31 August 2018:** 59 orders that arrived later count as not delivered yet, 20 orders after that day are left out, and so are 668 reviews that were written later. **Open** is every order that counts and has no day of delivery, whatever its status. Most of them are more than 90 days old.
11. **2016 is a start with 296 orders that count** (329 placed), none of them in November. 2018 has eight months. Comparisons of whole years are 2017 only.
12. A city name that exists in several states carries the state: Santa Maria (RS). The city of a few sellers is not known. Eight orders that count have no pieces, so they are missing when orders are split by category or seller. Of the 1,215 canceled orders 748 have none, so cancellations by category, product or seller show less than half. A product without a category is "No category".
13. **The last days are not complete:** in the weeks before 22 August 2018 there are mostly 100 to 370 orders a day, on average about 220, from 22 August on fewer and fewer, one on 31 August. That is missing data and no fall. Whoever looks at last week, this week, the last days or compares August has to be told.
14. **Money** is in Brazilian reais (R$).

## Not in the data

Names, phone numbers, e-mails, age or gender of customers. Names of sellers and products. Costs, commission, margin and profit. Returns and refunds. Discounts. Stock. Visits, clicks, marketing. Why an order was canceled. What a review says (only whether it has a comment). Who delivers.

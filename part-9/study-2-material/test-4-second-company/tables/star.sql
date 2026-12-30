-- From the raw files of the shop to a star: three fact tables around shared dimensions. The decisions are in ../DECISIONS.md.
-- The state of the shop on 31 August 2018: orders after that day are left out, and what was delivered later is not delivered yet.
CREATE SCHEMA shop_star;

CREATE TABLE shop_star.dim_date AS
SELECT day::DATE AS calendar_date, YEAR(day)::INT AS year, QUARTER(day)::INT AS quarter, MONTH(day)::INT AS month_number, MONTHNAME(day) AS month_name,
       STRFTIME(day, '%Y-%m') AS year_month, (DATE_TRUNC('week', day))::DATE AS week_start, ISODOW(day)::INT AS weekday_number, DAYNAME(day) AS weekday
FROM RANGE(TIMESTAMP '2016-09-01', TIMESTAMP '2018-12-31', INTERVAL 1 DAY) AS days (day);

CREATE TABLE shop_star.dim_state (state_code VARCHAR, state VARCHAR, region VARCHAR);
INSERT INTO shop_star.dim_state VALUES
 ('AC','Acre','North'),('AP','Amapa','North'),('AM','Amazonas','North'),('PA','Para','North'),('RO','Rondonia','North'),('RR','Roraima','North'),('TO','Tocantins','North'),
 ('AL','Alagoas','Northeast'),('BA','Bahia','Northeast'),('CE','Ceara','Northeast'),('MA','Maranhao','Northeast'),('PB','Paraiba','Northeast'),('PE','Pernambuco','Northeast'),('PI','Piaui','Northeast'),('RN','Rio Grande do Norte','Northeast'),('SE','Sergipe','Northeast'),
 ('DF','Distrito Federal','Central-West'),('GO','Goias','Central-West'),('MT','Mato Grosso','Central-West'),('MS','Mato Grosso do Sul','Central-West'),
 ('ES','Espirito Santo','Southeast'),('MG','Minas Gerais','Southeast'),('RJ','Rio de Janeiro','Southeast'),('SP','Sao Paulo','Southeast'),
 ('PR','Parana','South'),('RS','Rio Grande do Sul','South'),('SC','Santa Catarina','South');

CREATE TEMP TABLE placed AS
SELECT ROW_NUMBER() OVER (ORDER BY o.order_purchase_timestamp, o.order_id) AS order_key, o.order_id, c.customer_unique_id, c.customer_city, c.customer_state,
       o.order_purchase_timestamp::TIMESTAMP AS bought, o.order_approved_at::TIMESTAMP::DATE AS approved_date, o.order_delivered_carrier_date::TIMESTAMP::DATE AS shipped_date,
       o.order_delivered_customer_date::TIMESTAMP::DATE AS delivered_date, o.order_estimated_delivery_date::TIMESTAMP::DATE AS promised_date, o.order_status
FROM raw.orders AS o JOIN raw.customers AS c USING (customer_id)
WHERE o.order_purchase_timestamp < '2018-09-01';
UPDATE placed SET delivered_date = NULL, order_status = 'shipped' WHERE delivered_date > DATE '2018-08-31' AND order_status = 'delivered';
UPDATE placed SET shipped_date = NULL WHERE shipped_date > DATE '2018-08-31';
UPDATE placed SET approved_date = NULL WHERE approved_date > DATE '2018-08-31';
UPDATE placed SET order_status = 'approved' WHERE order_status = 'shipped' AND shipped_date IS NULL;
UPDATE placed SET delivered_date = NULL WHERE order_status IN ('canceled', 'unavailable');
UPDATE placed SET order_status = 'shipped' WHERE order_status = 'delivered' AND delivered_date IS NULL;      -- 8 orders without a day of delivery

CREATE TABLE shop_star.dim_customer AS
SELECT ROW_NUMBER() OVER (ORDER BY MIN(order_key)) AS customer_key, 'C' || LPAD((ROW_NUMBER() OVER (ORDER BY MIN(order_key)))::VARCHAR, 6, '0') AS customer_number,
       (MIN(bought) FILTER (WHERE order_status NOT IN ('canceled', 'unavailable')))::DATE AS first_order_date, COUNT(*) FILTER (WHERE order_status NOT IN ('canceled', 'unavailable'))::INT AS number_of_orders, customer_unique_id
FROM placed GROUP BY customer_unique_id;

CREATE TABLE shop_star.dim_place AS
SELECT ROW_NUMBER() OVER (ORDER BY state_code, city) AS place_key, city, state_code, s.state, s.region
FROM (SELECT DISTINCT ARRAY_TO_STRING(LIST_TRANSFORM(STRING_SPLIT(LOWER(TRIM(REGEXP_REPLACE(customer_city, '\s+', ' ', 'g'))), ' '), w -> CASE WHEN w IN ('de', 'da', 'do', 'dos', 'das', 'e') THEN w ELSE UPPER(w[1]) || w[2:] END), ' ') AS city, customer_state AS state_code FROM placed) AS p JOIN shop_star.dim_state AS s USING (state_code);

CREATE TEMP TABLE item AS
SELECT i.*, p.order_key FROM raw.order_items AS i JOIN placed AS p USING (order_id);

CREATE TABLE shop_star.dim_seller AS
SELECT ROW_NUMBER() OVER (ORDER BY f.first_sale, s.seller_id) AS seller_key, 'S' || LPAD((ROW_NUMBER() OVER (ORDER BY f.first_sale, s.seller_id))::VARCHAR, 4, '0') AS seller_number,
       CASE WHEN s.seller_city SIMILAR TO '.*[0-9@].*' OR LENGTH(TRIM(SPLIT_PART(REPLACE(REPLACE(REPLACE(s.seller_city, ' - ', '/'), ',', '/'), CHR(92), '/'), '/', 1))) < 3 THEN 'Not known'
            ELSE ARRAY_TO_STRING(LIST_TRANSFORM(STRING_SPLIT(LOWER(TRIM(REGEXP_REPLACE(SPLIT_PART(REPLACE(REPLACE(REPLACE(s.seller_city, ' - ', '/'), ',', '/'), CHR(92), '/'), '/', 1), '\s+', ' ', 'g'))), ' '), w -> CASE WHEN w IN ('de', 'da', 'do', 'dos', 'das', 'e') THEN w ELSE UPPER(w[1]) || w[2:] END), ' ') END AS seller_city, s.seller_state AS seller_state_code, t.state AS seller_state, t.region AS seller_region, s.seller_id
FROM raw.sellers AS s JOIN (SELECT seller_id, MIN(order_key) AS first_sale FROM item GROUP BY 1) AS f USING (seller_id) JOIN shop_star.dim_state AS t ON t.state_code = s.seller_state;

CREATE TABLE shop_star.dim_product AS
SELECT ROW_NUMBER() OVER (ORDER BY f.first_sale, p.product_id) AS product_key, 'P' || LPAD((ROW_NUMBER() OVER (ORDER BY f.first_sale, p.product_id))::VARCHAR, 5, '0') AS product_number,
       CASE WHEN p.product_category_name IS NULL THEN 'No category' WHEN p.product_category_name = 'pc_gamer' THEN 'Gaming PCs' WHEN p.product_category_name = 'portateis_cozinha_e_preparadores_de_alimentos' THEN 'Kitchen portables and food processors'
            ELSE UPPER(n.english[1]) || REPLACE(n.english[2:], '_', ' ') END AS category,
       p.product_weight_g::INT AS weight_g, p.product_photos_qty::INT AS number_of_photos, p.product_id
FROM raw.products AS p JOIN (SELECT product_id, MIN(order_key) AS first_sale FROM item GROUP BY 1) AS f USING (product_id) LEFT JOIN raw.category_names AS n ON n.portuguese = p.product_category_name;

-- One review for each order, the last one that the customer wrote, by the day of writing (review_answer_timestamp). Written after 31 August 2018: not there yet
CREATE TEMP TABLE review AS
SELECT p.order_key, r.review_score::INT AS review_score, r.review_answer_timestamp::TIMESTAMP::DATE AS review_date, CASE WHEN COALESCE(TRIM(r.review_comment_message), '') = '' THEN 'No' ELSE 'Yes' END AS has_comment
FROM raw.order_reviews AS r JOIN placed AS p USING (order_id)
WHERE r.review_answer_timestamp < '2018-09-01'
QUALIFY ROW_NUMBER() OVER (PARTITION BY p.order_key ORDER BY r.review_answer_timestamp DESC, r.review_creation_date DESC, r.review_id) = 1;

CREATE TABLE shop_star.fact_order AS
SELECT p.order_key, 'O' || LPAD(p.order_key::VARCHAR, 6, '0') AS order_number, c.customer_key, l.place_key,
       p.bought::DATE AS purchase_date, HOUR(p.bought)::INT AS purchase_hour, p.approved_date, p.shipped_date, p.delivered_date, p.promised_date,
       UPPER(p.order_status[1]) || p.order_status[2:] AS order_status, CASE WHEN p.order_status IN ('canceled', 'unavailable') THEN 'No' ELSE 'Yes' END AS counts_as_order,
       CASE WHEN p.order_status IN ('canceled', 'unavailable') THEN NULL ELSE ROW_NUMBER() OVER (PARTITION BY p.customer_unique_id, p.order_status IN ('canceled', 'unavailable') ORDER BY p.order_key) END::INT AS order_sequence,
       CASE WHEN p.delivered_date IS NOT NULL THEN p.delivered_date - p.bought::DATE END::INT AS days_to_deliver,
       CASE WHEN p.delivered_date IS NOT NULL THEN p.delivered_date - p.promised_date END::INT AS days_after_promise,
       CASE WHEN p.delivered_date IS NULL THEN 'Not delivered' WHEN p.delivered_date > p.promised_date THEN 'Yes' ELSE 'No' END AS delivered_late,
       CASE WHEN p.shipped_date >= p.bought::DATE AND p.order_status NOT IN ('canceled', 'unavailable') THEN p.shipped_date - p.bought::DATE END::INT AS days_to_ship,
       COALESCE(i.items, 0)::INT AS number_of_items, COALESCE(i.price, 0) AS order_price, COALESCE(i.freight, 0) AS order_freight, r.review_score, r.review_date, r.has_comment
FROM placed AS p JOIN shop_star.dim_customer AS c USING (customer_unique_id)
JOIN shop_star.dim_place AS l ON l.state_code = p.customer_state AND l.city = ARRAY_TO_STRING(LIST_TRANSFORM(STRING_SPLIT(LOWER(TRIM(REGEXP_REPLACE(p.customer_city, '\s+', ' ', 'g'))), ' '), w -> CASE WHEN w IN ('de', 'da', 'do', 'dos', 'das', 'e') THEN w ELSE UPPER(w[1]) || w[2:] END), ' ')
LEFT JOIN (SELECT order_key, COUNT(*) AS items, ROUND(SUM(price::DECIMAL(12,2)), 2)::DOUBLE AS price, ROUND(SUM(freight_value::DECIMAL(12,2)), 2)::DOUBLE AS freight FROM item GROUP BY 1) AS i USING (order_key)
LEFT JOIN review AS r USING (order_key);

CREATE TABLE shop_star.fact_order_item AS
SELECT ROW_NUMBER() OVER (ORDER BY i.order_key, i.order_item_id::INT) AS order_item_key, i.order_key, o.customer_key, o.place_key, d.product_key, s.seller_key, o.purchase_date, i.price::DOUBLE AS price, i.freight_value::DOUBLE AS freight, o.counts_as_order
FROM item AS i JOIN shop_star.fact_order AS o USING (order_key) JOIN shop_star.dim_product AS d USING (product_id) JOIN shop_star.dim_seller AS s USING (seller_id);

CREATE TABLE shop_star.fact_payment AS
SELECT ROW_NUMBER() OVER (ORDER BY o.order_key, y.payment_sequential::INT) AS payment_key, o.order_key, o.customer_key, o.place_key, o.purchase_date,
       CASE y.payment_type WHEN 'credit_card' THEN 'Credit card' WHEN 'debit_card' THEN 'Debit card' WHEN 'boleto' THEN 'Boleto' WHEN 'voucher' THEN 'Voucher' ELSE 'Not known' END AS payment_type,
       y.payment_installments::INT AS installments, y.payment_value::DOUBLE AS payment_value, o.counts_as_order
FROM raw.order_payments AS y JOIN placed AS p USING (order_id) JOIN shop_star.fact_order AS o USING (order_key);

ALTER TABLE shop_star.dim_customer DROP customer_unique_id; ALTER TABLE shop_star.dim_seller DROP seller_id; ALTER TABLE shop_star.dim_product DROP product_id;

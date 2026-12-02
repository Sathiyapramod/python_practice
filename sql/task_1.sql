DROP TABLE IF EXISTS products CASCADE;

CREATE TABLE products (
	product_id SERIAL PRIMARY KEY,
	product_name VARCHAR(255) NOT NULL, 
	category VARCHAR(255) NOT NULL,
	unit_price NUMERIC(8,2) NOT NULL,
	stock INT DEFAULT 10,
	supplier_code VARCHAR(6)
)

ALTER TABLE products 
ADD COLUMN discount_percent NUMERIC(3,2);
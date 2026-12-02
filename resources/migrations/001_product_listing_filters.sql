ALTER TABLE vendors
ADD COLUMN IF NOT EXISTS city VARCHAR(100);

ALTER TABLE products
ADD COLUMN IF NOT EXISTS rating NUMERIC(3, 2)
NOT NULL DEFAULT 0;

ALTER TABLE products
ADD COLUMN IF NOT EXISTS sales_count INTEGER
NOT NULL DEFAULT 0;

CREATE INDEX IF NOT EXISTS ix_vendors_city
ON vendors(city);

CREATE INDEX IF NOT EXISTS ix_products_price
ON products(price);

CREATE INDEX IF NOT EXISTS ix_products_rating
ON products(rating);

CREATE INDEX IF NOT EXISTS ix_products_sales_count
ON products(sales_count);

-- =========================================================
-- Migration 002: PostgreSQL Index Optimization
-- Project: ecommerce-api
--
-- Prerequisite:
-- 001_product_listing_filters.sql
--
-- Notes:
-- - Run CREATE/DROP INDEX CONCURRENTLY outside a transaction.
-- - Existing indexes are retained when already present.
-- =========================================================

-- 1. Enable trigram support for ILIKE substring search.
CREATE EXTENSION IF NOT EXISTS pg_trgm;

-- 2. Rename the tested composite index to its permanent name.
--    If the permanent index already exists, do not rename again.
DO $$
BEGIN
    IF to_regclass('public.ix_products_price_id_asc_active_test') IS NOT NULL
       AND to_regclass('public.ix_products_price_id_active') IS NULL
    THEN
        ALTER INDEX public.ix_products_price_id_asc_active_test
        RENAME TO ix_products_price_id_active;
    END IF;
END
$$;

-- 3. Ensure the partial GIN indexes exist.
--    These support substring searches on active products.
CREATE INDEX CONCURRENTLY IF NOT EXISTS
    ix_products_name_trgm
ON public.products
USING GIN (name gin_trgm_ops)
WHERE is_active IS TRUE;

CREATE INDEX CONCURRENTLY IF NOT EXISTS
    ix_products_description_trgm
ON public.products
USING GIN (description gin_trgm_ops)
WHERE is_active IS TRUE;

-- 4. Ensure the composite index for active products sorted by
--    price ASC, then id ASC.
CREATE INDEX CONCURRENTLY IF NOT EXISTS
    ix_products_price_id_active
ON public.products (price ASC, id ASC)
WHERE is_active IS TRUE;

-- 5. Remove redundant standalone indexes on primary-key columns.
--    The primary-key indexes products_pkey and vendors_pkey remain.
DROP INDEX CONCURRENTLY IF EXISTS public.ix_products_id;
DROP INDEX CONCURRENTLY IF EXISTS public.ix_vendors_id;

-- 6. Refresh planner statistics after index changes.
ANALYZE public.products;
ANALYZE public.vendors;

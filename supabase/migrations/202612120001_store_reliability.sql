-- GHONEMY STORE reliability migration
-- Safe to run in the Supabase SQL Editor. Does not change existing product prices.

alter table public.products
  add column if not exists stock integer,
  add column if not exists stock_source text,
  add column if not exists stock_checked_at timestamptz;

-- Order numbers are used as the idempotency key when the browser retries a failed save.
create unique index if not exists store_orders_order_number_uidx
  on public.store_orders (order_number);

comment on column public.products.stock is
  'Nullable quantity. NULL means supplier stock has not been verified.';
comment on column public.products.stock_source is
  'Supplier identifier or manual source for the last stock update.';
comment on column public.products.stock_checked_at is
  'Timestamp of the last successful stock verification.';

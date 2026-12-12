# GHONEMY STORE backend setup

This repository is hosted on GitHub Pages. The public HTML must never contain OpenAI, payment-provider, or supplier secret keys.

## 1. Apply the database migration

Open the Supabase project SQL Editor and run the contents of:

`supabase/migrations/202612120001_store_reliability.sql`

It adds nullable stock fields and a unique order-number index used to make failed order uploads safe to retry. If the unique index reports duplicate order numbers, resolve those duplicates before retrying the migration.

## 2. Deploy real AI support

The Edge Function is in `supabase/functions/store-assistant/index.ts`.

Using the Supabase CLI from a local clone:

```sh
supabase login
supabase link --project-ref obkdidgyrcrzrbnsqqsm
supabase secrets set OPENAI_API_KEY=YOUR_OPENAI_API_KEY
supabase functions deploy store-assistant
```

Optional model override:

```sh
supabase secrets set OPENAI_MODEL=gpt-6.2-astra
```

Set the OpenAI key as a Supabase Edge Function secret. Never paste it into `index.html`, GitHub, a public issue, or a customer-facing form. The website calls the Edge Function using the existing Supabase client.

## 3. Supplier stock sync — waiting for supplier API access

The website now reads and writes the nullable `products.stock` field. A null value means stock is unknown, not in stock.

Automatic stock synchronization cannot be safely completed until the supplier provides:
- Official API documentation and base URL.
- A partner/reseller API key or account.
- Their product/SKU identifiers and stock response format.
- Permission to read live stock and the permitted refresh frequency.

Do not give the website a supplier login password. Supplier credentials belong in Supabase Edge Function secrets. The current code does not scrape a supplier website or pretend that manual stock is live stock.

## 4. Online payments — not activated

Checkout currently collects a preferred manual payment method and creates a pending order. It does not charge a card or wallet and does not verify a transfer automatically.

To activate online payments, the store needs a verified merchant account with a supported payment gateway, test credentials, integration/payment-method IDs, and webhook/HMAC configuration. Use test mode first. Keep all secret keys in Supabase Edge Function secrets; never put them in GitHub Pages.

For Paymob Egypt, the merchant account and business verification are prerequisites. The account owner/parent or guardian should handle merchant onboarding and financial credentials. Do not send API keys or HMAC secrets in chat.

## 5. Order reliability

Orders are kept in a local retry queue until Supabase confirms the insert. The browser retries the queue when it reconnects, and duplicate order numbers are treated as already saved after the unique index is installed. If the browser's local data is deleted before a failed order is synchronized, that local retry copy cannot be recovered.

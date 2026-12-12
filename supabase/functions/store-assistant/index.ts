// GHONEMY STORE AI support — deploy as Supabase Edge Function: store-assistant
// Required secret: OPENAI_API_KEY. Optional: OPENAI_MODEL (defaults to gpt-6.2-astra).
// The OpenAI key is never sent to the browser.
const corsHeaders = {
  "Access-Control-Allow-Origin": "https://1515321.github.io",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Content-Type": "application/json",
};
const rateBuckets = new Map<string, { start: number; count: number }>();

function json(data: unknown, status = 200) {
  return new Response(JSON.stringify(data), { status, headers: corsHeaders });
}
Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: corsHeaders });
  if (req.method !== "POST") return json({ error: "Method not allowed." }, 405);
  const ip = (req.headers.get("x-forwarded-for") || "unknown").split(",")[0].trim();
  const now = Date.now();
  const bucket = rateBuckets.get(ip);
  if (bucket && now - bucket.start < 60_000 && bucket.count >= 20) {
    return json({ error: "Too many messages. Please wait a minute and try again." }, 429);
  }
  if (!bucket || now - bucket.start >= 60_000) rateBuckets.set(ip, { start: now, count: 1 });
  else rateBuckets.set(ip, { start: bucket.start, count: bucket.count + 1 });
  const apiKey = Deno.env.get("OPENAI_API_KEY");
  if (!apiKey) return json({ error: "AI support is not configured yet." }, 503);
  try {
    const body = await req.json();
    const message = typeof body?.message === "string" ? body.message.trim() : "";
    if (!message || message.length > 2000) return json({ error: "Message must be 1–2000 characters." }, 400);
    const products = Array.isArray(body?.products) ? body.products.slice(0, 80).map((p: any) => ({
      name: String(p?.name || "").slice(0, 140),
      price_egp: Number(p?.price_egp || 0),
      region: String(p?.region || "Global").slice(0, 40),
      stock: p?.stock == null ? null : Number(p.stock),
      description: String(p?.description || "").slice(0, 300),
    })) : [];
    const history = Array.isArray(body?.history) ? body.history.slice(-8).map((m: any) => ({
      role: m?.role === "user" ? "user" : "assistant",
      content: String(m?.text || "").slice(0, 1200),
    })).filter((m: any) => m.content) : [];
    const instructions = [
      "You are the customer-support assistant for GHONEMY STORE, an Egypt-based digital gaming store.",
      "Reply in the language the customer uses; if they write Egyptian Arabic, use clear Egyptian Arabic.",
      "Use only the catalog data supplied in this request for product names, prices, regions and stock.",
      "Never invent prices, products, stock, delivery times, payment details, discounts or order status.",
      "A null stock value means availability is unverified; tell the customer to confirm on official store WhatsApp.",
      "Payment methods are manual/offline unless the catalog explicitly says otherwise. Never claim a payment was processed.",
      "Orders are requests until a human store operator confirms them. Never say an order is paid or delivered without verified order data.",
      "Do not request passwords, PlayStation login details, card numbers, CVV, OTPs or account recovery codes.",
      "Keep replies concise, helpful and professional. Escalate uncertain issues to the store WhatsApp team.",
    ].join("\n");
    const input = history.concat([{
      role: "user",
      content: "Current verified catalog (JSON): " + JSON.stringify(products) + "\n\nCustomer message: " + message
    }]);
    const response = await fetch("https://api.openai.com/v1/responses", {
      method: "POST",
      headers: { "Authorization": "Bearer " + apiKey, "Content-Type": "application/json" },
      body: JSON.stringify({
        model: Deno.env.get("OPENAI_MODEL") || "gpt-6.2-astra",
        instructions,
        input,
        max_output_tokens: 350,
        store: false,
      }),
    });
    const result = await response.json();
    if (!response.ok) {
      console.error("OpenAI Responses API error:", response.status, result?.error?.type || "unknown");
      return json({ error: "AI support is temporarily unavailable." }, 502);
    }
    const answer = typeof result?.output_text === "string" ? result.output_text.trim() :
      (result?.output || []).flatMap((item: any) => item?.content || [])
        .filter((part: any) => part?.type === "output_text")
        .map((part: any) => part.text).join("\n").trim();
    if (!answer) return json({ error: "The assistant returned an empty reply." }, 502);
    return json({ reply: answer.slice(0, 3000) });
  } catch (error) {
    console.error("AI support request failed:", error instanceof Error ? error.message : "unknown");
    return json({ error: "AI support is temporarily unavailable." }, 500);
  }
});

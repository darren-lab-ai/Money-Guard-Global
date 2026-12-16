# Money Guard

Money Guard is a Kivy Android budget tracker. The Android build currently targets
ARM64 devices.

## Exchange rates

Live rates are fetched from `https://open.er-api.com/v6/latest/USD` first. The app
uses the other configured rate providers only if that primary request fails.
Rate requests run in the background so network timeouts do not block the UI.
Use **UPDATE** to retry; the app labels a rate as live or cached and reports when
neither a live nor cached rate is available.

## Gemini AI assistant

The **AI ADVICE** button sends the user's question and a budget summary to their
own HTTPS backend. The summary includes wallet balances, the selected currency,
the current USD exchange rate, and up to 20 recent transactions. The app does
not include or request a Gemini API key; keep that key on the backend. The
backend URL is entered in the app and retained only while the app is running.

The app sends a `POST` request with `Content-Type: application/json`:

```json
{
  "prompt": "How can I reduce my spending?",
  "context": {
    "currency": "USD",
    "exchange_rate_usd": 1.0,
    "wallets": {
      "USD Cash": 100,
      "Local Cash": 50,
      "Mobile Money": 25
    },
    "recent_transactions": ["- 10 from USD Cash - Lunch"]
  }
}
```

The backend should call Gemini using its server-side API key and return JSON:

```json
{"answer": "Your answer for the user"}
```

Only HTTPS backend URLs are accepted. Protect the endpoint against unauthorized
use and avoid logging personal budget data. AI responses are informational, not
financial advice.

# Binance API Error Codes (signed endpoints)

## -1022: Signature for this request is not valid.

**Most common cause on this machine:** Using `requests.get(..., params=dict)` in Python
instead of `urllib.parse.urlencode(sorted(params.items()))` for query string construction.
See `requests` params dict pitfall in SKILL.md.

**Other causes:**
- API secret was rotated on Binance's side and `~/.hermes/.env` is stale
- Clock drift (unlikely — -1021 would fire first)
- Key uses a different signing algorithm (RSA or ED25519, not HMAC)
- Manual f-string query construction (e.g. `"&".join(...)`) — always use
  `urllib.parse.urlencode(sorted(params.items()))` even for simple params

**Diagnostic for -1022:** Use `/api/v3/account` (not SAPI) to isolate the problem:
```python
import hmac, hashlib, urllib.parse, time, urllib.request, json
api_key = "..."   # from env
secret = "..."    # from env
ts = int(time.time() * 1000)
params = {"recvWindow": 5000, "timestamp": ts}
qs = urllib.parse.urlencode(sorted(params.items()))
sig = hmac.new(secret.encode(), qs.encode(), hashlib.sha256).hexdigest()
url = f"https://api.binance.com/api/v3/account?{qs}&signature={sig}"
req = urllib.request.Request(url, headers={"X-MBX-APIKEY": api_key})
try:
    with urllib.request.urlopen(req) as r:
        print("OK:", json.loads(r.read()))
except urllib.error.HTTPError as e:
    print(f"FAIL HTTP {e.code}: {e.read().decode()[:200]}")
```
- HTTP 200 = key is valid, signature is correct, verify environment/sourcing
- -1022 still = signature construction or secret mismatch
- -2015 = key/IP/permission issue

## -2015: Invalid API-key, IP, or permissions for action.

**This error can mean ANY of the following** (impossible to distinguish from
the error message alone):

| Cause | How to detect |
|-------|---------------|
| Key doesn't exist on this domain | Test on testnet — if -2015 there too, key is production-only |
| IP not whitelisted | Check `apiRestrictions` → `ipRestrict: true`; if true, IP whitelist is missing this server's IP |
| Missing permission (e.g. no trade) | Check `apiRestrictions` → `enableFutures` / `enableSpotAndMarginTrading` |
| Key deleted or disabled on Binance | All 4 hosts (api, api1, api2, api3) return -2015. 64-char key exists in .env but Binance doesn't recognize it. |

**Diagnostic steps when -2015 occurs:**

1. **Verify credentials exist**: `env | grep -i binance` — confirm correct variable names (`BINANCE_API_KEY`, `BINANCE_API_SECRET`) and both are 64 characters.
2. **Check clock sync**: `curl -s 'https://api.binance.com/api/v3/time'` — if skew > 1000ms, -1021 is the real issue.
3. **Cross-host probe**: Test all 4 API hosts. If all return -2015, it's a key-level issue, not a routing problem.
4. **Get public IP**: `curl -s https://api.ipify.org` — report this to the user so they can check the IP whitelist.
5. **Try `/api/v3/account`**: If this returns 200 while SAPI endpoints return -2015, the key works but lacks SAPI permissions.

**On this machine (as of Jun 2026):** `ipRestrict: true`, `enableFutures: true`,
`enableReading: true`, `enableSpotAndMarginTrading: false`.

## -1102: Mandatory parameter 'timeinforce' was not sent

LIMIT order on `POST /fapi/v1/order` (futures regular endpoint) without
`timeInForce` parameter. The test endpoint `/fapi/v1/order/test` passes
silently without `timeInForce`, but the production endpoint enforces it.

**Fix:** Always include `&timeInForce=GTC` in non-MARKET, non-STOP order queries.

This is NOT an issue with STOP_MARKET orders (they don't need `timeInForce`)
or the Algo Order API (which handles it differently).

## -4061: Order's position side does not match user's setting

Sent `positionSide` parameter in one-way mode (`dualSidePosition: false`).
Even `positionSide=BOTH` (the documented default) can trigger this error.

**Fix:** Omit `positionSide` entirely in one-way mode.

## -1021: Timestamp for this request is outside of the recvWindow.

Clock drift between this machine and Binance's servers.

```bash
binance_ts=$(curl -s 'https://api.binance.com/api/v3/time' | python3 -c 'import sys,json; print(json.load(sys.stdin)["serverTime"])')
local_ts=$(python3 -c 'import time; print(int(time.time() * 1000))')
echo $((binance_ts - local_ts))
```

If offset > 1000ms, sync NTP or increase `recvWindow` (max 60000).

## 404 on demo SAPI endpoints

This is **not an error** — demo-api.binance.com does not support SAPI endpoints. Endpoints like `/sapi/v1/capital/config/getall` and `/sapi/v1/account/apiRestrictions` return 404. The signed-signature is correct; the endpoint simply doesn't exist in demo. Use `GET /api/v3/account` with signed auth as the health check instead.

### `GET /api/v3/account` response fields

This is the most reliable signed endpoint across mainnet, testnet, and demo.
Response JSON includes:

| Field | Type | Description |
|-------|------|-------------|
| `canTrade` | bool | Whether the key has trade permission |
| `canWithdraw` | bool | Whether the key can withdraw (should be false for API keys) |
| `canDeposit` | bool | Whether the key can deposit |
| `permissions` | array[string] | Permission group identifiers (e.g. `["TRD_GRP_053"]`) |
| `accountType` | string | `"SPOT"`, `"USDT_FUTURES"`, etc. |
| `balances` | array | Current balances (empty array if no funds) |

Typical working production key response:
```json
{
  "canTrade": true,
  "canWithdraw": false,
  "canDeposit": true,
  "permissions": ["TRD_GRP_053"],
  "accountType": "USDT_FUTURES",
  "balances": [],
  ...
}
```

Trying ccxt on demo triggers this because `load_markets()` → `sapiGetCapitalConfigGetall` → 404 → crashes. **Use raw REST with `urllib`.**

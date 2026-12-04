#!/usr/bin/env bash
# Binance API Key Health Check
# Exit 0 if key is valid, 1 if broken. Output is minimal — only errors.
set -euo pipefail

cd "$(dirname "$0")/../../../.."  # ~/.hermes (script is under skills/trading/binance-api/scripts)
source .env 2>/dev/null

# CRITICAL: source alone does NOT export to child processes.
# Python subprocesses need explicit export or `set -a`.
export BINANCE_API_KEY
export BINANCE_API_SECRET

python3 << 'PYEOF'
import os, hmac, hashlib, time, urllib.request, urllib.error, json

api_key = os.environ.get("BINANCE_API_KEY", "")
secret = os.environ.get("BINANCE_API_SECRET", "")
if not api_key or not secret:
    print("CRIT: BINANCE_API_KEY or BINANCE_API_SECRET not set (or not exported)")
    exit(1)

# Verify key/secret length
if len(api_key) != 64:
    print(f"CRIT: BINANCE_API_KEY has length {len(api_key)}, expected 64")
    exit(1)
if len(secret) != 64:
    print(f"CRIT: BINANCE_API_SECRET has length {len(secret)}, expected 64")
    exit(1)

# Check clock skew
try:
    with urllib.request.urlopen("https://api.binance.com/api/v3/time", timeout=10) as r:
        server_time = json.loads(r.read().decode())["serverTime"]
    local_time = int(time.time() * 1000)
    skew = abs(server_time - local_time)
    if skew > 1000:
        print(f"WARN: clock skew {skew}ms > 1000ms — -1021 risk")
except Exception as e:
    print(f"WARN: time sync check failed: {e}")

def sign_url(base_url, extra_params=None):
    ts = int(time.time() * 1000)
    qs = f"recvWindow=5000&timestamp={ts}"
    sig = hmac.new(secret.encode("utf-8"), qs.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{base_url}?{qs}&signature={sig}"

headers = {"X-MBX-APIKEY": api_key}

# Test /sapi/v1/account/status (most permissive signed endpoint)
url = sign_url("https://api.binance.com/sapi/v1/account/status")
req = urllib.request.Request(url, headers=headers)
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        d = json.loads(resp.read().decode())
        if d.get("data") == "Normal":
            exit(0)  # All good — silent exit
        print(f"AUTH FAIL: unexpected response {d}")
        exit(1)
except urllib.error.HTTPError as e:
    body = e.read().decode()
    # Fallback: try /api/v3/account (works on more key types)
    try:
        url2 = sign_url("https://api.binance.com/api/v3/account")
        req2 = urllib.request.Request(url2, headers=headers)
        with urllib.request.urlopen(req2, timeout=10) as resp2:
            d2 = json.loads(resp2.read().decode())
            issues = []
            if not d2.get("canTrade"):
                issues.append("canTrade=false")
            if d2.get("canWithdraw"):
                issues.append("canWithdraw=true (withdrawal key on this machine!)")
            if issues:
                print("WARN: " + "; ".join(issues))
                exit(0)  # non-fatal — key works but limited
            exit(0)  # key works
    except urllib.error.HTTPError:
        # Try all 4 api hosts to confirm it's not a DNS/routing issue
        for host in ["api.binance.com", "api1.binance.com", "api2.binance.com", "api3.binance.com"]:
            try:
                url3 = sign_url(f"https://{host}/sapi/v1/account/status")
                req3 = urllib.request.Request(url3, headers=headers)
                with urllib.request.urlopen(req3, timeout=10):
                    pass  # Shouldn't reach here if first host failed
            except urllib.error.HTTPError:
                pass
        print(f"AUTH FAIL: HTTP {e.code} {body[:300]}")
        exit(1)
    except Exception as e2:
        print(f"AUTH FAIL: {e2}")
        exit(1)
PYEOF

# Short-lived, scoped tokens for an agent acting for a user.
# Simplified for teaching; use a vetted JWT/OAuth library.
import hashlib, hmac, json, time
KEY = b"issuer-signing-key"

def issue(sub, actor, aud, scope, ttl=300):
    claims = {"sub": sub, "act": {"sub": actor}, "aud": aud,
              "scope": scope, "exp": int(time.time()) + ttl}
    body = json.dumps(claims, sort_keys=True)
    sig = hmac.new(KEY, body.encode(), hashlib.sha256).hexdigest()
    return body, sig

def accept(token, me, needed, now=None):
    body, sig = token
    good = hmac.new(KEY, body.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, good):
        return "reject: bad signature"
    c = json.loads(body)
    if c["aud"] != me:
        return "reject: token wasn't issued for this server"
    if (now or time.time()) > c["exp"]:
        return "reject: expired"
    if needed not in c["scope"]:
        return f"reject: scope '{needed}' not granted"
    return f"ok: {c['act']['sub']} acting for {c['sub']}"

t = issue("ana@corp", "agent-7", "crm-mcp", ["contacts:read"])
print(accept(t, "crm-mcp", "contacts:read"))
print(accept(t, "billing-mcp", "contacts:read"))
print(accept(t, "crm-mcp", "contacts:delete"))
print(accept(t, "crm-mcp", "contacts:read", now=time.time() + 600))

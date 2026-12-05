# curl examples

```bash
export HOSTINO_TOKEN=hst_pat_...          # API / MCP → API tokens in the Hostino panel
API=https://api.hostino.ai
AUTH="Authorization: Bearer $HOSTINO_TOKEN"
```

## Services and their due dates (scope `services:read`)

```bash
curl -s -H "$AUTH" "$API/v1/services"
curl -s -H "$AUTH" "$API/v1/services?page=1&per_page=20"     # paginated, with "meta"
```

## Domains (scope `domains:read`)

```bash
curl -s -H "$AUTH" "$API/v1/domains"
curl -s -H "$AUTH" "$API/v1/domains/check?domain=example.ir"   # free? registration and renewal cost
```

## DNS zones (scope `dns:read`)

```bash
curl -s -H "$AUTH" "$API/v1/dns/zones"
```

## Invoices and credit (scopes `invoices:read`, `billing:read`)

```bash
curl -s -H "$AUTH" "$API/v1/invoices"
curl -s -H "$AUTH" "$API/v1/billing/credit"
```

## Errors

```bash
curl -s -i -H "Authorization: Bearer wrong" "$API/v1/services"
# HTTP/1.1 401 …
# X-Request-Id: 2b1c…
# {"error":"inactive_token","request_id":"2b1c…"}
```

Check the rate-limit headers (`X-RateLimit-Remaining`, `X-RateLimit-Reset`) before sending many requests.

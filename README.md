# Hostino API

A REST API to manage your [Hostino](https://www.hostino.ai) account from scripts, CI pipelines and your own apps. It covers services, domains, DNS, SSL, Node.js deploys, WordPress, GPU, one-click apps, invoices, purchases and support tickets.

- **Base URL:** `https://api.hostino.ai`
- **Specification:** [`openapi.json`](openapi.json) (OpenAPI 3.1). The live copy is at `https://api.hostino.ai/openapi.json`.
- **Postman:** [`postman/hostino-api.postman_collection.json`](postman/hostino-api.postman_collection.json)
- **Docs:** [docs.hostino.ai/en/api](https://docs.hostino.ai/en/api/introduction/)

> Status: **public preview** (`1.0.0-alpha`). Using it from an AI assistant instead? See [Hostino-ai/hostino-mcp](https://github.com/Hostino-ai/hostino-mcp).

## Authentication

### API tokens (scripts, CI)

1. In the [Hostino panel](https://panel.hostino.ai), open **API / MCP → API tokens → New token**.
2. Choose a name, an expiry (7, 30, 90 or 365 days) and only the permissions the script needs.
3. Copy the token (`hst_pat_…`). It is shown **once**.

```bash
export HOSTINO_TOKEN=hst_pat_...
curl -H "Authorization: Bearer $HOSTINO_TOKEN" https://api.hostino.ai/v1/services
```

Keep the token in a secret store (for example GitHub Actions secrets), never in code. Revoke it in the same panel page; revoking takes effect immediately.

API tokens can never pay, confirm purchases or open cPanel (`billing:pay`, `orders:confirm` and `hosting:login` are not available for tokens). Those actions always need the account owner.

### OAuth 2.1 (apps acting for a user)

Apps that act for a Hostino user use OAuth 2.1 with PKCE: authorization URL `https://auth.hostino.ai/auth`, token URL `https://auth.hostino.ai/token`. Scopes are listed in the [permissions table](https://github.com/Hostino-ai/hostino-mcp/blob/main/docs/permissions.md).

## Conventions

| Topic | Behavior |
|---|---|
| Format | JSON in and out (`Content-Type: application/json`) |
| Request id | Every response has `X-Request-Id`; error bodies repeat it as `request_id`. Quote it when contacting support |
| Errors | `{"error": "<code>", "request_id": "…"}` with a matching HTTP status: `401` (missing or invalid token), `403` (`insufficient_scope`), `404` (not found or not yours), `409`, `429` |
| Rate limit | 120 requests per minute. `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset` on every response; `429` with a JSON body when exceeded |
| Pagination | List endpoints accept `?page=` and `?per_page=` (max 100). Without them the full list is returned. The response includes `meta` |
| Dates | `YYYY-MM-DD` (Tehran time) |
| Money | Amounts are in IRR (Iranian Rial); the Toman equivalent is included where useful |
| Ownership | Every request works only on the account that owns the token. Other accounts' resources answer `404` |

## Areas

| Area | Examples |
|---|---|
| Account | `GET /v1/services`, `GET /v1/services/{id}`, `GET /v1/domains` |
| Domains | `GET /v1/domains/check`, `GET /v1/domains/{domain}/info`, `POST /v1/domains/{domain}/nameservers` |
| DNS | `GET /v1/dns/zones`, record changes with automatic snapshots |
| SSL | `GET /v1/ssl/certificates`, `POST /v1/ssl/certificates` |
| Deploy | `GET /v1/deploy/targets`, `POST /v1/deployments`, `GET /v1/deployments/{id}` |
| WordPress | `GET /v1/wordpress/sites`, `POST /v1/wordpress/update` |
| GPU | `GET /v1/gpu/catalog`, `GET /v1/gpu/pods` |
| Apps | `GET /v1/apps`, `POST /v1/apps/{id}/start` |
| Sites | `GET /v1/sites/seo-check`, `POST /v1/sites/audit`, `GET /v1/services/{id}/health` |
| Billing | `GET /v1/invoices`, `GET /v1/billing/credit` |
| Purchases | `GET /v1/plans`, `POST /v1/orders/quote`, `POST /v1/purchases` (approved by the owner) |
| Support | `GET /v1/tickets`, `POST /v1/tickets` |

The full list with parameters and responses is in [`openapi.json`](openapi.json).

## Examples

- [curl](examples/curl.md)
- [Node.js: domains that expire soon](examples/node/expiring-domains.mjs)
- [Python: services and due dates](examples/python/services.py)

## Regenerate the Postman collection

```bash
python3 scripts/openapi-to-postman.py openapi.json postman/hostino-api.postman_collection.json
```

## Feedback and security

- **Bugs and requests:** [issues](https://github.com/Hostino-ai/hostino-api/issues).
- **Your own account:** open a ticket in the [panel](https://panel.hostino.ai/?view=support).
- **Vulnerabilities:** report them privately, see [SECURITY.md](https://github.com/Hostino-ai/.github/blob/main/SECURITY.md).

## License

[MIT](LICENSE)

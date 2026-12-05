// Lists your Hostino domains that expire within N days (default 30).
//   HOSTINO_TOKEN=hst_pat_... node expiring-domains.mjs 30
// Needs Node.js 18+ and a token with the `domains:read` scope.
const token = process.env.HOSTINO_TOKEN
if (!token) { console.error('Set HOSTINO_TOKEN (API / MCP → API tokens in the Hostino panel).'); process.exit(1) }
const days = Number(process.argv[2] || 30)

const res = await fetch('https://api.hostino.ai/v1/domains', { headers: { Authorization: `Bearer ${token}` } })
const body = await res.json()
if (!res.ok) { console.error(`HTTP ${res.status}: ${body.error} (request_id ${body.request_id})`); process.exit(1) }

const soon = (body.domains || [])
  .filter((d) => d.status === 'Active' && typeof d.days_until_expiry === 'number' && d.days_until_expiry <= days)
  .sort((a, b) => a.days_until_expiry - b.days_until_expiry)

if (!soon.length) console.log(`No active domain expires in the next ${days} days.`)
for (const d of soon) console.log(`${d.domain.padEnd(32)} expires ${d.expires_on} (${d.days_until_expiry} days)`)

# Deploy

Deploy {{PROJECT_NAME}} to Cloudflare Workers.

## Steps

1. Run `npm run deploy` (runs `wrangler deploy`)
2. Set production secrets: `wrangler secret put API_KEY`

## First-time setup

```bash
wrangler login
npm run deploy
```

## Notes

- Preview deployments: `wrangler deploy --env preview`
- Check logs: `wrangler tail`
- Custom domains are configured in the Cloudflare dashboard or in `wrangler.toml`

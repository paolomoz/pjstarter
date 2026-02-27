# Deploy

Deploy {{PROJECT_NAME}} to Vercel.

## Steps

1. Install Vercel CLI if needed: `npm i -g vercel`
2. Run `vercel` to deploy a preview, or `vercel --prod` for production
3. Set environment variables in the Vercel dashboard or via `vercel env add`

## First-time setup

```bash
vercel link
vercel env add DATABASE_URL
```

## Notes

- Production deploys happen automatically on push to `main` (if GitHub integration is connected)
- Preview deploys are created for every PR

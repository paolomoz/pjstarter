# Deploy

Deploy {{PROJECT_NAME}} (backend + frontend).

## Backend

Deploy the FastAPI backend to Fly.io, Railway, or similar:

```bash
cd backend
fly launch
fly secrets set DATABASE_URL=... SECRET_KEY=...
fly deploy
```

## Frontend

Deploy the Next.js frontend to Vercel:

```bash
cd frontend
vercel --prod
```

Set `NEXT_PUBLIC_API_URL` to the deployed backend URL in Vercel environment variables.

## Notes

- Deploy backend first, then configure frontend with the backend URL
- Ensure CORS is configured on the backend to allow the frontend domain

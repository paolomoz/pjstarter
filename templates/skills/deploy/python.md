# Deploy

Deploy {{PROJECT_NAME}} to a cloud environment.

## Steps

1. Build: `docker build -t {{PROJECT_NAME}} .`
2. Push image to registry
3. Deploy to your platform (Railway, Fly.io, AWS, etc.)

## Fly.io deployment

```bash
fly launch
fly secrets set DATABASE_URL=...
fly deploy
```

## Railway deployment

```bash
railway login
railway init
railway up
```

## Notes

- Ensure all environment variables from `.env.example` are set in production
- Use `uvicorn src.main:app --host 0.0.0.0 --port $PORT` as the start command

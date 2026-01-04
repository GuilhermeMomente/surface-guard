
import httpx, asyncio

async def probe_http_async(target):
    async with httpx.AsyncClient(timeout=5) as c:
        r = await c.get(target)
        return {
            "status": r.status_code,
            "headers": dict(r.headers),
            "body": r.text[:500]
        }

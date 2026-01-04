
from checks.base import BaseCheck

class RateLimit(BaseCheck):
    def run(self, ctx):
        if not ctx.http: return []
        h = ctx.http["headers"]
        if not any(k.lower().startswith("x-ratelimit") for k in h.keys()):
            return [{
                "title":"Rate-Limit Not Detected",
                "impact":"medium",
                "auth_required":False,
                "detail":"No rate-limit headers observed"
            }]
        return []

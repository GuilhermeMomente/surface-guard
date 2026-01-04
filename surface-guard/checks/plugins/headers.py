
from checks.base import BaseCheck

class Headers(BaseCheck):
    def run(self, ctx):
        if not ctx.http: return []
        missing = []
        for h in ["Content-Security-Policy","X-Frame-Options","Strict-Transport-Security"]:
            if h not in ctx.http["headers"]:
                missing.append(h)
        if missing:
            return [{
                "title":"Missing Security Headers",
                "impact":"high",
                "auth_required":False,
                "detail":",".join(missing)
            }]
        return []

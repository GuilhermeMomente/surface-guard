
from checks.base import BaseCheck

class CORS(BaseCheck):
    def run(self, ctx):
        if not ctx.http: return []
        h = ctx.http["headers"]
        if h.get("Access-Control-Allow-Origin")=="*" and h.get("Access-Control-Allow-Credentials")=="true":
            return [{
                "title":"Insecure CORS",
                "impact":"high",
                "auth_required":False,
                "detail":"Wildcard with credentials"
            }]
        return []

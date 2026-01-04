
from checks.base import BaseCheck
import base64, json

class JWTCheck(BaseCheck):
    def run(self, ctx):
        if not ctx.http: return []
        auth = ctx.http["headers"].get("Authorization","")
        if "Bearer " not in auth: return []
        try:
            token = auth.split()[1]
            payload = token.split('.')[1] + '=='
            data = json.loads(base64.urlsafe_b64decode(payload))
            issues = []
            if "exp" not in data: issues.append("no exp")
            if "aud" not in data: issues.append("no aud")
            if issues:
                return [{
                    "title":"Weak JWT Claims",
                    "impact":"medium",
                    "auth_required":True,
                    "detail":",".join(issues)
                }]
        except:
            pass
        return []

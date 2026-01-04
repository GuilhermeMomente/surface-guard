
from checks.base import BaseCheck

class OpenAPIDiff(BaseCheck):
    def run(self, ctx):
        if not ctx.openapi or not ctx.http: return []
        extras = []
        for f in ctx.openapi.get("fields",[]):
            pass
        # conservative placeholder
        return []

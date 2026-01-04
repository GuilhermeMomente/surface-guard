
class ScanContext:
    def __init__(self, target, http=None, tcp=None, ssh=None, openapi=None):
        self.target = target
        self.http = http
        self.tcp = tcp
        self.ssh = ssh
        self.openapi = openapi
        self.findings = []

    def to_dict(self):
        return {
            "target": self.target,
            "findings": self.findings
        }

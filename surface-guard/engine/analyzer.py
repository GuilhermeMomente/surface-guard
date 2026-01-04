
import asyncio
from engine.context import ScanContext
from engine.plugin_loader import load_plugins
from engine.scoring import score_finding
from core.http_probe import probe_http_async
from core.tcp_probe import probe_tcp
from core.ssh_probe import probe_ssh
from openapi.loader import load_openapi
from reports.json_report import json_report
from reports.html_report import html_report

class Analyzer:
    def __init__(self, target, openapi_path=None):
        self.target = target
        self.openapi = load_openapi(openapi_path) if openapi_path else None
        self.plugins = load_plugins()
        self.ctx = ScanContext(target, openapi=self.openapi)

    def run(self, http=False, tcp=False, ssh=False):
        if http:
            self.ctx.http = asyncio.run(probe_http_async(self.target))
        if tcp:
            self.ctx.tcp = probe_tcp(self.target)
        if ssh:
            self.ctx.ssh = probe_ssh(self.target)

        for p in self.plugins:
            for f in p.run(self.ctx):
                self.ctx.findings.append(score_finding(f))

    def export(self, path, fmt):
        if fmt == "json":
            json_report(path, self.ctx.to_dict())
        else:
            html_report(path, self.ctx.to_dict())

import unittest
from profile_route import route

class RouteTests(unittest.TestCase):
    base = dict(transport="orca-terminal-command",workspace_scope="disposable",
        needs_tools=False,enabled=True,independent_task=True,family="codex",
        version="0.180.0",orca_version="1.4.328",model="gpt-6-luna",
        effort="medium",session="new",fast="off",sandbox="read-only",mode="canary",service_tier="default",approval="never",web_search="disabled")
    def test_exact_topics_and_capabilities(self):
        for topic in ("audit.worker-result.no-tools","resource.accounting.no-tools"):
            r=route(topic,**self.base)
            self.assertEqual(r["profile"],"no-tool-lean")
            self.assertIn("--no-subagents",r["args"])
            self.assertFalse(r["productionAuthorized"])
        self.assertEqual(route("audit.evidence.packet",**self.base)["decision"],"hold")
        pinned=route("audit.evidence.packet",**self.base,packet_verified=True,packet_digest="a"*64)
        self.assertEqual(pinned["args"],["--no-read-memories"])
        self.assertEqual(pinned["packetDigest"],"a"*64)
        self.assertEqual(route("audit.evidence.read-only",**(self.base|{"needs_tools":True}))["args"],["--no-read-memories"])
        for topic in ("audit.evidence.read-only","unknown","workspace.retention"):
            self.assertEqual(route(topic,**self.base)["decision"],"hold")
    def test_fail_closed(self):
        for changes in ({"transport":"native-chat"},{"transport":"worker-start"},
                        {"transport":"bot"},{"workspace_scope":"live"},{"session":"existing"},
                        {"enabled":False},{"independent_task":False},{"fast":"on"},
                        {"mode":"production"},{"family":"dsh"},{"version":"0.181.0"},
                        {"orca_version":"1.4.329"},{"needs_tools":True},{"sandbox":"workspace-write"},{"service_tier":"fast"},{"approval":"on-request"},
                        {"web_search":"live"},{"packet_verified":True},{"packet_digest":"a"*64}):
            r=route("audit.worker-result.no-tools",**(self.base|changes))
            self.assertEqual(r["decision"],"hold",changes)
            self.assertEqual(r["args"],[])
            self.assertFalse(r["productionAuthorized"])

if __name__=="__main__":unittest.main()

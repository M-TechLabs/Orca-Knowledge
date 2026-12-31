import importlib.util
import json
import pathlib
import tempfile
import unittest

spec=importlib.util.spec_from_file_location("role_context",pathlib.Path(__file__).with_name("role_context.py"))
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class ContextTests(unittest.TestCase):
    def test_attribution_uses_only_unique_response_items(self):
        rows=[
            {"type":"session_meta","payload":{"base_instructions":{"text":"PRIVATE BASE"}}},
            {"type":"response_item","payload":{"type":"additional_tools","id":"t1","tools":[{"name":"functions","tools":[{}]}]}},
            {"type":"response_item","payload":{"type":"message","id":"d1","role":"developer","content":[{"type":"input_text","text":"PRIVATE DEV"}]}},
            {"type":"response_item","payload":{"type":"message","id":"u1","role":"user","content":[{"type":"input_text","text":"<INSTRUCTIONS>PRIVATE USER</INSTRUCTIONS>"}]}},
            {"type":"world_state","payload":{"state":{"agents_md":"PRIVATE USER"}}},
            {"type":"turn_context","payload":{"model":"gpt-6-luna","effort":"medium","approval_policy":"never","sandbox_policy":{"type":"read-only"}}},
            {"type":"event_msg","payload":{"type":"token_count","info":{"total_token_usage":{"input_tokens":100,"cached_input_tokens":20,"output_tokens":5,"total_tokens":105}}}},
            {"type":"event_msg","payload":{"type":"task_complete","duration_ms":12}}
        ]
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"rollout.jsonl"
            p.write_text("\n".join(json.dumps(x) for x in rows),encoding="utf-8")
            r=mod.attribute(p)
            self.assertEqual(r["developerBlocksBytes"],[[11]])
            self.assertEqual(r["input"],100)
            self.assertEqual(r["uncachedInput"],80)
            self.assertNotIn("PRIVATE",json.dumps(r))
            self.assertEqual(r["toolNamespaces"][0]["toolCount"],1)
            p.write_text("\n".join(json.dumps(x) for x in rows+[rows[-1]]),encoding="utf-8")
            with self.assertRaises(ValueError):mod.attribute(p)
    def test_opt_in_plans_and_rollback(self):
        base=dict(family="codex",version="0.180.0",orca_version="1.4.328",model="gpt-6-luna",effort="medium",surface="terminal",session="new",fast="off",sandbox="read-only",mode="canary",enabled=True,independent_task=True)
        self.assertEqual(mod.plan("memory-light",**base)["args"],["--no-read-memories"])
        self.assertIn("--no-subagents",mod.plan("no-tool-lean",**base,no_tools=True)["args"])
        self.assertEqual(mod.plan("no-tool-lean",**base)["args"],[])
        for change in ({"enabled":False},{"mode":"production"},{"family":"dsh"},{"session":"existing"},{"fast":"on"},{"independent_task":False},{"surface":"chat"},{"version":"0.181.0"}):
            self.assertEqual(mod.plan("memory-light",**(base|change))["args"],[])

if __name__=="__main__":unittest.main()

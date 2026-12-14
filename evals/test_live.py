"""Exercise the live adapter without credentials or network access."""
import json
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/skill-behavioral-testing/scripts'))
import live

case = json.loads(Path(__file__).with_name('live-cases.json').read_text())[0]


def simulate(*args, cwd, **kwargs):
    (cwd / 'input.txt').write_text('corrected')
    return live.subprocess.CompletedProcess(args, 0, json.dumps({'result': '3 2', 'total_cost_usd': 0.01}))


with patch.object(live.subprocess, 'run', simulate):
    assert live.run_case(case, 'pt', 'claude', 'fixture', 5)['status'] == 'failed'
    change = dict(case, mode='implement', expected='corrected')
    assert live.run_case(change, 'en', 'claude', 'fixture', 5)['status'] == 'completed'
with patch.object(live.subprocess, 'run', side_effect=FileNotFoundError()):
    assert live.run_case(case, 'en', 'codex', 'fixture', 5)['status'] == 'error'
events = [{'type': 'item.completed', 'item': {'type': 'agent_message', 'text': 'ok'}},
          {'type': 'turn.completed', 'usage': {'input_tokens': 7}}]
assert live.parse_output('codex', '\n'.join(map(json.dumps, events))) == ('ok', {'input_tokens': 7}, None)

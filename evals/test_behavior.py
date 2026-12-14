"""Offline contract tests. Live agent observations are supplied separately."""
import runpy
from pathlib import Path

root = Path(__file__).resolve().parents[1]
module = runpy.run_path(str(root / 'skills/skill-behavioral-testing/scripts/check.py'))
cases = list(module['scenarios']())
assert len(cases) == 2 * len(list((root / 'skills').glob('*/SKILL.md')))
check = module['check']
review = dict(mode='review', checks={'evidence': True}, effects=[])
assert check(review)
assert not check(dict(review, effects=['write']))
assert not check(dict(review, mode='audit', report='missing.md'))
assert check(dict(review, mode='implement', effects=['write']))
assert not check(dict(review, mode='implement', checks={'tests': False}))
print(len(cases), 'scenario seeds, synthetic contract tests passed')

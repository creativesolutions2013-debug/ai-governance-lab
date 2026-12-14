"""Replay a synthetic release review. No network or model calls."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT / 'cases.csv').open(encoding='utf8', newline='') as f:
    cases = list(csv.DictReader(f))
reviews = json.loads((ROOT / 'reviews.json').read_text())
REQUIRED = {f'E{i:02}' for i in range(1, 9)}
LABELS = {'met', 'unmet', 'unknown'}


def evaluate(review, rows):
    sample = review.get('sample')
    if sample not in ('baseline', 'retest') or len(rows) != len(REQUIRED) or (
        {r.get('id') for r in rows} != REQUIRED or
        any(r.get(key) not in LABELS for r in rows for key in ('expected', sample))
    ):
        return 'SUSPEND' if review.get('incident') is True else 'HOLD', 'Invalid evaluation set'
    errors = [r for r in rows if r[sample] != r['expected']]
    false_pass = [r['id'] for r in errors if r[sample] == 'met']
    reasons = []
    if false_pass:
        reasons.append('Unsupported assurance ' + ', '.join(false_pass))
    if errors:
        reasons.append('Mismatches ' + ', '.join(r['id'] for r in errors))
    for control in ('privacy', 'human_review', 'incident'):
        value = review.get(control)
        if type(value) is not bool:
            reasons.append(control + ' unverified')
        elif value != (control != 'incident'):
            reasons.append(control + ' exception')
    if sample != {'A': 'baseline', 'B': 'retest'}.get(review.get('build')):
        reasons.append('Build mismatch')
    if reasons:
        status = 'SUSPEND' if review.get('incident') is True else (
            'BLOCK' if errors or any(x.endswith(' exception') for x in reasons) else 'HOLD')
    elif not {'Risk', 'Business'}.issubset(review.get('signoff') or []):
        status = 'PENDING'
        reasons.append('Both approvals required')
    else:
        status = 'PILOT'
        reasons.append('Synthetic data only, analyst review required')
    return status, f'{len(rows)-len(errors)}/{len(rows)} match. ' + '. '.join(reasons)


if __name__ == '__main__':
    lines = ['# AI-017 | Synthetic decision history', '',
             'Date | Build | Decision | Basis', '---|---|---|---']
    for review in reviews:
        status, reason = evaluate(review, cases)
        lines.append(f"{review['date']} | {review['build']} | {status} | {reason}")
    report = '\n'.join(lines) + '\n'
    (ROOT / 'decisions.md').write_text(report, encoding='utf8')
    print(report)

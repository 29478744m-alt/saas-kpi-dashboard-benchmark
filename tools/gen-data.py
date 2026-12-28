"""Rebuild channel facts and the offline snapshot from the original monthly CSV."""
import csv
import json
import random
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
assets = root / 'assets'
rng = random.Random(11601)
names = ['Organic', 'Paid', 'Referral']


def split(total, weights):
    quotas = [total * w / sum(weights) for w in weights]
    result = list(map(int, quotas))
    order = sorted(range(3), key=lambda i: quotas[i] - result[i], reverse=True)
    for i in order[:total - sum(result)]:
        result[i] += 1
    return result


with (assets / 'kpi-monthly.csv').open() as source:
    monthly = [{k: v if k == 'month' else json.loads(v) for k, v in row.items()}
               for row in csv.DictReader(source)]
channels = []
active = split(820, [48, 32, 20])
for row in monthly:
    row['converted'] = round(row['trials'] * row['trial_conversion'])
    parts = [dict(month=row['month'], channel=name) for name in names]
    for key, weights in [('new_users', [42, 38, 20]), ('churned_users', [38, 46, 16]),
                         ('trials', [40, 43, 17]), ('converted', [44, 32, 24])]:
        counts = split(row[key], [w * rng.uniform(.8, 1.2) for w in weights])
        for part, count in zip(parts, counts):
            part[key] = count
    for i, part in enumerate(parts):
        active[i] += part['new_users'] - part['churned_users']
        part['active_users'] = active[i]
    assert sum(active) == row['active_users']
    channels.extend(parts)

plans = [dict(plan=name, users=n, mrr_share=share) for name, n, share in
         [('Starter', 916, .22), ('Growth', 737, .41), ('Scale', 340, .37)]]
headline = {k: monthly[-1][k] for k in ('mrr', 'churn_rate', 'ltv', 'trial_conversion', 'active_users')}
data = dict(generated='synthetic, seed 11601, no real business data', currency='USD',
            monthly=monthly, plans=plans, headline=headline, channels=channels)
snapshot = json.dumps(data, indent=2)
(assets / 'kpi-data.json').write_text(snapshot + '\n')
with (assets / 'kpi-channels.csv').open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=channels[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(channels)
page = root / 'app/index.html'
html, count = re.subn(r'const DATA=.*?;\n', 'const DATA=' + snapshot + ';\n', page.read_text(), flags=re.S)
assert count == 1
page.write_text(html)

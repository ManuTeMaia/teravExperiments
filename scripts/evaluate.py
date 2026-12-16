"""Offline session scoring. No provider or image access."""
import argparse
import csv
import json
import math
import random
import re
from collections import Counter, defaultdict
from pathlib import Path


def quantile(values, p):
    return sorted(values)[math.ceil(len(values)*p)-1] if values else None


def paired(a, b, keys, target):
    diff = [int(b[k] == target)-int(a[k] == target) for k in keys if k in a and k in b]
    if not diff:
        return {'paired': 0}
    rng = random.Random(6816)
    samples = [sum(rng.choices(diff, k=len(diff)))/len(diff) for _ in range(2000)]
    return dict(paired=len(diff), gained=diff.count(1), lost=diff.count(-1),
                delta=sum(diff)/len(diff), ci95=[quantile(samples, q) for q in (.025, .975)])


class Evaluation:
    def __init__(self, config, truth, events):
        self.groups = defaultdict(list)
        self.arms = config['arms'].copy()
        self.answers = defaultdict(dict)
        self.cost = Counter()
        self.duration = Counter()
        self.pending = set()
        for pair in config['pairs']:
            k = pair['pair_key']
            self.groups[truth[k]].append(k)
        for e in events:
            k, arm, stage = e['id'].split('/')
            if stage == 'images':
                arm += '+C2'
                if arm not in self.arms:
                    self.arms.append(arm)
            if e['kind'] == 'start':
                self.pending.add(e['id'])
                continue
            self.pending.remove(e['id'])
            self.cost[arm] += e['usd']
            self.duration[arm, k] += e['ms']
            if stage in ('text', 'images'):
                self.answers[arm][k] = e['result']['answer']['state']

    def report(self):
        out = {'pending_calls': len(self.pending), 'arms': {}, 'comparisons': {}}
        for arm in self.arms:
            answers = self.answers[arm]
            times = [self.duration[arm, k] for k in answers]
            metrics = dict(estimatedUsd=self.cost[arm], completed=len(times),
                           usd_per_complete=self.cost[arm]/len(times) if times and
                           len(times) == sum(map(len, self.groups.values())) else None,
                           p50_ms=quantile(times, .5), p95_ms=quantile(times, .95))
            for g, keys in self.groups.items():
                counts = Counter(answers.get(k, 'missing') for k in keys)
                definite = counts['present']+counts['not_seen']
                correct = counts['present' if g == 'P' else 'not_seen']
                metrics[g] = dict(n=len(keys), counts=counts, present_rate=counts['present']/len(keys),
                                  coverage=definite/len(keys),
                                  correct_among_definite=correct/definite if definite else None)
            out['arms'][arm] = metrics
        contrasts = [('R0', 'R1'), ('R2', 'R3'), ('R0', 'R2'), ('R1', 'R3')]
        contrasts += [(a[:-3], a) for a in self.arms if a.endswith('+C2')]
        for a, b in contrasts:
            if a in self.arms and b in self.arms:
                out['comparisons'][b+' minus '+a] = {
                    g: paired(self.answers[a], self.answers[b], keys, 'present' if g == 'P' else 'not_seen')
                    for g, keys in self.groups.items()}
        return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--run', required=True)
    args = parser.parse_args()
    if not re.fullmatch('[A-Za-z0-9_-]+', args.run):
        parser.error('Invalid run')
    path = Path('runs') / args.run
    config = json.loads((path/'config.json').read_text())
    with open('private/pair_keys.csv', encoding='utf-8-sig') as f:
        truth = {r['pair_key']: r['class'] for r in csv.DictReader(f) if r['split'] != 'reserve'}
    events = [json.loads(s) for s in (path/'calls.jsonl').read_text().splitlines()]
    report = Evaluation(config, truth, events).report()
    text = json.dumps(report, indent=2)
    (path/'summary.json').write_text(text)
    print(text)

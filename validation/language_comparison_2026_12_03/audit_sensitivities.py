#!/usr/bin/env python3
"""Retrospective audit controls, separate from the frozen primary diagnostic."""
from pathlib import Path
import hashlib
import json
import re
import numpy as np


def main():
    source = Path(__file__).with_name('numeric_evidence.npz')
    assert hashlib.sha256(source.read_bytes()).hexdigest() == 'cb751fc2dd9c4409148062f449ba064a1ba8eb0ca2ea9fba2c5e5b72dc2c858a'
    with np.load(source, allow_pickle=False) as data:
        names = data['languages'].tolist()
        types = data['types'].tolist()
        weights = data['weights']
        real = data['real'].astype(float) * weights[:, None, None]
        null = data['null_hits'].astype(float) / 64 * weights[:, None, None]
        source_ids = data['source_ids'].tolist()
        source_real = data['page_real']
        source_null = data['page_null']
    real_total, null_total = real.sum(axis=0), null.sum(axis=0)
    leave_one = (real_total - real) / (null_total - null)
    leave_one_summary = {}
    for name in ['czech', 'slovak']:
        index = names.index(name)
        differences = leave_one[:, 0, 1] - leave_one[:, index, 1]
        assert np.all(differences > 0)
        leave_one_summary[name] = {'minimum': float(differences.min()),
                                   'maximum': float(differences.max()),
                                   'nonpositive_deletions': int((differences <= 0).sum())}
    order = sorted(range(len(types)), key=lambda i: (-int(weights[i]), types[i]))
    exclusions = []
    for count in [0, 1, 5, 10, 20, 50]:
        removed = order[:count]
        lifted = (real_total - real[removed].sum(axis=0)) / (null_total - null[removed].sum(axis=0))
        exclusions.append({'removed_types': count,
                           'removed_tokens': int(weights[removed].sum()),
                           'croatian_minus_czech_prefix_lift': float(lifted[0, 1] - lifted[names.index('czech'), 1]),
                           'croatian_minus_slovak_prefix_lift': float(lifted[0, 1] - lifted[names.index('slovak'), 1])})
    assert exclusions[-1]['removed_tokens'] == 11940
    assert all(row['croatian_minus_czech_prefix_lift'] > 0 and row['croatian_minus_slovak_prefix_lift'] > 0 for row in exclusions)

    prefix = [re.match(r'^(f\d+)', sid).group(1) for sid in source_ids]
    groups = sorted(set(prefix))  # lexical order is part of seed reproducibility
    assert len(groups) == 102
    group_index = {group: index for index, group in enumerate(groups)}
    grouped_real = np.zeros((len(groups), len(names), 2))
    grouped_null = np.zeros_like(grouped_real)
    for i, group in enumerate(prefix):
        grouped_real[group_index[group]] += source_real[i]
        grouped_null[group_index[group]] += source_null[i]
    assert np.array_equal(grouped_real.sum(axis=0), real_total)
    assert np.array_equal(grouped_null.sum(axis=0), null_total)
    rng = np.random.default_rng(2026120304)
    replicates = []
    for _ in range(40):
        sample = rng.integers(0, len(groups), size=(100, len(groups)))
        denominator = grouped_null[sample].sum(axis=1)
        assert np.all(denominator > 0)
        replicates.append(grouped_real[sample].sum(axis=1) / denominator)
    samples = np.concatenate(replicates)
    comparisons = {}
    for i, name in enumerate(names[1:], 1):
        delta = samples[:, 0, 1] - samples[:, i, 1]
        comparisons[name] = {
            'paired_ci95': np.quantile(delta, [.025, .975], method='linear').tolist(),
            'six_contrast_adjusted_interval': np.quantile(delta, [.05 / 12, 1 - .05 / 12], method='linear').tolist(),
        }
    expected_rounded = {'slovenian': [.362, .726], 'czech': [.848, 1.227],
                        'slovak': [.599, .881], 'polish': [.528, .882],
                        'italian': [-.016, .298], 'latin': [-.414, .041]}
    for name, expected in expected_rounded.items():
        assert [round(x, 3) for x in comparisons[name]['six_contrast_adjusted_interval']] == expected
    result = {
        'design': 'Retrospective audit sensitivity; does not replace the primary word-type diagnostic',
        'upstream_audit_run': 'a94a4d1a-8db0-832d-abd5-73ac42cdc5a6',
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'numpy': np.__version__, 'type_count': len(types), 'token_count': int(weights.sum()),
        'leave_one_type_out': leave_one_summary, 'top_frequency_exclusions': exclusions,
        'top_50_removed_token_fraction': 11940 / int(weights.sum()),
        'source_id_group_regex': '^(f\\d+)', 'group_order': 'lexicographic ascending',
        'group_ids': groups, 'group_count': len(groups),
        'bootstrap_replicates': 4000, 'bootstrap_seed': 2026120304,
        'prefix_tier_grouped_contrasts': comparisons,
        'limitations': [
            'Numbered source prefixes are computational groups, not newly adjudicated physical leaves.',
            'Fixed inherited key, dictionaries, transcription and null draws remain unchanged.',
            'Grouping asks a different sampling question from the primary weighted word-type bootstrap.',
            'Exclusion checks report point estimates, not new significance tests.',
            'Historical-language identity, scribal dependence and geographical provenance remain unresolved.',
        ],
    }
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Conditional catalogue arithmetic and selected lexical diagnostics only."""
from collections import Counter, defaultdict
import json
import unicodedata


def fold(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text.lower())
                   if not unicodedata.combining(c))


def edit_distance(a, b):
    previous = list(range(len(b) + 1))
    for i, left in enumerate(a, 1):
        current = [i]
        for j, right in enumerate(b, 1):
            current.append(min(current[-1] + 1, previous[j] + 1,
                               previous[j - 1] + (left != right)))
        previous = current
    return previous[-1]


def calculate():
    addresses = defaultdict(list)
    for leaf in range(13, 277):
        addresses[leaf - 12].append([leaf, 'r'])
        addresses[leaf - 11].append([leaf, 'v'])
    live = {a: [surface for surface in surfaces
                if surface[0] not in {13, 24, 25}]
            for a, surfaces in addresses.items()}
    assert Counter(map(len, live.values())) == {2: 259, 1: 4, 0: 2}
    assert sum(map(len, live.values())) == 522
    assert [a for a, surfaces in live.items() if not surfaces] == [1, 13]
    assert [a for a, surfaces in live.items() if len(surfaces) == 1] == [2, 12, 14, 265]
    pairs = [('doličiti', 'dolučiti'), ('Přísloví', 'proslavê'),
             ('podstata', 'postata'), ('podstata', 'postava')]
    lexical = []
    for a, b in pairs:
        aa, bb = fold(a), fold(b)
        distance = edit_distance(aa, bb)
        lexical.append({'a': a, 'b': b, 'folded': [aa, bb],
                        'distance': distance,
                        'similarity': 1 - distance / max(len(aa), len(bb))})
    assert [row['similarity'] for row in lexical] == [.875, .625, .875, .75]
    skeleton = lambda word: ''.join(c for c in word if c not in 'aeiou')
    assert skeleton('slava') == skeleton('slovo') == 'slv'
    return {
        'original_leaves_numbered': 264,
        'original_surfaces_numbered': sum(map(len, addresses.values())),
        'distinct_addresses': len(addresses),
        'missing_numbered_leaves': [13, 24, 25],
        'surviving_numbered_surfaces': sum(map(len, live.values())),
        'survivors_per_address': dict(Counter(map(len, live.values()))),
        'empty_addresses': [a for a, surfaces in live.items() if not surfaces],
        'single_surface_addresses': {a: surfaces for a, surfaces in live.items()
                                    if len(surfaces) == 1},
        'address_69_surfaces': addresses[69],
        'address_76_surfaces': addresses[76],
        'selected_lexical_pairs': lexical,
        'slava_skeleton': skeleton('slava'),
        'slovo_skeleton': skeleton('slovo'),
    }


if __name__ == '__main__':
    print(json.dumps(calculate(), indent=2))

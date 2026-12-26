"""Find a missing recipient distinction in a finite set of exact-effect worlds."""
import argparse
from collections import Counter
from itertools import permutations, product
import json
from pathlib import Path


def canonical(value):
    return json.dumps(value, sort_keys=True, allow_nan=False)


def collision(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Supply a nonempty array of worlds")
    seen, labels, first = {}, set(), None
    for row in rows:
        if not isinstance(row, dict) or not {"world","input","effect"} <= row.keys():
            raise ValueError("Each world needs world, input and effect")
        name = row["world"]
        if not isinstance(name, str) or not name.strip() or name in labels:
            raise ValueError("Use distinct nonempty string world labels")
        labels.add(name)
        key, effect = canonical(row["input"]), canonical(row["effect"])
        old = seen.setdefault(key, row)
        if first is None and canonical(old["effect"]) != effect:
            first = [old, row]
    return first


def check(ok, label):
    if not ok:
        raise ValueError("Failed demonstration " + label)


def demo():
    # Janus. 8 architectures x 8 environments, bit index 8*w + e.
    cases = list(product((0, 1), repeat=6))
    mask = (1 << 64) - 1
    a,b,c,p,d,k = [sum(r[j] << i for i,r in enumerate(cases)) for j in range(6)]
    send = (p | ~a) & (~d | ~b) & mask
    record = send & (k | ~c)
    want = p & ~d
    bad = (send ^ want) | (record ^ (want & k))
    for i,(persist, dedup, ack, saved, duplicate, received) in enumerate(cases):
        s = (saved or not persist) and (not duplicate or not dedup)
        t = s and (received or not ack)
        w = saved and not duplicate
        for plane, expected in [(send,s),(record,t),(bad,s != w or t != (w and received))]:
            check(((plane >> i) & 1) == expected, "bit comparison")
    # Challenge the terminal proxy by checking all event prefixes.
    waits = [('P','A'),('Q','F'),('P','B')]
    outcomes = {}
    for mode in ('position', 'ticket'):
        end = every = 0
        for order in permutations(range(3)):
            for repetitions in (1,2):
                pending = dict(enumerate(waits))
                ready, actual, ok = set(), [], True
                for pos,i in enumerate(j for j in order for _ in range(repetitions)):
                    ready.add(i)
                    key = pos if mode == 'position' else i
                    if key in pending:
                        actual.append(pending.pop(key))
                    ok &= Counter(actual) == Counter(waits[u] for u in ready)
                every += ok
                end += Counter(actual) == Counter(waits)
        outcomes[mode] = dict(terminal=end, every_prefix=every, schedules=12)
        check(end == 12 and every == (1 if mode == 'position' else 12), mode)
    # Empty partitions and repeated spaces are included.
    strings = [''.join(s) for n in range(4) for s in product('ab ', repeat=n)]
    rows, revised = [], []
    for i,(left,right) in enumerate(product(strings, repeat=2)):
        l, r = Counter(left.split()), Counter(right.split())
        x, y = left.split(' ')[-1], right.split(' ')[0]
        expected = Counter((left + right).split())
        inp = [l,r,len(left),len(right)]
        rows.append(dict(world=str(i),input=inp,effect=expected))
        revised.append(dict(world=str(i),input=[l,r,x,y],effect=expected))
        result = l + r
        if x and y:
            result[x] -= 1
            result[y] -= 1
            result[x+y] += 1
        check(+result == expected, "partition recomposition")
    check(collision(rows) and not collision(revised), "boundary distinction")
    return dict(bit_cases=len(cases), failure_mask=f"{bad:016X}",
                continuation=outcomes, partition_pairs=len(rows))


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    if args.demo == bool(args.file):
        parser.error("Choose either --demo or a file")
    if args.demo:
        print(json.dumps(demo(), indent=2))
        return 0
    try:
        rows = json.loads(args.file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        pair = collision(rows)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(dict(worlds=len(rows), counterexample=pair), indent=2))
    return int(pair is not None)


if __name__ == "__main__":
    raise SystemExit(main())

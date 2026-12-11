import os
import sys

os.umask(0o022)


def solve(data):
    it = list(map(int, data.split()))
    if not it:
        return -1
    n = it[0]
    if n <= 1:
        return 0
    if it[1] < n - 1:
        return -1
    us = it[2::3]
    vs = it[3::3]
    ws = it[4::3]
    del it
    seen = set(us)
    seen.update(vs)
    if len(seen) < n:
        return -1
    del seen
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    wmin = min(ws)
    wmax = max(ws)
    if wmax - wmin <= 65536:
        buckets = [[] for _ in range(wmax - wmin + 1)]
        for u, v, w in zip(us, vs, ws):
            if u != v:
                buckets[w - wmin].append((u << 16) | v)
        del us, vs, ws
        for bi, bucket in enumerate(buckets):
            w = bi + wmin
            for uv in bucket:
                u = uv >> 16
                v = uv & 65535
                x = u
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                ru = x
                x = v
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                rv = x
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        return total
        return -1
    order = sorted(range(len(ws)), key=ws.__getitem__)
    for i in order:
        u = us[i]
        v = vs[i]
        if u == v:
            continue
        x = u
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        ru = x
        x = v
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        rv = x
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = "/input/" + name
            out_path = "/output/" + name[:-3] + ".out"
            break
    if in_path is None:
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")
        return
    with open(in_path, "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs("/output", exist_ok=True)
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, (str(ans) + "\n").encode())
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()

import os
from _heapq import heappush, heappop, heapify

try:
    from _json import make_scanner
except ImportError:
    make_scanner = None

BIG = 1 << 62
_SEP = bytes.maketrans(b" \n", b",,")


class _Ctx:
    object_hook = None
    parse_int = int
    parse_float = float
    parse_constant = None
    strict = True
    object_pairs_hook = None
    memo = {}


_SCAN = make_scanner(_Ctx()) if make_scanner is not None else None


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(src)[0]
    with open(src + "/" + name, "rb") as fh:
        raw = fh.read()
    if _SCAN is not None:
        # The input is plain integers separated by single spaces and
        # newlines, so turning those separators into commas yields a
        # JSON array that the C scanner in _json parses in one pass,
        # far cheaper than splitting and converting token by token.
        nums = _SCAN((b"[" + raw.rstrip().translate(_SEP) + b"]").decode(), 0)[0]
    else:
        nums = list(map(int, raw.split()))
    lines = []
    p = 1
    push = heappush
    pop = heappop
    for _ in range(nums[0]):
        n = nums[p]
        m = nums[p + 1]
        s = nums[p + 2]
        p += 3
        hubs = nums[p:p + s]
        p += s
        q = p
        p += 3 * m
        if m == 0 or s == n:
            lines.append(f"{s} 0")
            continue
        end = q + 3 * m
        if m > n * n:
            # Dense small map: most roads are parallel copies, so keep
            # only the cheapest road per ordered pair in a matrix and
            # relax whole rows instead of every parallel road.
            inf = 1 << 60
            mat = [[inf] * n for _ in range(n)]
            it = iter(nums[q:end])
            for u, v, w in zip(it, it, it):
                row = mat[u]
                if w < row[v]:
                    row[v] = w
            dist = [inf] * n
            heap = []
            for h in hubs:
                dist[h] = 0
                push(heap, (0, h))
            cnt = 0
            total = 0
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                cnt += 1
                total += d
                if cnt == n:
                    break
                for v, wv in enumerate(mat[u]):
                    nd = d + wv
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
            lines.append(f"{cnt} {total}")
            continue
        shift = (n - 1).bit_length()
        mask = (1 << shift) - 1
        adj = [[] for _ in range(n)]
        it = iter(nums[q:end])
        [adj[u].append((w << shift) | v) for u, v, w in zip(it, it, it)]
        # Roads arrive in random order, so a short sample of the weights
        # tells whether a full scan for the maximum is worth paying for.
        wmax = -1
        if n >= 128 and m >= 512 and max(nums[q + 2:q + 146:3]) <= 255:
            wmax = max(nums[q + 2:end:3])
        if wmax == 0:
            seen = bytearray(n)
            stack = []
            for h in hubs:
                seen[h] = 1
                stack.append(h)
            cnt = 0
            while stack:
                u = stack.pop()
                cnt += 1
                for e in adj[u]:
                    v = e & mask
                    if not seen[v]:
                        seen[v] = 1
                        stack.append(v)
            lines.append(f"{cnt} 0")
            continue
        dist = [BIG] * n
        cnt = 0
        total = 0
        if 0 < wmax <= 255:
            size = 1
            while size <= wmax:
                size <<= 1
            bmask = size - 1
            buckets = [[] for _ in range(size)]
            for h in hubs:
                dist[h] = h
                buckets[0].append(h)
            dheap = [0]
            while dheap:
                d = pop(dheap)
                b = buckets[d & bmask]
                base = d << shift
                for u in b:
                    if dist[u] != base + u:
                        continue
                    cnt += 1
                    total += d
                    if cnt == n:
                        break
                    for e in adj[u]:
                        y = base + e
                        v = e & mask
                        if y < dist[v]:
                            dist[v] = y
                            nd = y >> shift
                            bb = buckets[nd & bmask]
                            if not bb:
                                push(dheap, nd)
                            bb.append(v)
                if cnt == n:
                    break
                buckets[d & bmask] = []
        else:
            heap = hubs
            for h in hubs:
                dist[h] = h
            heapify(heap)
            while heap:
                x = pop(heap)
                u = x & mask
                if x != dist[u]:
                    continue
                cnt += 1
                total += x >> shift
                if cnt == n:
                    break
                base = x - u
                for e in adj[u]:
                    y = base + e
                    v = e & mask
                    if y < dist[v]:
                        dist[v] = y
                        push(heap, y)
        lines.append(f"{cnt} {total}")
    with open(dst + "/" + name[:-3] + ".out", "w") as fh:
        fh.write("\n".join(lines) + "\n")


main()

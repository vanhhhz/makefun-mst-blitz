import os
p = os.listdir('/input')[0]
it = map(int, open('/input/' + p, 'rb').read().split())
n, m = next(it), next(it)
out = '/output/' + p[:-2] + 'out'
if n == 1:
    open(out, 'w').write('0\n')
elif m < n - 1:
    open(out, 'w').write('-1\n')
else:
    def solve(it, n):
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it) if u != v]
        edges.sort()
        parent = [-1] * n
        total = 0
        rem = n - 1
        for e in edges:
            uv = e & 0xFFFFFFFF
            u = uv >> 16
            v = uv & 0xFFFF
            while (pu := parent[u]) >= 0:
                if (ppu := parent[pu]) >= 0:
                    parent[u] = ppu
                u = pu
            while (pv := parent[v]) >= 0:
                if (ppv := parent[pv]) >= 0:
                    parent[v] = ppv
                v = pv
            if u != v:
                if parent[u] > parent[v]:
                    u, v = v, u
                parent[u] += parent[v]
                parent[v] = u
                total += e >> 32
                rem -= 1
                if rem == 0:
                    return total
        return -1
    open(out, 'w').write(f'{solve(it, n)}\n')

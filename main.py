import os
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    case_id = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]

    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    ans = ["-1"] * q

    # No edges: only s == t is reachable.
    if m == 0:
        k = 3
        for i in range(q):
            if nums[k] == nums[k + 1]:
                ans[i] = "0"
            k += 2
        with open(os.path.join("/output", case_id + ".out"), "w") as fh:
            fh.write("\n".join(ans) + "\n")
        return

    adj = [[] for _ in range(n)]
    k = 3
    for _ in range(m):
        adj[nums[k]].append((nums[k + 1], nums[k + 2]))
        k += 3

    # Group queries by source; s == t is answered 0 right away.
    by_src = {}
    for i in range(q):
        s = nums[k]
        t = nums[k + 1]
        k += 2
        if s == t:
            ans[i] = "0"
        else:
            lst = by_src.get(s)
            if lst is None:
                by_src[s] = [(i, t)]
            else:
                lst.append((i, t))

    if by_src:
        dist = [0] * n
        seen = [0] * n
        done = [0] * n
        mark = 0
        heappop_local = heappop
        heappush_local = heappush
        for s, qlist in by_src.items():
            targets = set()
            for _, t in qlist:
                targets.add(t)
            mark += 1
            seen[s] = mark
            dist[s] = 0
            heap = [(0, s)]
            found = {}
            remaining = len(targets)
            while heap and remaining:
                d, u = heappop_local(heap)
                if d != dist[u] or done[u] == mark:
                    continue
                done[u] = mark
                if u in targets:
                    found[u] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if seen[v] != mark or nd < dist[v]:
                        seen[v] = mark
                        dist[v] = nd
                        heappush_local(heap, (nd, v))
            for i, t in qlist:
                d = found.get(t)
                if d is not None:
                    ans[i] = str(d)

    with open(os.path.join("/output", case_id + ".out"), "w") as fh:
        fh.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()

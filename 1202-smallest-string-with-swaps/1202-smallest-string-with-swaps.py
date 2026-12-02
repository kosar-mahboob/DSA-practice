class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra
        
        for u, v in pairs:
            union(u, v)
        
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
        
        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, ch in zip(sorted(indices), chars):
                res[i] = ch
        
        return ''.join(res)
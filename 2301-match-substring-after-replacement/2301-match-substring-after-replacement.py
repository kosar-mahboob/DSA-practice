class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # map[old] = set of possible new characters
        replace_map = defaultdict(set)
        for old, new in mappings:
            replace_map[old].add(new)
            
        n, m = len(s), len(sub)
        
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if sub[j] != s[i + j]:
                    if s[i + j] not in replace_map[sub[j]]:
                        match = False
                        break
            if match:
                return True
                
        return False
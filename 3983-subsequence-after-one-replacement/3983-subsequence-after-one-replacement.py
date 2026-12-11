class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        
        # prefix[i] = earliest index in t to match s[0..i-1]
        prefix = [0] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            prefix[i+1] = j + 1
            j += 1
            
        # If s is already a subsequence of t, 0 replacements needed
        if prefix[n] <= m:
            return True
            
        # suffix[i] = latest index in t to match s[i..n-1]
        suffix = [0] * (n + 1)
        j = m - 1
        suffix[n] = m
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            suffix[i] = j
            j -= 1
            
        # Check if we can replace s[i] with some t[k] such that the rest fits
        for i in range(n):
            # We need an available character in t between prefix[i] and suffix[i+1]
            # prefix[i] is the earliest available index for s[i]
            # suffix[i+1] is the index where s[i+1] is matched
            if prefix[i] <= suffix[i+1] - 1:
                return True
                
        return False
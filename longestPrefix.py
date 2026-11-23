# 「快乐前缀」 是在原字符串中既是 非空 前缀也是后缀（不包括原字符串自身）的字符串。
# 给你一个字符串 s，请你返回它的 最长快乐前缀。如果不存在满足题意的前缀，则返回一个空字符串 "" 。
#
# 自己写的longestPrefix_slow，用查最长子序列的方式先找前缀s[:i]能匹配到s[1:]的最长子序列，然后
# 拿着这个长度找后缀进一步缩小长度。这个算法虽然过了，但比较慢
#
# longestPrefix是利用KMP算法里的前缀函数。nxt[i]是子串 s[:i+1] 的快乐前缀的长度。
# 每次循环开始意味着s[:i]的完美前缀是s[:prefix]，如果s[i]=s[prefix]，就都+1.否则，由于s[:i]的后缀
# 是匹配s[:prefix]的，也就是说s[:prefix]的快乐前缀是s[:i]的后缀，所以prefix可以回撤到s[:prefix]
# 的快乐前缀的位置来继续比较。
class Solution:
    def longestPrefix(self, s: str) -> str:
        n = len(s)
        nxt = [0] * n
        i,prefix = 1,0
        while i < n:
            if s[i] == s[prefix]:
                prefix += 1
                nxt[i] = prefix
                i += 1
            else:
                if prefix == 0: i += 1
                else:
                    prefix = nxt[prefix - 1]
        return s[:nxt[-1]]

    def longestPrefix_slow(self, s: str) -> str:
        n = len(s)
        start = 1
        while True:
            i, j = 0, start
            while j < n:
                if s[i] == s[j]:
                    i += 1
                j += 1
            # print(f"i:{i},j:{j},start:{start}")
            if i == n-start:
                return s[:i]
            else:
                start = n-i
            p, q = i-1, n-1
            while p >= 0:
                if s[p] == s[q]:
                    q -= 1
                p -= 1
            if n-(q+1) == i:
                return s[:i]
            else:
                start = max(q+1, start)
        return ""

if __name__=='__main__':
    s = Solution()
    print(s.longestPrefix('ababcababab')) #abab
    print(s.longestPrefix('aabcaaa')) #aa
    print(s.longestPrefix('abcabcdab')) #ab
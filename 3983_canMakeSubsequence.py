###
# 3983. 一次替换后的子序列
# 给你两个由小写英文字母组成的字符串 s 和 t。
# 你最多可以选择 s 中的一个下标，并将该下标处的字符 替换 为任意小写英文字母。
# 如果可以使 s 成为 t 的一个 子序列，则返回 true；否则返回 false。
# 子序列 是指通过删除另一个字符串中的某些字符或不删除任何字符，并且不改变剩余字符相对顺序后得到的字符串。
#
# 开始有前后缀分离的方法，先求后缀数组suf,suf[i]表示不修改的情况下s[i:]是 t[suf[i]:]的子序列，然后求前缀数组的同时
# 检查是不是某一个字母改变后可以和后缀的子序列拼起来，如果有就返回 True。
# 后来发现用两个游标的方法更简单易懂。j0表示不改变的情况下s[0:j0)是 t 的子序列，j1 表示改变一次的情况下
# s[0:j1)是 t 的子序列。在遍历t 的字符过程中，移动这两个游标直到t 结束。如果新遇到的字符t[i]==s[j1],
# 那么 j1 可以+1，否则不变，或者更新为 j0+1（就是变更 j0 后的字符）。如果 t[i]==s[j0]，那么j0可以+1.
# 这里面有一些代码细节很容易出错，记录了不少 case。
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        # s[0:j0) is subsequence of t without change
        # s[0:j1) is subsequence of t with one change
        j0 = j1 = 0
        for ch in t:
            if s[j1] == ch:
                j1 += 1
            # if s[j1] != ch, we can use s[j0] and change s[j0+1] to any ch in t[s[j0]+1:]
            j1 = max(j1, j0 + 1)
            if j1 == len(s):
                return True
            if s[j0] == ch:
                j0 += 1
        return False

    def canMakeSubsequence2(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n == 1:
            return True
        suf = [-1] * n
        ti = m - 1
        for i in range(n-1, -1, -1):
            while ti >= 0 and s[i] != t[ti]:
                ti -= 1
            if ti < 0:
                break
            suf[i] = ti
            ti -= 1
        # print(suf)
        ti = 0
        pre = -1
        for i in range(n):
            if i < n-1 and suf[i+1] > pre+1 or i == n-1 and pre+1 < m:
                return True
            while ti < m and s[i] != t[ti]:
                ti += 1
            if ti >= m:
                return False
            pre = ti
            ti += 1

        return False

if __name__ == '__main__':
    solution = Solution()
    tests = [('cat', 'chat', True), 
             ('plane', 'apple', False), 
             ('zz', 'zyayb', True),
             ('xs', 'tusvu', True),
             ('xs', 'x', False),
             ('ikl', 'hkgi', False),
             ('x', 'y', True),
             ('bbb', 'yab', False)]
    for s, t, r in tests:
        print(f"s={s}, t={t}, r={solution.canMakeSubsequence(s, t)}, expected:{r}")

    for s, t, r in tests:
        print(f"s={s}, t={t}, r={solution.canMakeSubsequence2(s, t)}, expected:{r}")
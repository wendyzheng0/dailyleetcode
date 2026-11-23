
# 给定一个字符串 s，你可以通过在字符串前面添加字符将其转换为回文串。找到并返回可以用这种方式转换的最短回文串。
#
# 自己写的shortestPalindrome_slow，没想到用切片这样比较就过了，python真神奇。
# 看了别人的方法shortestPalindrome没看懂，问了DSH，原来是贪心地找reversed(s[:last])的子序列
# 然后一步一步缩小范围直到找到回文的前缀。shortestPalindrome2和shortestPalindrome是类似的。
class Solution:
    def shortestPalindrome(self, s: str) -> str:
        last = len(s)
        while True:
            i = 0
            for j in range(last - 1, -1, -1):
                if s[i] == s[j]:
                    i += 1
            print(i)
            if i == last: break
            last = i
        return s[last:][::-1] + s

    def shortestPalindrome2(self, s: str) -> str:
        n = len(s)
        i = 0
        for j in range(n - 1, -1, -1):
            if s[i] == s[j]:
                i += 1
        if i == n:
            return s
        suffix = s[i:]
        return suffix[::-1] + self.shortestPalindrome(s[:i]) + suffix  # 关键：两侧都有

    def shortestPalindrome_slow(self, s: str) -> str:
        if len(s) < 2:
            return s
        ret = s[1:][::-1] + s
        idx = s.find(s[0], 1)
        while idx > 0:
            if s[:(idx+1)//2] == s[idx:(idx)//2:-1]:
                ret = s[idx+1:][::-1] + s
            idx = s.find(s[0], idx+1)
        return ret

if __name__ == '__main__':
    solution = Solution()
    # print(solution.shortestPalindrome('aacecaaabb'))
    print(solution.shortestPalindrome('abcdba'))
    print(solution.shortestPalindrome('aaaabcabcbaaa'))
# 你需要从空字符串开始 构造 一个长度为 n 的字符串 s ，构造的过程为每次给当前字符串 前面 添加 一个 字符。构造过程中得到的所有字符串编号为 1 到 n ，其中长度为 i 的字符串编号为 si 。
# 比方说，s = "abaca" ，s1 == "a" ，s2 == "ca" ，s3 == "aca" 依次类推。
# si 的 得分 为 si 和 sn 的 最长公共前缀 的长度（注意 s == sn ）。
 #给你最终的字符串 s ，请你返回每一个 si 的 得分之和 。
#
# 自己做的超时了，看了题解，原来是用扩展KMP算法（Z函数）来解。最核心的在于尽可能重用上一次比较的结果（Z窗口）
# 这里z[i]是s和s[i:]的最长公共前缀长度，因此s[i:i+z[i]]=s[:z[i]]。当求后面的z[j]（j > i)的时候，
# 如果i < j < i+z[i]，z[j]至少是z[j-i]，因为s[j:i+z[i]]=s[j-i:z[i]]，这一段在求z[j-i]的时候已经比较过了。
# 如果z[j-i]>=z[i]-j+1，那就可以尽可能利用z[i]的成果，从z[i]-j+1继续比较求z[j]，否则，z[j]=z[j-i]。
class Solution:
    def sumScores(self, s: str) -> int:
        n = len(s)
        z = [0] * n
        l, r = 0, 0
        for i in range(1, n):
            if i <=r:
                if z[i-l] < r-i+1:
                    z[i] = z[i-l]
                else:
                    z[i] = r-i+1
            while i+z[i] < n and s[i+z[i]] == s[z[i]]:
                l, r = i, i + z[i]
                z[i] += 1
        return sum(z) + n

if __name__=='__main__':
    s = Solution()
    print(s.sumScores('babab')) #9
    print(s.sumScores('azbazbzaz')) #14
    print(s.sumScores('aabcaabxaaaz')) #22
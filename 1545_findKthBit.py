###
# 给你两个正整数 n 和 k，二进制字符串  Sn 的形成规则如下：
# S1 = "0"
# 当 i > 1 时，Si = Si-1 + "1" + reverse(invert(Si-1))
# 其中 + 表示串联操作，reverse(x) 返回反转 x 后得到的字符串，而 invert(x) 则会翻转 x 中的每一位（0 变为 1，而 1 变为 0）。
#
# 例如，符合上述描述的序列的前 4 个字符串依次是：
# S1 = "0"
# S2 = "011"
# S3 = "0111001"
# S4 = "011100110110001"
# 请你返回  Sn 的 第 k 位字符 ，题目数据保证 k 一定在 Sn 长度范围以内。
#
# 从后往前一步步推第k位是由前面的哪一位转换过来的。
class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        # len[i] = 1 + len[i - 1] * 2, len[1] = 1
        # len[i-1] = len[i] // 2
        # s[n][k] =
        # 1. s[n-1][k] when k < len[n-1]
        # 2. 1 when k == len[n-1]
        # 3. reverse(invert(s[n-1]))[k-len[n-1]-1]
        #    = invert(s[n-1])[len[n-1]-1-(k-len[n-1]-1)]
        #    = invert(s[n-1])[len[n-1]*2-k]
        #    = invert(s[n-1][len[n-1]*2-k])
        # example:
        # len1=1, len2=3, len3=7, len4=15
        # when n=3, k=5 -> k=4, res = s3[4]
        # k > len2(3), res = invert(s2[3*2-4]) = invert(s2[2])
        # s2[2], n=2, k=2
        # k > len1(1), res = invert(s1[1*2-2]) = invert(s1[0]) = invert('0') = '1'
        # back, s3[4] = invert(s2[2]) '0'
        k -= 1
        inverted = False
        lens = [0] * (n + 1)
        lens[1] = 1
        for i in range(2, n + 1):
            lens[i] = lens[i - 1] * 2 + 1
        while n >= 1:
            if n == 1 and k == 0:
                return '0' if not inverted else '1'
            n1len = lens[n - 1]
            if k < n1len:
                n -= 1
            elif k == n1len:
                return '1' if not inverted else '0'
            else:
                n -= 1
                k = n1len * 2 - k
                inverted = not inverted
        return None

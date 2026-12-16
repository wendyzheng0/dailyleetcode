###
# 3561. 移除相邻字符
# 给你一个由小写英文字母组成的字符串 s。
# 你 必须 在字符串 s 中至少存在两个 连续 字符时，反复执行以下操作：
# 移除字符串中 最左边 的一对按照字母表 连续 的相邻字符（无论是按顺序还是逆序，例如 'a' 和 'b'，或 'b' 和 'a'）。
# 将剩余字符向左移动以填补空隙。
# 当无法再执行任何操作时，返回最终的字符串。
# 注意：字母表是循环的，因此 'a' 和 'z' 也视为连续。
#
# 开始用字母转成数字的方法，提交后发现速度不快。后来发现只有 26 个字母，于是创建每个字母相邻字母的映射表，这样就大大加速了。
###
import string


class Solution:
    def resultingString(self, s: str) -> str:
        alph = string.ascii_lowercase
        adj = {alph[v]: alph[v-1]+alph[(v+1)%26] for v in range(26)}
        stack = []
        for ch in s:
            if stack and stack[-1] in adj[ch]:
                stack.pop(-1)
            else:
                stack.append(ch)
        return ''.join(stack)  

    def resultingString_slow(self, s: str) -> str:
        intlist = [ord(ch) - ord('a') for ch in s]
        n = len(intlist)
        stack = []
        def iscontinue(a, b):
            return abs(a-b) == 1 or (a, b) in [(0, 25), (25, 0)]
        for v in intlist:
            if stack and iscontinue(stack[-1], v):
                stack.pop(-1)
            else:
                stack.append(v)
        # print(stack)
        return ''.join([chr(v + ord('a')) for v in stack])

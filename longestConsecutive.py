# 最长连续序列
# 给定一个未排序的整数数组 nums ，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。
# 请你设计并实现时间复杂度为 O(n) 的算法解决此问题。
#
# 开始的时候想构建连续数字的链，然后每条链遍历得到最长长度。提交后发现这个方法很慢。
# 然后就通过集合汇集所有数据然后从每个连续子串的最小数字开始求每个子串的长度
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        allnums = set(nums)
        ret = 0
        for num in nums:
            if num-1 in allnums:
                continue
            x = num + 1
            while x in allnums:
                x += 1
            ret = max(ret, x - num)
            if ret * 2 >= len(nums):
                break
        return ret

    def longestConsecutive_slow(self, nums: list[int]) -> int:
        num2idx = {num: i for i, num in enumerate(nums)}
        n = len(nums)
        if n < 1:
            return 0
        p = [-1] * n
        for i, num in enumerate(nums):
            if num-1 in num2idx:
                p[i] = num2idx[num-1]
        d = [-1] * n
        def getlen(idx):
            if d[idx] != -1:
                return d[idx]
            if p[idx] == -1:
                d[idx] = 1
            else:
                d[idx] = getlen(p[idx]) + 1
            return d[idx]
        for i, num in enumerate(nums):
            d[i] = getlen(i)
        return max(d)
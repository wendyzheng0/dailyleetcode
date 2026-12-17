###
# 3872. 替换最多一个元素后的最长等差子数组
# 给你一个整数数组 nums。
# 如果子数组中相邻元素的差值是一个常数，那么这个子数组被称为 等差子数组。
# 你可以将 nums 中的 最多 一个元素替换为任意一个 整数。然后，从 nums 中选择一个等差子数组。
# 返回一个整数，该整数表示你可以选择的 最长 等差子数组的长度。
# 子数组 是数组中一段连续的元素序列。
#
# 这题跟昨天的3738 很像，只是换成了等差数列，情况变得复杂了。用了前缀后缀分离方法，速度一般。
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pre = [1] + [2] * (n-1)
        suf = [2] * (n-1) + [1]
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                pre[i] = pre[i-1] + 1
        for i in range(n-3, -1, -1):
            if nums[i] - nums[i+1] == nums[i+1] - nums[i+2]:
                suf[i] = suf[i+1] + 1
        ret = 0
        # print(pre)
        # print(suf)
        for i in range(2, n-2):
            s = max(pre[i], suf[i]) + 1
            diff1 = nums[i-1] - nums[i-2]
            diff2 = (nums[i+2] - nums[i+1])
            if nums[i-1] + diff1 == nums[i+1] - diff1:
                if diff1 == diff2:
                    s = max(s, pre[i-1] + 1 + suf[i+1])
                else:
                    s = max(s, pre[i-1] + 2)
            if nums[i+1] - diff2 == nums[i-1] + diff2 and diff1 != diff2:
                s = max(s, suf[i+1] + 2)
            ret = max(ret, s)
        if nums[0] - nums[2] == (nums[2] - nums[3]) * 2:
            ret = max(ret, suf[2] + 2)
        if nums[n-1] - nums[n-3] == (nums[n-3] - nums[n-4]) * 2:
            ret = max(ret, pre[n-3] + 2)
        ret = max(ret, pre[n-2]+1, suf[1]+1)
        return ret

###
# 3738. 替换至多一个元素后最长非递减子数组
# 给你一个整数数组 nums。
# 你被允许 最多 将数组中的一个元素替换为任何其他整数值。
# 返回在执行至多一次替换后，可以获得的 最长非递减子数组 的长度。
# 子数组 是数组中的一段连续的元素序列。
# 如果数组中的每个元素都大于或等于其前一个元素（如果存在），则称该数组为 非递减 的。
#
# 开始用动态规划方法做，调了很久没调通，换了分开前后缀非递减序列的方式循环三次过了。
# 回头终于调通了动态规划的方法

class Solution:
    def longestSubarray2(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        # pre[i] 是以nums[i]结尾的最长非递减子数组长度
        pre = [1] * n
        # suf[i] 是以nums[i]开头的最长非递减子数组长度
        suf = [1] * n
        ret = 1
        for i in range(1, n):
            if nums[i-1] <= nums[i]:
                pre[i] = pre[i-1] + 1
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                suf[i] = suf[i+1] + 1
        for i in range(1, n-1):
            s = max(pre[i-1], suf[i+1])+1
            if nums[i-1] <= nums[i+1]:
                s = max(s, pre[i-1] + 1 + suf[i+1])
            ret = max(ret, s)
        ret = max(ret, suf[1]+1, pre[n-2]+1)
        # print(pre)
        # print(suf)
        return ret
    
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        len0 = len1 = 1
        pre = 0
        ret = 1
        for i in range(1, n):
            # print(f"{len0}, {len1}, {pre}")
            tmp = len0
            if nums[i-1] <= nums[i]:
                len0 += 1
                len1 += 1
            else:
                len0 = 1
                len1 = 0
            if i >= 2 and nums[i-2] <= nums[i]:
                len1 = max(len1, pre + 2)
            else:
                len1 = max(len1, 2)
            pre = tmp
            ret = max(ret, tmp+1, len1)
        return ret

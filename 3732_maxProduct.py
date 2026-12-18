###
# 3732. 一次替换后的三元素最大乘积
# 给你一个整数数组 nums。
# 你 必须 将数组中的 恰好一个 元素替换为范围 [-10^5, 10^5]（包含边界）内的 任意 整数。
# 在进行这一替换操作后，请确定从修改后的数组中选择 任意三个互不相同的下标 对应的元素所能得到的 最大乘积 。
# 返回一个整数，表示可以达到的 最大乘积 。
#
# 由于-10^5 <= nums[i] <= 10^5，可替换的数也在这个范围，于是只需要找出绝对值最大的两个数，相乘后再乘以 100000就好了。
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        top1 = top2 = -1
        for v in nums:
            v = abs(v)
            if v > top2:
                if v > top1:
                    top2 = top1
                    top1 = v
                else:
                    top2 = v

        product = top1 * top2
        if product == 0:
            return 0
        else:
            return 100000 * product

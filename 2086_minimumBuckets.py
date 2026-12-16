###
# 2086. 喂食仓鼠的最小食物桶数
# 给你一个下标从 0 开始的字符串 hamsters ，其中 hamsters[i]  要么是：
# 'H' 表示有一个仓鼠在下标 i ，或者
# '.' 表示下标 i 是空的。
# 你将要在空的位置上添加一定数量的食物桶来喂养仓鼠。如果仓鼠的左边或右边至少有一个食物桶，就可以喂食它。更正式地说，如果你在位置 i - 1 或者 i + 1 放置一个食物桶，就可以喂养位置为 i 处的仓鼠。
# 在 空的位置 放置食物桶以喂养所有仓鼠的前提下，请你返回需要的 最少 食物桶数。如果无解请返回 -1 。
#
# 这题本身不难，记录下来是因为发现别人想到了一种更便捷的方法。这是控制思维的转变。

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        temp = 'H' + hamsters + 'H'
        if 'HHH' in temp:
            return -1
        return hamsters.count('H') - hamsters.count('H.H')

    def minimumBuckets_complicated(self, hamsters: str) -> int:
        lastidx = -10
        n = len(hamsters)
        idx = 0
        cnt = 0
        while idx < n:
            if hamsters[idx] == 'H':
                if lastidx + 1 == idx:
                    # print(f"{idx} eats {lastidx}")
                    lastidx = -10
                    idx += 1
                else:
                    if idx + 1 < n and hamsters[idx + 1] == '.':
                        lastidx = idx + 1
                        # print(f"put {lastidx} for {idx}")
                        cnt += 1
                        idx += 2
                    elif idx - 1 >= 0 and hamsters[idx - 1] == '.':
                        # print(f"put {idx - 1} for {idx}")
                        cnt += 1
                        idx += 1
                    else:
                        return -1
            else:
                idx += 1
        return cnt

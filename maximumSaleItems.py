# 购买最多物品数目 I
# 给你一个二维整数数组 items，其中 items[i] = [factori, pricei] 表示下标为 i 的物品。同时给你一个整数 budget。
# 每种物品都有无限个可供购买。你可以购买任意数量的任意物品，但购买物品的总花费最多为 budget。
# 购买物品后，你可以根据以下规则获得免费的物品：
# 如果你购买了若干个物品 i，所有满足 j != i 且 factori 可以整除 factorj 的物品 j ，你都能 免费 获得一份。
# 重复购买物品 i 不能 再获取额外的免费物品。
# 如果免费物品 j 是通过购买不同种类的物品获得的，那么同一种物品 j 可以被免费获得多次。
# 返回你在购买物品花费最多为 budget 的前提下，能够获得的 物品最大总数 ，包括购买的物品和免费的物品。
#
# 本来傻傻的写了三重循环枚举各个budget下面各种物品可能买的数量，结果超时了。
# 后来看了灵神的解法，先把问题简化为0-1背包问题，因为如果最优解买了多种物品，
# 那么肯定是各种价格更高的物品个买一个，剩下的钱全买最便宜的物品。
from typing import List
from collections import Counter
from math import inf

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        # x[i][j], max number of items when buget is i, buys items 0..j
        # x[i][j+1] = x[i-price[j+1]][j] + c[i]
        # (c[i] is number of items get when buy item i first time)
        # ret = max(x[:][n] + (budget-i)//minprice)
        fac = Counter(f for f, _ in items)
        n = len(items)
        p = [0] * n
        for i, [f, _] in enumerate(items):
            p[i] = sum(fac[fk] for fk in fac.keys() if fk % f == 0)
        # print(p)
        g = [0] * (budget + 1)
        min_price = inf
        for i, [_, price] in enumerate(items):
            min_price = min(min_price, price)
            for j in range(budget, price-1, -1):
                g[j] = max(g[j], g[j-price] + p[i])
        return max(gi + (budget-i)//min_price for i, gi, in enumerate(g))


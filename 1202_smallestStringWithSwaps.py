###
# 给你一个字符串 s，以及该字符串中的一些「索引对」数组 pairs，其中 pairs[i] = [a, b] 表示字符串中的两个索引（编号从 0 开始）。
# 你可以 任意多次交换 在 pairs 中任意一对索引处的字符。
# 返回在经过若干次交换后，s 可以变成的按字典序最小的字符串。
#
# 用并查集把连通的块都找出来，然后针对每个连通块把字母排序并赋值
###
from collections import defaultdict
from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        def getparent(idx):
            if arr[idx] == idx:
                return idx
            arr[idx] = getparent(arr[idx])
            return arr[idx]
            
        n = len(s)
        arr = [i for i in range(n)]
        for [a, b] in pairs:
            pa = getparent(a)
            pb = getparent(b)
            # arr[pa] = pb
            if pa < pb:
                arr[pb] = pa
            else:
                arr[pa] = pb

        # find parent and their ids, you must record down
        # to avoid searching out in next loop
        idlist = defaultdict(list)
        for i in range(n):
            idlist[getparent(i)].append(i)
        res = [''] * n
        for idx in idlist.values():
            chars = sorted([s[i] for i in idx])
            for ch, i in zip(chars, idx):
                res[i] = ch
        return ''.join(res)

if __name__ == '__main__':
    solution = Solution()
    s = "dcab"
    pairs = [[0,3],[1,2],[0,2]]
    print(solution.smallestStringWithSwaps(s, pairs))#abcd
    s = "cba"
    pairs = [[0,1],[1,2]]
    print(solution.smallestStringWithSwaps(s, pairs))#abc
    s = "dcab"
    pairs = [[0,3],[1,2]]
    print(solution.smallestStringWithSwaps(s, pairs)) #bacd
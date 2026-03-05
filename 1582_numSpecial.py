from typing import List

###
# 给定一个 m x n 的二进制矩阵 mat，返回矩阵 mat 中特殊位置的数量。
# 如果位置 (i, j) 满足 mat[i][j] == 1 并且行 i 与列 j 中的所有其他元素都是 0（行和列的下标从 0 开始计数），那么它被称为 特殊 位置。
#
# 遍历mat计算各行各列的和并把和为一的行列记录下来。然后检查每对和为一的行列并检查交点是不是1，如果是就是一个特殊位置。
class Solution:
    def numSpecial(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        rowsum, colsum = [0] * m, [0] * n
        validrow, validcol = [], []
        res = 0
        for i in range(m):
            for j in range(n):
                rowsum[i] += mat[i][j]
                colsum[j] += mat[i][j]
            if rowsum[i] == 1:
                validrow.append(i)
        for j in range(n):
            if colsum[j] == 1:
                validcol.append(j)
        for i in validrow:
            for j in validcol:
                if mat[i][j] == 1:
                    res += 1
        return res

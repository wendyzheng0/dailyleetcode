from typing import List
###
# 请你设计 Excel 中的基本功能，并实现求和公式。
# 实现 Excel 类：
# Excel(int height, char width)：用高度 height 和宽度 width 初始化对象。该表格是一个大小为 height x width 的整数矩阵 mat，其中行下标范围是 [1, height] ，列下标范围是 ['A', width] 。初始情况下，所有的值都应该为 零 。
# void set(int row, char column, int val)：将 mat[row][column] 的值更改为 val 。
# int get(int row, char column)：返回 mat[row][column] 的值。
# int sum(int row, char column, List<String> numbers)：将 mat[row][column] 的值设为由 numbers 表示的单元格的和，并返回 mat[row][column] 的值。此求和公式应该 长期作用于 该单元格，直到该单元格被另一个值或另一个求和公式覆盖。其中，numbers[i] 的格式可以为：
# "ColRow"：表示某个单元格。
# 例如，"F7" 表示单元格 mat[7]['F'] 。
# "ColRow1:ColRow2"：表示一组单元格。该范围将始终为一个矩形，其中 "ColRow1" 表示左上角单元格的位置，"ColRow2" 表示右下角单元格的位置。
# 例如，"B3:F7" 表示 3 <= i <= 7 和 'B' <= j <= 'F' 的单元格 mat[i][j] 。
# 注意：可以假设不会出现循环求和引用。
# 例如，mat[1]['A'] == sum(1, "B")，且 mat[1]['B'] == sum(1, "A") 。
#
# 分别记录表格里每个格子的值和公式。sum公式记录公式所在行列以及由哪些格子的值的和组成（一个格子可以用多次）。每次更新一个格子的时候，遍历公式并更新受影响的格子。
# 更新包括set和sum函数。更新的时候要注意更新公式列表。
class Excel:

    def __init__(self, height: int, width: str):
        self.height = height
        self.widthi = ord(width) - ord('A') + 1
        self.data = [[0] * self.widthi for _ in range(self.height)]
        self.sumfunc = []

    def set(self, row: int, column: str, val: int) -> None:
        rowidx, colidx = row - 1, ord(column) - ord('A')
        for i in range(len(self.sumfunc)):
            r, c, _ = self.sumfunc[i]
            if r == rowidx and c == colidx:
                del self.sumfunc[i]
                break
        toupdate = [(rowidx, colidx, val - self.data[rowidx][colidx])]
        while toupdate:
            updaterow, updatecol, diff = toupdate[0]
            del toupdate[0]
            for r, c, num in self.sumfunc:
                if (updaterow, updatecol) in num:
                    toupdate.append((r, c, diff * num[(updaterow, updatecol)]))
            self.data[updaterow][updatecol] += diff

    def get(self, row: int, column: str) -> int:
        return self.data[row - 1][ord(column) - ord('A')]

    def sum(self, row: int, column: str, numbers: List[str]) -> int:
        rowidx, colidx = row - 1, ord(column) - ord('A')
        val = 0
        scope = dict()
        for numstr in numbers:
            if ':' in numstr:
                fromcell, tocell = numstr.split(':')
                frow, fcol = int(fromcell[1:]) - 1, ord(fromcell[0]) - ord('A')
                trow, tcol = int(tocell[1:]) - 1, ord(tocell[0]) - ord('A')
                for i in range(frow, trow + 1):
                    for j in range(fcol, tcol + 1):
                        scope[(i, j)] = scope.get((i, j), 0) + 1
                        val += self.data[i][j]
            else:
                nrow, ncol = int(numstr[1:]) - 1, ord(numstr[0]) - ord('A')
                scope[(nrow, ncol)] = scope.get((nrow, ncol), 0) + 1
                val += self.data[nrow][ncol]
        self.set(row, column, val)
        self.sumfunc.append((rowidx, colidx, scope))
        return val


def auto_call(funcs, args):
    """
    自动调用函数列表
    funcs: 函数名列表，第一个是类名，后面是方法名
    args: 对应的参数列表
    """
    # 第一个是构造函数，创建对象
    cls = globals()[funcs[0]]
    obj = cls(*args[0])
    
    # 后续是方法调用
    res = []
    for func_name, arg in zip(funcs[1:], args[1:]):
        method = getattr(obj, func_name)
        result = method(*arg)
        res.append(str(result))
    print(','.join(res))
    return obj


if __name__ == "__main__":
    funcs = ["Excel", "set", "sum", "sum", "set", "set", "get"]
    args = [[3, "C"], [1, "A", 2], [3, "C", ["A1"]], [3, "C", ["A2"]], [2, "A", 2], [1, "A", 3], [3, "C"]]
    auto_call(funcs, args) # [null,null,2,0,null,null,2]

    funcs = ["Excel","get","set","get","sum","sum","get","sum","get"]
    args = [[5,"E"],[1,"A"],[1,"A",1],[1,"A"],[2,"B",["A1","A1"]],[2,"C",["A1","B2"]],[2,"C"],[2,"B",["A1"]],[2,"C"]]
    auto_call(funcs, args) # [null,0,null,1,2,3,3,1,2]

    funcs = ["Excel","set","set","set","sum","get","set","get","sum","set","get","get","sum","set","get","get","get","get"]
    args = [[5,"E"],[1,"A",5],[1,"B",3],[1,"C",2],[1,"C",["A1","A1:B1"]],[1,"C"],[1,"B",5],[1,"C"],[1,"B",["A1:A5"]],[5,"A",10],[1,"B"],[1,"C"],[3,"C",["A1:C1","A1:A5"]],[3,"A",3],[1,"B"],[1,"C"],[3,"C"],[5,"A"]]
    auto_call(funcs, args) # [null,null,null,null,13,13,null,15,5,null,15,25,60,null,18,28,69,10]

    funcs = ["Excel","set","sum","set","get","set","get"]
    args = [[5,"E"],[1,"A",1],[2,"B",["A1"]],[2,"B",0],[2,"B"],[1,"A",5],[2,"B"]]
    auto_call(funcs, args) # [null,null,1,null,0,null,0]

    funcs = ["Excel","set","sum","set","get"]
    args = [[3,"C"],[1,"A",2],[3,"C",["A1","A1:B2"]],[2,"B",2],[3,"C"]]
    auto_call(funcs, args) # [null,null,4,null,6]

#矩阵置零
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])
        row = [False] * m
        col = [False] * n 

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    row[i] = col[j] = True

        for i in range(m):
            for j in range(n):
                if row[i] or col[j]:
                    matrix[i][j] = 0
                    
#螺旋矩阵
class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        m = len(matrix)
        n = len(matrix[0])
        res = []
        top, bot, lef, rig = 0, m-1, 0, n-1

        while top<=bot and lef<=rig:
            for i in range(lef, rig+1):
                res.append(matrix[top][i])
            top += 1
            for i in range(top, bot+1):
                res.append(matrix[i][rig])
            rig -= 1
            if top <= bot:
                for i in range(rig, lef-1,-1):
                    res.append(matrix[bot][i])
                bot -= 1
            if lef <= rig:
                for i in range(bot, top-1, -1):
                    res.append(matrix[i][lef])
                lef += 1
        return res

#旋转图像
class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        for i in range(n):
            for j in range(i+1,n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for i in range(n):
            lef, rig = 0, n-1
            while lef < rig:
                matrix[i][lef], matrix[i][rig] = matrix[i][rig], matrix[i][lef]
                lef += 1
                rig -= 1

        return matrix
        
#搜索二维矩阵2
class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m = len(matrix)
        n = len(matrix[0])
        row = 0
        col = n-1

        while row < m and col >= 0:
            cur = matrix[row][col]
            if cur == target:
                return cur
            elif cur > target:
                col -= 1
            else:
                row += 1
        return False



        

        


        
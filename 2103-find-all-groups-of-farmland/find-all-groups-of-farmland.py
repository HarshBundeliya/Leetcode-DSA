class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        """
        Time Complexity = O(m*n)
        Space Complexity = O(1)
        Output Space = O(g); Here, g is the number of farmland groups.
        """

        m = len(land)
        n = len(land[0])
        
        result = []
        for i in range(m):
            for j in range(n):
                current = land[i][j]
                if current == 1:
                    h = i
                    k = j
                    while h<m and land[h][k] == 1:
                        h += 1
                    while k<n and land[h-1][k] == 1:
                        k += 1
                    for r in range(i, h):
                        for c in range(j, k):
                            land[r][c] = 0
                    result.append([i,j,h-1,k-1])
                    
        return result
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l,r = 0, len(matrix)*len(matrix[0])-1

        while l<=r:
            mid=(l+r)//2
            m, n = mid//len(matrix[0]) , mid%len(matrix[0])

            if matrix[m][n]<target:
                l=mid+1
            elif matrix[m][n]>target:
                r=mid-1
            else:
                return True
        return False
        
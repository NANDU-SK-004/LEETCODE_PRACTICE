class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        n = len(grid[0])
        count = 0

        for row in grid:
            left, right = 0, n - 1
            while left <= right:
                mid = (left + right) // 2
                if row[mid] < 0:
                    # Look further left to find the first negative index
                    right = mid - 1
                else:
                    # Search the right half for negative values
                    left = mid + 1
            
            # 'left' lands on the index of the first negative number
            count += n - left

        return count
       
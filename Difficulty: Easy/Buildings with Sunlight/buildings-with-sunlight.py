class Solution:
    def visibleBuildings(self, arr):
        
        if not arr:
            return 0

        count = 0
        max_height = 0

        for height in arr:
            if height >= max_height:
                count += 1
                max_height = height

        return count

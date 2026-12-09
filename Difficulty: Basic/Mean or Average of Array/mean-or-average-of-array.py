class Solution:
    def findMean(self, arr):
        # code here 
        total = 0
        n = len(arr)
        for num in arr:
            total += num
        mean = total // n
        
        return mean
            
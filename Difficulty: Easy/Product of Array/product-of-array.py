class Solution:
    def product(self, arr: list[int]) -> int:
        # code here
        product = 1
        for num in arr:
            product = (product * num) % 1000000007
            
        return product
            
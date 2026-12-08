class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        index = -1

        # Step 1:  find the breakpoint
        for i in range(n-2, -1,-1):
            if nums[i] < nums[i+1]:
                index = i
                break

        # Step 2: Reverse the array
        if index == -1:
            nums.reverse()
            return
        else:
            # Step 3: Find smallest element greater than breakpoint
            for i in range(n-1, index, -1):
                if nums[i] > nums[index]:
                    nums[i], nums[index] = nums[index], nums[i]
                    break

        # Step 4: Reverse the elements to the right of the breakpoint
        left = index+1
        right = n-1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left+=1
            right-=1




        
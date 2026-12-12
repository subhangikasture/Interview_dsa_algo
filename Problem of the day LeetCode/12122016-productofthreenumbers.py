"""
https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/description/?envType=daily-question&envId=2026-12-12
Example 1:

Input: nums = [-5,7,0]

Output: 3500000

Explanation:

Replacing 0 with -105 gives the array [-5, 7, -105], which has a product (-5) * 7 * (-105) = 3500000. The maximum product is 3500000.

Example 2:

Input: nums = [-4,-2,-1,-3]

Output: 1200000

Explanation:

Two ways to achieve the maximum product include:

[-4, -2, -3] → replace -2 with 105 → product = (-4) * 105 * (-3) = 1200000.
"""

nums = [-4,-2,-1,-3]

n = len(nums)

first = float("-inf")
second = float("-inf")

for i in range(n):
    if nums[i] < 0:
        nums[i] = -(nums[i])
    if nums[i] > first:
        second = first 
        first = nums[i]
    else:
        if nums[i] > second:
            second = nums[i]
ans = first * second *(10**5)
print(ans)

"""
https://leetcode.com/problems/minimum-average-difference/description/?envType=daily-question&envId=2026-12-08

return the index of the minimum

first i elements avg and last n - 1 - i elements avg , absolute difference should be minimum 
"""

nums = [2, 5, 3, 9, 5, 3]
n = len(nums)
psum = [0]*n
psum[0] = nums[0]
ans = -1

for i in range(1, n):
    psum[i] = psum[i-1] + nums[i]

minval = float("inf")
for i in range(n):
    if i == n - 1:
        favg = psum[i]//(i+1)
        lavg = 0
    else:
        favg = psum[i]// (i+1)
        lavg = (psum[n - 1] - psum[i])//(n - 1 - i)

    val = abs(favg - lavg)
    if val < minval:
        minval = val 
        ans = i
print(ans)
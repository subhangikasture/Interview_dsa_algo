# it a sub sequence problem 
"""
Example 1:

Input: s = "abc", t = "ahbgdc"
Output: true
Example 2:

Input: s = "axc", t = "ahbgdc"
Output: false
https://leetcode.com/problems/is-subsequence/description/
"""
"""
s= "abc"
t = "ahbgdc"
"""

s = "axc"
t = "ahbgdc"

m = len(s)
n = len(t)

i,j= 0,0

while i < m and j < n:
    if s[i] == t[j]:
        i += 1
    j += 1

if i == m:
    print(True)
else:
    print(False)
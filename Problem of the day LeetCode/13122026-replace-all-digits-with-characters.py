"""
https://leetcode.com/problems/replace-all-digits-with-characters/description/?envType=daily-question&envId=2026-12-13

Example 1:

Input: s = "a1c1e1"
Output: "abcdef"
Explanation: The digits are replaced as follows:
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('c',1) = 'd'
- s[5] -> shift('e',1) = 'f'
Example 2:

Input: s = "a1b2c3d4e"
Output: "abbdcfdhe"
Explanation: The digits are replaced as follows:
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('b',2) = 'd'
- s[5] -> shift('c',3) = 'f'
- s[7] -> shift('d',4) = 'h'
"""

s = "a1c1e1"
n = len(s)
ans = s[0]
#method1 using the same string 
for i in range(1, n, 2):
    ans += chr(ord(s[i-1]) + int(s[i]))
print(ans)

#above method string immutability will create multiple strings worst case o(n2),
#so will convert into to list and do it in o(n)

arr = list(s)
for i in range(1, n, 2):
    arr[i] = chr(ord(arr[i - 1]) + int(arr[i]))

print(arr)
print("".join(arr))

#method3 I want to exted this problem what if we have integer at random place 
s2 = "abh1k3"
arr = list(s2)
n2 = len(s2)
for i in range(n2):
    if arr[i].isdigit():
        arr[i] = chr(ord(arr[i-1]) + int(arr[i]))
print(arr)
print("".join(arr))
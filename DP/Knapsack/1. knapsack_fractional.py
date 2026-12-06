"""
Company : Microsoft 
gfg : https://www.geeksforgeeks.org/problems/fractional-knapsack-1587115620/1
profit maximise 
val = [100, 280, 120]
wt = [10, 40, 20]
capacity = 50

It's a greedy approach to solve fractional knapsack problem. We will calculate the profit per weight and sort it in descending order. Then we will take the items with the highest profit per weight until we reach the capacity of the knapsack.
"""
"""
val = [100, 280, 120]
wt = [10, 40, 20]
capacity = 50
"""
"""
val = [1, 5, 7, 2, 7,10]
wt = [4,9,6,3,7,3]
capacity = 24
"""

val = [7,2,2,7,7,6,1,3,7,2]
wt = [7,2,7,5,6,6,2,7,5,7]
capacity = 27
n = len(val)
pervalwt = [-1] * n

#will store the val/wt in a dictionery key : perwtval val: index so that later i can fid its wt by index after I sort the dictionary 
valperwt = {}

for i in range(n):
    pervalwt[i] = val[i] / wt[i]
    #better to store index as key so that there won't be duplications and sort on values 
    valperwt[i] = pervalwt[i]

sorted_by_key = dict(sorted(valperwt.items(), key = lambda item: item[1], reverse = True))

print(pervalwt)
print(sorted_by_key)
cost = 0.0

for item in sorted_by_key.items():
    if capacity <= 0:
        break
    if wt[item[0]] <= capacity:
        capacity = capacity - wt[item[0]]
        cost += item[1] * wt[item[0]]
    else:
        cost += item[1] * capacity
        capacity = 0

print(cost)


    
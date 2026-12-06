"""
Company : Microsoft 

profit maximise 
val = [100, 280, 120]
wt = [10, 40, 20]
capacity = 50

It's a greedy approach to solve fractional knapsack problem. We will calculate the profit per weight and sort it in descending order. Then we will take the items with the highest profit per weight until we reach the capacity of the knapsack.
"""
val = [100, 280, 120]
wt = [10, 40, 20]
capacity = 50
n = len(val)
pervalwt = [-1] * n

#will store the val/wt in a dictionery key : perwtval val: index so that later i can fid its wt by index after I sort the dictionary 
valperwt = {}

for i in range(n):
    pervalwt[i] = val[i] / wt[i]
    valperwt[pervalwt[i]] = i

sorted_by_key = dict(sorted(valperwt.items(), key = lambda item: item[0], reverse = True))

print(pervalwt)
print(sorted_by_key)
cost = 0

for item in sorted_by_key.items():
    if capacity == 0:
        break
    if wt[item[1]] <= capacity:
        capacity = capacity - wt[item[1]]
        cost += item[0] * wt[item[1]]
    else:
        cost += item[0] * capacity
        break

print(cost)


    
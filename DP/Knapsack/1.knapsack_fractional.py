print("hello world")

"""
profit maximise 
val = [100, 280, 120]
wt = [10, 40, 20]
capacity = 50
"""
val = [100, 280, 120]
wt = [10, 40, 20]
capacity = 50
n = len(val)
perwtval = [-1] * n

for i in range(n):
    perwtval = val[i] // wt[i]





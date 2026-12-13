"""
.join() is a string method that combines all the items from an iterable like a list or tuple

seperater.join(iterable)

seperater could be anythong "-", "", " ", "+"
"""
words = ["python", "is", "fun"]

print("_".join(words))
print("".join(words))
print(" ".join(words))
print("+".join(words))
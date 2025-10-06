arr = [1, 2, 3, 4, 1, 5, 1, 4]
target = 1
last_index = len(arr) - 1 - arr[::-1].index(target)
print(f"Last occurrence of the element {target} is index {last_index}")

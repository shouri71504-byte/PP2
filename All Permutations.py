from itertools import permutations

nums = [1, 2, 3]
all_perms = [list(p) for p in permutations(nums)]
print(all_perms)

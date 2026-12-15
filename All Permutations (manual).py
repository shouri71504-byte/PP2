def get_permutations(items):
    # Base case: if there is 0 or 1 item, there's only 1 permutation
    if len(items) <= 1:
        return [items]

    result = []
    for i in range(len(items)):
        # Pick the current item
        current = items[i]
        # Get the remaining items
        remaining = items[:i] + items[i+1:]
        
        # Recursively find permutations of the remaining items
        for p in get_permutations(remaining):
            result.append([current] + p)

    return result

# --- Example Usage ---
nums = [1, 2, 3]
all_perms = get_permutations(nums)

print(f"All permutations of {nums}:")
for perm in all_perms:
    print(perm)

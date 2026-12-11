def majority_element(nums):
    counts = {}
    limit = len(nums) // 2

    for num in nums:
        counts[num] = counts.get(num, 0) + 1
        if counts[num] > limit:
            return num

    return None
numbers = list(map(int, input("Enter numbers separated by space: ").split()))
result = majority_element(numbers)
print("Majority Element:", result)

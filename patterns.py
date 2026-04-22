def two_pointer(arr, target):
    left, right = 0, len(arr) - 1
    steps = []

    while left < right:
        current_sum = arr[left] + arr[right]
        steps.append(f"Checking {arr[left]} + {arr[right]} = {current_sum}")

        if current_sum == target:
            steps.append(f"Target {target} found at indices {left} and {right}")
            return (left, right), steps

        elif current_sum < target:
            steps.append(f"{current_sum} < {target} → move left pointer")
            left += 1
        else:
            steps.append(f"{current_sum} > {target} → move right pointer")
            right -= 1

    return None, steps

def hashmap_solution(arr, target):
    seen = {}
    steps = []

    for i, num in enumerate(arr):
        complement = target - num

        steps.append(f"Checking {num}, need {complement}")

        if complement in seen:
            steps.append(f"Found {complement} in hashmap at index {seen[complement]}")
            steps.append(f"Target {target} achieved with indices {seen[complement]} and {i}")
            return (seen[complement], i), steps

        seen[num] = i
        steps.append(f"Stored {num} at index {i} in hashmap")

    return None, steps

def sliding_window(arr, target):
    left = 0
    current_sum = 0
    steps = []

    for right in range(len(arr)):
        current_sum += arr[right]
        steps.append(f"Added {arr[right]} → sum = {current_sum}")

        while current_sum > target and left <= right:
            steps.append(f"Removed {arr[left]} → sum before = {current_sum}")
            current_sum -= arr[left]
            left += 1
            steps.append(f"New sum = {current_sum}")

        if current_sum == target:
            steps.append(f"Target {target} found from index {left} to {right}")
            return (left, right), steps

    return None, steps
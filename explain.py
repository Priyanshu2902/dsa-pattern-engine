def explain(pattern):

    if pattern == "two_pointer":
        return "Detected pair-sum problem on sorted array → two pointer is optimal (O(n), no extra space)"

    elif pattern == "hashmap":
        return "Detected pair-sum problem on unsorted array → hashmap gives fast lookup (O(n))"

    elif pattern == "sliding_window":
        return "Detected subarray problem → sliding window avoids nested loops"

    return "Could not confidently detect pattern"
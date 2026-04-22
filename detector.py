import re


def normalize(text):
    # Lowercase + remove punctuation
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text


def is_sorted(arr):
    return arr == sorted(arr)


def detect_pattern(arr, target, problem_text):
    text = normalize(problem_text)

    # Keywords
    subarray_keywords = ["subarray", "substring", "contiguous", "window", "continuous"]
    pair_keywords = ["pair", "two numbers", "two elements", "add", "sum", "target", "k"]

    # Scores
    subarray_score = 0
    pair_score = 0
    total_keywords = 0

    # Subarray scoring
    for word in subarray_keywords:
        if word in text:
            subarray_score += 2
            total_keywords += 1

    # Pair scoring
    for word in pair_keywords:
        if word in text:
            pair_score += 1
            total_keywords += 1

    # 🔥 Confidence calculation (fixed version)
    if total_keywords == 0:
        confidence = 0.0
    else:
        confidence = max(subarray_score, pair_score) / (total_keywords * 2)

    # Optional: clamp to avoid fake 100%
    confidence = min(confidence, 0.95)

    # 🔥 Decision logic

    # Case 1: Subarray stronger
    if subarray_score > pair_score:
        return "sliding_window", confidence

    # Case 2: Pair detected
    elif pair_score > 0:
        if is_sorted(arr):
            return "two_pointer", confidence
        else:
            return "hashmap", confidence

    # Case 3: Ambiguous (tie)
    elif subarray_score == pair_score and subarray_score > 0:
        if any(word in text for word in ["contiguous", "continuous", "window"]):
            return "sliding_window", confidence
        return "hashmap", confidence

    # Case 4: Unknown
    return "unknown", 0.0
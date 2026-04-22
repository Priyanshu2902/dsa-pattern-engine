

from detector import detect_pattern
from patterns import two_pointer, hashmap_solution,sliding_window
from explain import explain

# Input
arr = list(map(int, input("Enter array: ").split()))
target = int(input("Enter target: "))
problem_text = input("Describe the problem: ").lower()

#Detect
pattern, confidence = detect_pattern(arr, target, problem_text)


if pattern == "two_pointer":
    result, steps = two_pointer(arr, target)

elif pattern == "hashmap":
    result, steps = hashmap_solution(arr, target)
    
elif pattern == "sliding_window":
    result, steps = sliding_window(arr, target)

else:
    result = "No solution available"

print("\n============================")
print("Detected Pattern:", pattern)
print("Confidence:", round(confidence * 100, 2), "%")
print("Reason:", explain(pattern))
print("Result:", result)
print("============================")

if pattern in ["sliding_window", "two_pointer", "hashmap"]:
    print("\nSteps:")
    for step in steps:
        print("-", step)
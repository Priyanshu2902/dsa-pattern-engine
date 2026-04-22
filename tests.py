from detector import detect_pattern

print(detect_pattern([1,2,3,4,6], 6))      # expected → two_pointer
print(detect_pattern([3,1,4,2], 6))        # expected → hashmap
print(detect_pattern([1,2,3,4], 5, True))  # expected → sliding_window
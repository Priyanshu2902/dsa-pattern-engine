# DSA Pattern Recognition & Solution Engine

## 🚀 Overview
This project is a rule-based intelligent system that analyzes problem descriptions and automatically:
- Detects the appropriate DSA pattern
- Calculates confidence of detection
- Executes the optimal solution
- Provides step-by-step explanation of the algorithm

---

## 🧠 Supported Patterns
- Two Pointer
- Sliding Window
- Hashmap (Two Sum)

---

## ⚙️ Features
- Keyword-based pattern detection
- Confidence scoring system
- Adaptive logic for sorted/unsorted arrays
- Step-by-step execution trace
- Handles multiple problem variations

---

## 🧪 Example

### Input
Array: 1 2 3 4 5 6
Target: 6
Problem: find continuous subarray with sum


### Output

Detected Pattern: sliding_window
Confidence: 66.67%

Result: (0, 2)

Steps:

Added 1 → sum = 1
Added 2 → sum = 3
Added 3 → sum = 6
Target 6 found from index 0 to 2

---

## 🏗️ Tech Stack
- Python
- Core Data Structures & Algorithms

---

## 📌 Key Learning
- Translating problem statements into algorithmic patterns
- Designing rule-based decision systems
- Implementing efficient DSA techniques
- Improving explainability of algorithms

---

## ⚠️ Limitations
- Rule-based detection (not ML-based)
- Sliding window works only for non-negative numbers

---

## 📈 Future Improvements
- Add more patterns (Binary Search, Greedy, DP)
- Improve NLP-based detection
- Convert into web application

## 📸 Sample Output

![Output][def]

[def]: assets/output.png
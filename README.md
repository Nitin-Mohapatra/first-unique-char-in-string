# 📝 LeetCode 387 - First Unique Character in a String

## 📌 Problem Statement
Given a string `s`, find the first non-repeating character in it and return its index.  
If it does not exist, return `-1`.

---


---

## ✅ Constraints
- `1 <= s.length <= 10^5`
- `s` consists of only lowercase English letters.

---

## 💡 Approach
1. Use Python's `collections.Counter` to count character frequencies in **O(n)** time.  
2. Traverse the string once more, checking the frequency of each character.  
3. Return the index of the first character with frequency `1`.  
4. If no such character exists, return `-1`.

---

## ⏱ Complexity Analysis
- **Time Complexity:** `O(n)`  
  - Building the `Counter` takes O(n).  
  - Traversing the string again takes O(n).  
- **Space Complexity:** `O(k)`  
  - Where `k` is the number of unique characters (at most 26 for lowercase English letters → effectively O(1)).

---

## 🐍 Python Solution
```python
from collections import Counter

def firstUniqChar(s: str) -> int:
    freq = Counter(s)
    for idx, ele in enumerate(s):
        if freq[ele] == 1:
            return idx
    return -1

# Example runs
print(firstUniqChar("leetcode"))      # Output: 0
print(firstUniqChar("loveleetcode"))  # Output: 2
print(firstUniqChar("aabb"))          # Output: -1


# sanaap-backend-challenge-algorithm

This repository contains solutions for two algorithmic problems.

---

# Problem 1: Longest Subsequence Without Repeated Characters

## Description

Given a string, find the longest subsequence that:

- Preserves the original order of characters.
- Contains no repeated characters.

### Example

Input:

```text
ABCABCFKAB
```

Possible subsequences:

| Subsequence | Length |
|------------|---------|
| AB | 2 |
| ABC | 3 |
| ABCFK | 5 |

Output:

```text
5
```

Because `ABCFK` is the longest subsequence with unique characters.

---

## Function Requirements

Input:

```text
String s
```

Output:

```text
Length of the longest subsequence with unique characters
```

### Example

```text
Input:
ABCABCFKAB

Output:
5
```

---

## Constraints

- Characters may appear multiple times.
- Relative order of characters must be preserved.
- The resulting subsequence cannot contain duplicate characters.

---

# Problem 2: Four Consecutive Ones in a Circular Binary String

## Description

Given a binary string of length 7, determine whether there are **four consecutive `1`s**.

The string should be treated as **circular**, meaning the last character is connected to the first character.

### Example

Input:

```text
1010111
```

Normal view:

```text
1010111
```

The last three characters are:

```text
111
```

Since the string is circular, the first character (`1`) is considered adjacent to the end:

```text
111 + 1 = 1111
```

Therefore four consecutive `1`s exist.

Output:

```text
True
```

---

## Function Requirements

Input:

```text
Binary string of length 7
```

Output:

```text
True  -> if four consecutive 1s exist
False -> otherwise
```

### Example 1

```text
Input:
1010111

Output:
True
```

### Example 2

```text
Input:
1010101

Output:
False
```

---

## Constraints

- The input contains only `0` and `1`.
- String length is fixed at 7.
- Circular adjacency must be considered.

---

# Complexity Expectations

| Problem | Suggested Complexity |
|----------|---------------------|
| Longest unique subsequence | O(n) |
| Circular four consecutive ones | O(n) |

---

# DSA-Program

## Two Sum

The [two_sum.py](two_sum.py) program finds the indices of two numbers whose sum equals the target.

```python
nums = [2, 7, 11, 15]
target = 9
```

### How it works

`seen` is a dictionary that stores each number encountered so far and its index. For every number, the program calculates the value needed to reach the target (`target - num`). If that needed value is already in `seen`, the program returns the earlier index and the current index. Otherwise, it stores the current number and index and continues.

For this example, when the program reaches `7`, it needs `2` to make `9`. Since `2` was already seen at index `0`, it returns both indices.

### Output

```text
[0, 1]
```

## Add Two Numbers

The [add_two_numbers.py](add_two_numbers.py) program adds two numbers represented by linked lists. Each list stores one digit per node in reverse order, so `2 -> 4 -> 3` represents `342`.

### How it works

The program walks through both lists one node at a time. It adds the current digits and the carry from the previous addition. The last digit of the sum (`total % 10`) becomes the next result node, and the carry (`total // 10`) is added during the next step. Missing digits are treated as zero. The loop continues while either list has digits or a carry remains.

A dummy node provides a convenient starting point for building the result list. The answer begins at `dummy.next`, which skips that placeholder node.

### Example

The sample adds `2 -> 4 -> 3` (342) and `5 -> 6 -> 4` (465), producing `7 -> 0 -> 8` (807).

### Output

```text
[7, 0, 8]
```

## Merge Two Sorted Lists

The [merge_two_sorted_lists.py](merge_two_sorted_lists.py) program merges two sorted linked lists into one sorted linked list.

### Example

The example merges `1 -> 2 -> 4` and `1 -> 3 -> 4`.

### How it works

The program creates a dummy node to make it easy to build the merged list. While both input lists still have nodes, it compares their values and links the smaller node to the result. It then advances the selected input and the result pointer. When one input list is empty, the remaining nodes from the other list are already sorted, so they are attached directly. Returning `dummy.next` skips the placeholder node.

The helper functions build linked lists from Python lists and convert the merged list back to a Python list for display.

### Output

```text
[1, 1, 2, 3, 4, 4]
```

## Palindrome Number

The [palindrome_number.py](palindrome_number.py) program checks whether an integer reads the same forward and backward. The example uses `121`, which is a palindrome.

### How it works

Negative numbers are immediately rejected because the minus sign does not appear at the end when the number is reversed. The program saves the original number, then repeatedly takes the last digit with `x % 10` and appends it to `reverse` using `reverse * 10 + digit`. It removes each processed digit with integer division (`x // 10`). Finally, it compares the reversed number with the original. For `0`, the loop does not run, and the comparison correctly returns `True`.

### Output

```text
True
```

## Roman to Integer

The [roman_to_integer.py](roman_to_integer.py) program converts a Roman numeral into an integer. The example converts `MCMXCIV`.

### How it works

The `values` dictionary maps each Roman numeral character to its integer value. The program checks each character against the one after it. If the current value is smaller, it subtracts that value because the character is part of a subtractive pair, such as `I` before `V` in `IV`. Otherwise, it adds the value. The last character is always added because it has no following character to compare.

For `MCMXCIV`, the calculation is `1000 + 100 - 1000 + 100 - 10 + 5 - 1`, which equals `1994`.

### Output

```text
1994
```

## Longest Common Prefix

The [longest_common_prefix.py](longest_common_prefix.py) program finds the longest string that appears at the beginning of every word in a list. The example uses `flower`, `flow`, and `flight`.

### How it works

The program starts with the first word as the possible prefix. It checks each remaining word with `startswith(prefix)`. If a word does not begin with the current prefix, the program removes the prefix's last character and checks again. It returns an empty string if no prefix remains; otherwise, after all words match, it returns the shared prefix.

For the example, the candidate shrinks from `flower` until it is `fl`, which begins all three words.

### Output

```text
fl
```

## Longest Substring Without Repeating Characters

The [longest_substring_without_repeating_characters.py](longest_substring_without_repeating_characters.py) program returns the length of the longest substring that contains no repeated characters. The example uses `abcabcbb`.

### How it works

The program keeps a sliding window of unique characters between the `left` and `right` indices. The `seen` set stores the characters currently in that window. As each character is added from the right, if it is already in `seen`, the program removes characters from the left and moves `left` forward until the repeated character is no longer in the window. It then adds the new character and updates `max_length` with the current window size (`right - left + 1`).

For `abcabcbb`, the longest substring without repeated characters is `abc`, with length `3`.

### Output

```text
3
```

## Valid Parentheses

The [valid_parentheses.py](valid_parentheses.py) program checks whether every opening parenthesis has a matching closing parenthesis in the correct order. The example uses `()[]{}`.

### How it works

The `stack` stores opening brackets that have not been matched yet. The `pairs` dictionary maps each closing bracket to its corresponding opening bracket. When the program reads an opening bracket, it pushes it onto the stack. When it reads a closing bracket, it returns `False` if the stack is empty or its top bracket does not match; otherwise, it removes the matching opening bracket. At the end, the string is valid only if the stack is empty, meaning every opening bracket was matched.

### Output

```text
True
```
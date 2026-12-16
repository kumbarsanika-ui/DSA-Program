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
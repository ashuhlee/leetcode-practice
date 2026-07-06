**Difficulty:** Medium [(Link)](https://leetcode.com/problems/rotate-image/)

> Transpose = flip over the diagonal.
> 
> Reverse rows = push everything to the right. Together they spin the whole grid clockwise.

`j` is the **column position within that row**. So `matrix[i][j]` means "row `i`, column `j`".

### The Goal

You have a grid (n × n matrix) and need to rotate it **90° clockwise**, **in-place** (no new matrix).

Think of it like rotating a Rubik's cube face — the top row becomes the right column, the left column becomes the top row, etc.

### Step 1: Transpose the Matrix

**What is a transpose?**

Swapping every element across the **main diagonal** (top-left → bottom-right).

In other words: `matrix[i][j]` swaps with `matrix[j][i]`

```plaintext
1 2 3          1 4 7
4 5 6   →      2 5 8
7 8 9          3 6 9
```

Row 0 becomes column 0, row 1 becomes column 1, etc.

#### Breakdown

```python
for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
```

Why does `j` start at `i + 1`? Because we only want to swap elements **above the diagonal**. If `j` started at `0`, we'd swap `(0,1)` with `(1,0)`... then later swap `(1,0)` with `(0,1)` again, undoing everything.

### Step 2: Reverse Each Row

After transposing, reverse every row left-to-right:

```python
1 4 7          7 4 1
2 5 8   →      8 5 2
3 6 9          9 6 3

for row in matrix:
    row.reverse()
```

### Complexity

| **Time**  | O(n²) — we visit every cell              |
| --------- | ---------------------------------------- |
| **Space** | O(1) — no extra matrix, swapped in-place |

### Visualization

![image](https://i.ibb.co/tpT5JJHN/image.png)


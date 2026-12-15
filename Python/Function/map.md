# Python `map()`: Basic to Advanced Notes

I'm assuming you mean the built-in `map()` function. If you meant dictionaries (maps) or the folium mapping library, tell me and I'll cover that instead.

---

## 1. What is `map()`?

`map()` applies a function to every item of one or more iterables and returns an **iterator** of the results.

```python
map(function, iterable, *iterables)
```

- `function`: any callable (built-in, `lambda`, user-defined, method, class)
- `iterable`: list, tuple, string, set, dict, range, generator, etc.
- Returns: a **map object**, which is lazy and produces values only when you iterate over it.

---

## 2. Basic Examples

```python
nums = [1, 2, 3, 4]

def square(x):
    return x * x

result = map(square, nums)
print(result)          # <map object at 0x...>
print(list(result))    # [1, 4, 9, 16]
```

**Using a lambda:**

```python
print(list(map(lambda x: x * 2, nums)))   # [2, 4, 6, 8]
```

**Using built-in functions:**

```python
print(list(map(str, [1, 2, 3])))          # ['1', '2', '3']
print(list(map(len, ["hi", "python"])))   # [2, 6]
print(list(map(abs, [-3, 2, -1])))        # [3, 2, 1]
```

**Using string methods:**

```python
words = ["  apple ", " banana", "cherry  "]
print(list(map(str.strip, words)))   # ['apple', 'banana', 'cherry']
print(list(map(str.upper, words)))
```

---

## 3. Converting Types (very common use)

```python
# Reading space-separated integers from input
a, b, c = map(int, input().split())

nums = list(map(int, "10 20 30".split()))   # [10, 20, 30]
floats = list(map(float, ["1.5", "2.5"]))   # [1.5, 2.5]
```

---

## 4. `map()` Returns an Iterator (Lazy Evaluation)

```python
m = map(lambda x: x + 1, [1, 2, 3])

print(next(m))   # 2
print(next(m))   # 3
print(list(m))   # [4]  (only what's left)
print(list(m))   # []   (already exhausted!)
```

Key points:

- A map object can be consumed **only once**.
- It doesn't compute anything until you iterate (`for`, `list()`, `next()`, `sum()`, etc.).
- It uses very little memory, which suits large or infinite data.

```python
for value in map(str.upper, ["a", "b"]):
    print(value)
```

---

## 5. Multiple Iterables

If the function takes N arguments, pass N iterables. The items are paired up like `zip`.

```python
a = [1, 2, 3]
b = [10, 20, 30]

print(list(map(lambda x, y: x + y, a, b)))   # [11, 22, 33]
print(list(map(pow, [2, 3, 4], [1, 2, 3])))  # [2, 9, 64]
```

**Different lengths:** it stops at the **shortest** iterable.

```python
print(list(map(lambda x, y: x * y, [1, 2, 3], [10, 20])))  # [10, 40]
```

**Python 3.14+:** `map(func, a, b, strict=True)` raises `ValueError` if the lengths differ.

---

## 6. `map()` with Different Callables

**Class constructors:**

```python
print(list(map(int, ["1", "2"])))
print(list(map(tuple, [[1, 2], [3, 4]])))   # [(1, 2), (3, 4)]
```

**User-defined classes:**

```python
class Person:
    def __init__(self, name):
        self.name = name

people = list(map(Person, ["Ann", "Bob"]))
print([p.name for p in people])
```

**Methods on objects:**

```python
print(list(map(lambda s: s.replace("a", "@"), ["apple", "banana"])))
```

**Conditional lambda:**

```python
print(list(map(lambda x: "even" if x % 2 == 0 else "odd", [1, 2, 3, 4])))
```

---

## 7. `map()` on Other Data Structures

```python
# String: each character
print(list(map(ord, "abc")))            # [97, 98, 99]

# Set
print(set(map(lambda x: x % 3, {1, 2, 3, 4})))

# Dictionary (iterates over keys)
d = {"a": 1, "b": 2}
print(list(map(str.upper, d)))                  # ['A', 'B']
print(list(map(lambda kv: kv[1] * 2, d.items())))  # [2, 4]

# Transform dict values
new_d = dict(map(lambda kv: (kv[0], kv[1] * 10), d.items()))
print(new_d)   # {'a': 10, 'b': 20}

# List of lists
matrix = [[1, 2], [3, 4]]
print(list(map(sum, matrix)))           # [3, 7]  (row sums)
print(list(map(list, zip(*matrix))))    # transpose
```

---

## 8. `map()` vs List Comprehension vs Loop

```python
nums = [1, 2, 3]

# map
list(map(lambda x: x * 2, nums))

# list comprehension (most Pythonic for simple cases)
[x * 2 for x in nums]

# generator expression (lazy, like map)
(x * 2 for x in nums)
```

| Feature | `map()` | List comprehension |
|---|---|---|
| Returns | Lazy iterator | List (eager) |
| Memory | Low | Higher |
| Readability | Best with an existing named function | Best with inline expressions or conditions |
| Filtering | Needs `filter()` | Built in (`if`) |
| Speed | Slightly faster with built-ins (`map(str, x)`); slower with a `lambda` | Usually faster than map + lambda |

**Rule of thumb:** use `map(existing_func, data)`, and use a comprehension when you'd otherwise write a `lambda`.

---

## 9. Combining `map`, `filter`, and `reduce`

```python
from functools import reduce

nums = [1, 2, 3, 4, 5, 6]

evens   = filter(lambda x: x % 2 == 0, nums)   # 2, 4, 6
squares = map(lambda x: x ** 2, evens)         # 4, 16, 36
total   = reduce(lambda a, b: a + b, squares)  # 56
print(total)
```

---

## 10. Advanced Topics

### 10.1 `itertools.starmap`

Use it when each item is already a tuple of arguments.

```python
from itertools import starmap

pairs = [(2, 3), (4, 2), (5, 1)]
print(list(starmap(pow, pairs)))    # [8, 16, 5]
```

Regular `map` equivalent: `map(pow, *zip(*pairs))`. `starmap` is cleaner.

### 10.2 `functools.partial` (fix some arguments)

```python
from functools import partial

def power(base, exp):
    return base ** exp

square = partial(power, exp=2)
print(list(map(square, [1, 2, 3])))    # [1, 4, 9]

print(list(map(partial(int, base=2), ["101", "111"])))  # [5, 7]
```

### 10.3 `operator` module (faster than lambdas)

```python
from operator import itemgetter, attrgetter, mul, methodcaller

data = [{"n": 1}, {"n": 5}]
print(list(map(itemgetter("n"), data)))               # [1, 5]
print(list(map(mul, [1, 2, 3], [4, 5, 6])))           # [4, 10, 18]
print(list(map(methodcaller("split", ","), ["a,b", "c,d"])))
```

### 10.4 Nested `map`

```python
matrix = [[1, 2, 3], [4, 5, 6]]
print(list(map(lambda row: list(map(lambda x: x * 2, row)), matrix)))
# [[2, 4, 6], [8, 10, 12]]
```

### 10.5 Chaining lazy pipelines

```python
data = ["  1", "2 ", " 3 "]
pipeline = map(int, map(str.strip, data))
print(sum(pipeline))    # 6
```

### 10.6 Infinite / large data

```python
from itertools import count, islice

squares = map(lambda x: x * x, count(1))      # infinite
print(list(islice(squares, 5)))               # [1, 4, 9, 16, 25]
```

### 10.7 Side effects (avoid)

```python
list(map(print, [1, 2, 3]))   # works, but a for loop is clearer
```

### 10.8 Parallel mapping

**multiprocessing (CPU-bound):**

```python
from multiprocessing import Pool

def work(x):
    return x * x

if __name__ == "__main__":
    with Pool(4) as p:
        print(p.map(work, range(10)))
```

**concurrent.futures (threads for I/O, processes for CPU):**

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=5) as ex:
    results = list(ex.map(str.upper, ["a", "b", "c"]))
```

Note: `executor.map` returns results in input order.

### 10.9 Sorting and `key` functions

```python
words = ["apple", "fig", "banana"]
print(sorted(words, key=len))
```

This looks like map, but `key` is applied once per element internally.

### 10.10 `map` in pandas and NumPy (different things)

```python
import pandas as pd
s = pd.Series([1, 2, 3])
print(s.map(lambda x: x * 10))           # Series.map
print(s.map({1: "one", 2: "two"}))       # map with a dict

import numpy as np
arr = np.array([1, 2, 3])
print(arr * 2)    # vectorized, prefer this over map in NumPy
```

---

## 11. Common Mistakes and Pitfalls

1. **Forgetting it's lazy**
   ```python
   m = map(int, ["1", "2"])
   print(m)         # prints the object, not values
   print(list(m))   # correct
   ```
2. **Reusing an exhausted map:** convert to a list first if you need it twice.
3. **Wrong number of iterables:** `map(lambda x, y: x + y, [1, 2])` raises `TypeError`.
4. **Passing a function call instead of the function:**
   ```python
   map(square(), nums)   # wrong
   map(square, nums)     # correct
   ```
5. **Using `map` for side effects:** it's lazy, so `map(print, data)` does nothing until consumed.
6. **Overusing lambdas:** a named function or comprehension is often more readable.
7. **Python 2 vs 3:** in Python 2, `map` returned a list; in Python 3 it returns an iterator.

---

## 12. Performance Notes

- `map` with a **built-in** function (`str`, `int`, `len`) is usually the fastest.
- `map` with a **lambda** is typically slower than an equivalent list comprehension, because each item pays for a Python function call.
- Lazy evaluation saves memory when processing large streams.
- For numeric work on big datasets, use NumPy vectorization.

---

## 13. Quick Reference Cheat Sheet

```python
list(map(int, ["1", "2"]))                 # type conversion
list(map(str.upper, words))                # method as function
list(map(lambda x: x*2, nums))             # lambda
list(map(f, a, b))                         # multiple iterables
list(starmap(f, list_of_tuples))           # unpack argument tuples
list(map(partial(f, k=3), nums))           # fixed arguments
dict(map(lambda kv: (kv[0], kv[1]+1), d.items()))  # transform dict
Pool().map(f, data)                        # parallel
```

---

## 14. Practice Problems

1. Convert `["1", "2", "3"]` into a list of integers.
2. Given `[1, 2, 3, 4]`, return the cubes using `map`.
3. Add two lists element-wise using `map`.
4. Capitalize each word in a sentence using `map`.
5. Given a list of `(name, marks)` tuples, produce a list of names only.
6. Using `map` and `filter`, compute the sum of squares of the odd numbers in `range(1, 11)`.
7. Use `starmap` to compute `a ** b` for a list of `(a, b)` pairs.
8. Build an infinite lazy sequence of cubes and print the first 10.

**Answers (selected):**

```python
# 1
list(map(int, ["1", "2", "3"]))
# 3
list(map(lambda a, b: a + b, [1, 2], [3, 4]))
# 4
" ".join(map(str.capitalize, "hello big world".split()))
# 6
sum(map(lambda x: x**2, filter(lambda x: x % 2, range(1, 11))))   # 165
```

---





# Why We Use `map()` in Python

We use `map()` to **apply the same operation to every item in a collection** without writing a loop by hand.

## 1. Less code for repeated transformations

Without `map`:

```python
nums = ["1", "2", "3"]
result = []
for n in nums:
    result.append(int(n))
```

With `map`:

```python
result = list(map(int, nums))
```

One line says "convert every item to an integer."

## 2. Clear intent

When you see `map(func, data)`, you immediately know: "apply `func` to each item." It reads like a description of the task rather than the mechanics of a loop.

## 3. Memory efficiency (lazy evaluation)

`map()` doesn't create the whole result at once. It produces one value at a time, only when needed. This helps with huge files, streams, or even infinite sequences.

```python
total = sum(map(int, open("numbers.txt")))   # never builds a big list
```

## 4. Works well with existing functions

If a function already exists (`int`, `str.strip`, `len`, your own function), `map` uses it directly with no extra syntax.

```python
list(map(str.strip, lines))
list(map(len, words))
```

## 5. Handles multiple iterables at once

```python
list(map(lambda a, b: a + b, [1, 2, 3], [10, 20, 30]))   # [11, 22, 33]
```



## 7. Common real-world uses

- Reading input: `a, b = map(int, input().split())` (very common in competitive programming)
- Cleaning text data (strip, lower, replace)
- Converting types (strings to numbers)
- Applying a function to rows of data
- Parallel processing with `Pool.map` or `executor.map`

## When *not* to use it

- If you'd need a `lambda`, a **list comprehension** is usually more readable: `[x * 2 for x in nums]`
- If you need filtering too, a comprehension handles it in one expression: `[x for x in nums if x > 0]`
- For side effects like printing, use a plain `for` loop.

**In short:** `map()` is used to transform every item in a collection cleanly, concisely, and memory-efficiently, especially when you already have a function to apply.




For your Celsius-to-Fahrenheit example, **both approaches have the same time complexity:&#x20;**\\(O(n)\\). However, their performance can differ slightly.

### **1. Performance comparison**

| Factor          | For loop                        | `map()`                                        |
| --------------- | ------------------------------- | ---------------------------------------------- |
| Time complexity | O(n)                            | O(n)                                           |
| Readability     | Beginner-friendly               | Concise                                        |
| Memory          | O(1) extra if printing directly | O(1) iterator overhead if consumed directly    |
| Speed           | Can be slightly slower          | Often slightly faster with a built-in function |
| Flexibility     | More flexible                   | Best for applying a function repeatedly        |


### **3. My recommendation for your DSA preparation**

Since you are preparing for TCS and other coding platforms:

- **DSA problems:** Prefer normal `for` loops.
- **Data transformation:** `map()` is useful.
- **Competitive coding:** Understand both, but don't assume `map()` is always faster.

**Important:** Optimized code doesn't simply mean using fewer lines. It means considering time complexity, space complexity and actual execution performance.
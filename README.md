# Thoughtful.ai – FDE Technical Screen

This repository contains my solution to the **Forward Deployed Engineer (FDE) Technical Screen**.

## Problem

We must implement a function

```python
def sort(width, height, length, mass) -> str:
    ...
```

that decides which stack a package should be dispatched to, based on:

Bulky:

volume (width * height * length) ≥ 1,000,000 cm³; or

any dimension ≥ 150 cm.

Heavy:

mass ≥ 20 kg.

Stacks:

STANDARD: not bulky and not heavy.

SPECIAL: either bulky or heavy (but not both).

REJECTED: both bulky and heavy.

Implementation

The implementation is in:

src/package_sorter.py – contains the sort() function.

Key points:

No ternary operator is used, following the instructions for human candidates.

The logic is written to be explicit and easy to read.

Tests

Tests are in:

tests/test_package_sorter.py

They cover:

Normal STANDARD packages.

Bulky-by-volume cases (including boundary at 1,000,000 cm³).

Bulky-by-dimension cases (boundary at 150 cm).

Heavy packages (boundary at 20 kg).

REJECTED packages that are both bulky and heavy.

Borderline cases just below the thresholds.

How to run


```bash
python3 -m unittest

# or :
python3 -m unittest tests.test_package_sorter
```

How to use

Example:
```python
from src.package_sorter import sort

stack = sort(120, 80, 100, 25)
print(stack)  # SPECIAL – heavy but not bulky 
```
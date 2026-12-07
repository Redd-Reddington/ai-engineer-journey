########## Dot Products and Duality ##########

"""
The dot product measures how much two vectors
point in the same direction.

Formula:

a · b

Example:

a = [1, 2]

b = [3, 4]

(1 × 3) + (2 × 4)

= 3 + 8

= 11

Results:

Positive
    Same direction

Zero
    Perpendicular

Negative
    Opposite directions
"""



########## Duality ##########

"""
Duality is a deeper interpretation
of the dot product.

Normally we think:

vector
↓

point in space

Duality says:

A vector can also represent
a measurement.

Example:

Vector

[2, 1]

can represent a line.

The dot product evaluates
how a point relates to that line.

Same object.

Two different meanings.

This is duality.
"""



########## Why Dot Products Matter ##########

"""
Dot products are everywhere in AI.

Examples:

Search Engines
Embeddings
Recommendations
Similarity Detection
Neural Networks

Two vectors

↓

Dot Product

↓

Similarity Score

Large value

↓

More similar

Small value

↓

Less similar
"""



########## Dot Products Using Notebook ##########
"""   Dot Products And Duality Using Notebook
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

a = np.array([3, 1])
b = np.array([2, 4])

print("a . b =", a @ b)

# projection of b onto a: how much of b points along a
proj = (a @ b) / (a @ a) * a
print("projection of b onto a:", proj)

# duality: the 1x2 matrix [a0 a1] is a transformation from 2D to a number line,
# and it gives the same number as the dot product
row = a.reshape(1, 2)
print("row @ b =", row @ b)

# perpendicular vectors have a dot product of 0
print("i . j =", np.array([1, 0]) @ np.array([0, 1]))
"""
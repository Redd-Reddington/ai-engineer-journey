########## Nonsquare Matrices ##########

"""
Most matrices we have seen are square.

Same number of rows and columns.

Example:

[
 [1, 2]
 [3, 4]
]

2 * 2

A nonsquare matrix has different dimensions.

Example:

[
 [1, 2, 3]
 [4, 5, 6]
]

2 * 3

Nonsquare matrices can still perform transformations.

They often:

Expand dimensions

or

Reduce dimensions.

Example:

3D
 ↓
2D

or

2D
 ↓
3D

A nonsquare matrix cannot have an inverse because
it changes dimensionality.
"""



########## Why Nonsquare Matrices Matter ##########

"""
Machine learning constantly changes dimensions.

Examples:

Dataset
↓
30 Features
↓
PCA
↓
5 Features

or

Text
↓
Vector Embedding
↓
Higher-Dimensional Representation

Nonsquare matrices make this possible.

They compress or expand information.
"""



########## Nonsquare Matrices Using Notebook ##########
"""    Nonsquare Matrices Using Notebook
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

A = np.array([[1, 0],
              [0, 1],
              [1, 1]])            # 3x2: takes a 2D vector to a 3D vector

v = np.array([2, 3])
print("A shape:", A.shape)
print("A @ v =", A @ v)           # [2 3 5]
print("rank:", np.linalg.matrix_rank(A))   # 2: the outputs fill a plane inside 3D

B = np.array([[1, 0, 1],
              [0, 1, 1]])         # 2x3: takes a 3D vector to a 2D vector
print("B @ [1, 2, 3] =", B @ np.array([1, 2, 3]))
"""
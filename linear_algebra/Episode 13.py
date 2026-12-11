########## Change of Basis ##########

"""
A basis is a coordinate system.

Standard Basis:

(1,0)

(0,1)

But other coordinate systems
are possible.

Example:

(2,1)

(-1,1)

The vector does not change.

Only the coordinates change.
"""


########## Example ##########

"""
Think about language.

English

↓

French

↓

English

The meaning stays the same.

Only the representation changes.

Change of basis works
the same way.

Different coordinates.

Same vector.
"""


########## Why Change of Basis Matters ##########

"""
Machine Learning constantly
changes representations.

Examples:

PCA

Embeddings

Feature Engineering

Dimensionality Reduction

The data stays the same.

The coordinates change.
"""


########## Change of Basis Using Notebook ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

P = np.array([
    [2, -1],
    [1,  1]
])

v_theirs = np.array([-1, 2])

v_ours = P @ v_theirs

print("Our coordinates:", v_ours)

print(
    "Back to theirs:",
    np.linalg.inv(P) @ v_ours
)

Same vector.

Different coordinates.
"""


########## Important Observation ##########

"""
Changing basis does not change:

Trace

or

Determinant.

These belong to the
transformation itself.

Not the coordinate system.

Important clue:

Trace and Determinant
describe the transformation.
"""
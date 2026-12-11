########## Eigenvectors ##########

"""
Most vectors change direction
during a transformation.

Eigenvectors are special.

They stay on their own line.

Only their length changes.

Formula:

Av = λv

A

↓

Transformation

v

↓

Eigenvector

λ

↓

Eigenvalue
"""


########## Eigenvalues ##########

"""
Eigenvalues measure
how much stretching occurs.

λ > 1

↓

Expansion

λ < 1

↓

Compression

λ = 1

↓

No change

λ = 0

↓

Collapse
"""


########## Example ##########

"""
Suppose:

A transforms

v

into

3v

The direction stayed
exactly the same.

Only the length changed.

Eigenvalue = 3
"""


########## Why Eigenvectors Matter ##########

"""
Eigenvectors reveal the most
important directions in data.

Used in:

PCA

Computer Vision

Recommendation Systems

Machine Learning

They help discover
important patterns.
"""


########## Eigenvectors Using Notebook ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

A = np.array([
    [2, 1],
    [1, 2]
])

values, vectors = np.linalg.eig(A)

print("Eigenvalues:")

print(values)

print()

print("Eigenvectors:")

print(vectors)

Eigenvalues

↓

Stretch Amount

Eigenvectors

↓

Special Directions
"""


########## The Quick Trick ##########

"""
For 2*2 matrices
there is a shortcut.

Use:

Trace

and

Determinant

to calculate eigenvalues.

Useful shortcut.

Same answer.

Less work.
"""


########## Diagonalization ##########

"""
Some matrices can be rewritten as:

A = VDV⁻¹

V

↓

Eigenvectors

D

↓

Eigenvalues

This makes computations easier.

Example:

A⁵

Instead of:

A * A * A * A * A

Use:

VD⁵V⁻¹

Much faster.
"""


########## Three Special Cases ##########

"""
Stretch Matrix

↓

Real Eigenvectors

Real Eigenvalues


Shear Matrix

↓

One Eigen-Direction

Limited Eigenvectors


Rotation Matrix

↓

No Real Eigenvectors

Everything rotates.
"""


########## What To Notice ##########

"""
Stretch Matrix

↓

Eigenvalues = 2 and 3

Axes stay fixed.


Shear Matrix

↓

Both eigenvalues = 1

Only one real direction
stays fixed.


Rotation Matrix

↓

Eigenvalues become complex.

No real direction
stays fixed.

Everything rotates.
"""
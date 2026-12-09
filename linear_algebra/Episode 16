########## Abstract Vector Spaces ##########

"""
Vectors are not only arrows.

Vectors can also be:

Polynomials

Functions

Signals

Images

Embeddings

Anything that follows
vector rules.
"""


########## Polynomial Example ##########

"""
Polynomial:

1 + 2x + 3x² + 4x³

↓

[1,2,3,4]

Derivative

↓

Matrix Multiplication

Calculus

↓

Linear Algebra

Connected.
"""


########## Why Abstract Vector Spaces Matter ##########

"""
Modern AI rarely uses arrows.

Instead it uses:

Embeddings

Feature Vectors

Latent Spaces

The same linear algebra
still applies.

The objects changed.

The mathematics stayed the same.
"""


########## PCA Preview ##########

"""
PCA

=

Principal Component Analysis

Goal:

Find the directions
with the most variation.

Data

↓

Covariance Matrix

↓

Eigenvalues

↓

Eigenvectors

↓

Principal Components

Largest Eigenvalue

↓

Most Important Direction
"""


########## Eigenvectors Using Netflix Data ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

df = pd.read_csv("netflix_titles.csv")

movies = df[
    df["type"] == "Movie"
].copy()

movies["minutes"] = pd.to_numeric(
    movies["duration"]
    .str.replace(
        " min",
        "",
        regex=False
    ),
    errors="coerce"
)

data = movies[
    ["release_year", "minutes"]
].dropna()

cov = np.cov(
    data.to_numpy().T
)

values, vectors = np.linalg.eigh(cov)

print(values)

print(vectors)

Largest eigenvalue

↓

Largest variation

↓

Main PCA direction.
"""
########## Cross Product Duality ##########

"""
The cross product and determinant
are secretly connected.

Earlier:

v * w

↓

Created a vector.

Now:

p · (v * w)

↓

Creates a number.

That number equals:

The determinant.

The determinant represents:

Volume.

Three vectors:

p

v

w

↓

Create a 3D shape.

The determinant tells us
how much volume exists
inside that shape.
"""


########## Example ##########

"""
Three vectors:

p

v

w

↓

Create a box-like shape.

Volume = determinant.

If:

det = 0

↓

The vectors lie
on the same plane.

No volume exists.

If:

det ≠ 0

↓

Real 3D volume exists.
"""


########## Why Cross Product Duality Matters ##########

"""
Cross Product

+

Dot Product

↓

Determinant

↓

Volume

This connects:

Geometry

and

Linear Algebra.

Different viewpoints.

Same idea.
"""


########## Cross Product Duality Using Notebook ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

v = np.array([1, 2, 0])

w = np.array([0, 1, 3])

p = np.array([2, -1, 4])

print(
    "p · (v * w) =",
    p @ np.cross(v, w)
)

print(
    "det [p v w] =",
    round(
        np.linalg.det(
            np.column_stack([p, v, w])
        ),
        6
    )
)

Same answer.

Both represent volume.
"""


########## Cramer's Rule ##########

"""
Cramer's Rule solves:

A x = b

using determinants.

Every variable is found
by replacing a column.

Then calculating
a determinant.

Works only when:

det(A) ≠ 0

because the matrix
must have an inverse.
"""


########## Why Cramer's Rule Matters ##########

"""
Systems of Equations

↓

Determinants

↓

Solution

In practice:

np.linalg.solve()

is faster.

But Cramer's Rule reveals
what determinants are doing
behind the scenes.
"""


########## Cramer's Rule Using Notebook ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

A = np.array([
    [2, -1],
    [1,  1]
])

b = np.array([3, 2])

Solve:

A x = b

using determinants.

Compare with:

np.linalg.solve()

Same answer.
"""



########## Experimenting with np.linalg.eig() ##########

"""
Try different matrices.

Observe:

1. Eigenvalues

2. Eigenvectors

3. Special directions

4. When complex eigenvalues appear
"""


"""   Let's run a code block to see the results.
import numpy as np

matrices = {
    "stretch": np.array([
        [2, 0],
        [0, 3]
    ]),

    "shear": np.array([
        [1, 1],
        [0, 1]
    ]),

    "rotation": np.array([
        [0, -1],
        [1, 0]
    ])
}

for name, matrix in matrices.items():

    values, vectors = np.linalg.eig(matrix)

    print("\n", name.upper())

    print("Eigenvalues:")

    print(values)

    print("Eigenvectors:")

    print(vectors)
    """
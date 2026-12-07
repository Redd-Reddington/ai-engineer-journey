########## Cross Products ##########

"""
The cross product creates a new vector.

Formula:

a * b

Unlike the dot product:

Dot Product
↓

Number

Cross Product
↓

Vector

The resulting vector is always
perpendicular to both inputs.

Cross products only work in 3D.
"""


########## Example ##########

"""
Vector A

[1, 0, 0]

points along x-axis.

Vector B

[0, 1, 0]

points along y-axis.

A * B

creates

[0, 0, 1]

which points along z-axis.

The result is perpendicular
to both vectors.
"""



########## Right-Hand Rule ##########

"""
Cross products depend on order.

A * B

is usually different from

B * A

Example:

A * B

↓

[0, 0, 1]

B * A

↓

[0, 0, -1]

Direction changes.

The right-hand rule determines
which direction the new vector points.
"""



########## Why Cross Products Matter ##########

"""
Cross products are used heavily in:

Computer Graphics
Game Development
Physics
Robotics
3D Simulation

They are less common in machine learning
than dot products, but extremely important
when working with geometric data.
"""



########## Cross Products Using Notebook ##########
"""   Cross Products Using Notebook
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

i = np.array([1, 0, 0])
j = np.array([0, 1, 0])
print("i x j =", np.cross(i, j))        # [0 0 1]
print("j x i =", np.cross(j, i))        # [0 0 -1]: order matters

u = np.array([3, 0, 0])
v = np.array([0, 2, 0])
print("length of u x v:", np.linalg.norm(np.cross(u, v)))   # 6.0: area of the parallelogram

# the 2D determinant gives the same area
print("det:", np.linalg.det(np.array([[3, 0], [0, 2]])))     # 6.0
"""
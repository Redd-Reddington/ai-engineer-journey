########## Normal Distribution ##########

"""
The normal distribution
is the famous bell curve.

Shape:

       /\
      /  \
     /    \
    /      \
   /        \
  /          \

Most values stay
near the center.

Few values exist
at the extremes.

The curve is symmetrical.

Left side

=

Right side
"""


########## Mean, Median and Mode ##########

"""
For a perfect normal distribution:

Mean

=

Median

=

Mode

All three sit at
the center.

The curve is balanced.

No skew exists.
"""



########## Standard Deviation ##########

"""
Standard deviation measures

how spread out the data is.

Small Standard Deviation

↓

Values stay close
to the mean.

Large Standard Deviation

↓

Values spread out
from the mean.
"""


########## Empirical Rule ##########

"""
Normal distributions roughly follow:

68 - 95 - 99.7 Rule

About:

68%

within 1 Standard Deviation

95%

within 2 Standard Deviations

99.7%

within 3 Standard Deviations

Useful for detecting
unusual values.
"""


########## Why Normal Distributions Matter ##########

"""
Many real-world measurements
look approximately normal.

Examples:

Height

Weight

Test Scores

Manufacturing Errors

Movie Durations

Many statistical models
assume data follows
a normal distribution.
"""


########## Movie Duration vs Normal Distribution ##########

"""
Goal:

Compare Netflix movie durations

to

a perfect normal distribution.

Question:

Do movie durations behave
like a bell curve?

Or

Does the data have
unusual patterns?
"""


########## Movie Duration vs Normal Distribution Using Notebook ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from math import erf, sqrt, pi

sns.set_theme()

df = pd.read_csv("netflix_titles.csv")

movies = df[
    df["type"] == "Movie"
].copy()

m = pd.to_numeric(
    movies["duration"]
    .str.replace(
        " min",
        "",
        regex=False
    ),
    errors="coerce"
).dropna().to_numpy()

mu = m.mean()

sigma = m.std(
    ddof=1
)

print(
    "mean:",
    round(mu, 1)
)

print(
    "std:",
    round(sigma, 1)
)

Compare:

Predicted percentages

↓

Normal Curve

vs

Actual percentages

↓

Netflix Data

The closer they match,

the more normal
the data looks.
"""


########## What To Look For ##########

"""
Predicted Share

↓

Normal Curve

Actual Share

↓

Netflix Data

If values stay close:

Data is approximately normal.

If values differ greatly:

Data is not normal.

Possible reasons:

Long Tail

Outliers

Multiple Clusters

Skewed Distribution
"""


########## Binomial Distribution ##########

"""
A binomial distribution models
repeated Success / Failure outcomes.

Only two outcomes exist.

Examples:

Heads

or

Tails

Yes

or

No

Win

or

Lose

TV-MA

or

Not TV-MA
"""


########## Four Binomial Conditions ##########

"""
A distribution is binomial when:

1.

Fixed Number Of Trials

2.

Only Two Outcomes

3.

Same Probability

4.

Independent Trials

If one condition fails,

the situation is not truly
binomial.
"""


########## Example ##########

"""
Flip a coin

20 times.

Possible question:

How many Heads
should we expect?

Probability:

P(Heads)

=

0.5

Expected Heads

=

20 * 0.5

=

10
"""


########## Why Binomial Distributions Matter ##########

"""
Many business and machine learning
problems are binomial.

Examples:

Customer Buys

or

Doesn't Buy


Loan Approved

or

Rejected


Email Opened

or

Ignored


Ad Clicked

or

Not Clicked
"""


########## Netflix Example ##########

"""
Question:

If we randomly choose

20 Netflix titles,

how many should be TV-MA?

TV-MA

↓

Success

Everything Else

↓

Failure

This allows us to apply
the binomial distribution.
"""


########## Binomial Distribution Using Notebook ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from math import comb

sns.set_theme()

df = pd.read_csv(
    "netflix_titles.csv"
)

p = (
    df["rating"]
    == "TV-MA"
).mean()

n = 20

Expected Count

↓

n * p

Probability

↓

Binomial Formula

Simulation

↓

Random Sampling

Compare:

Formula

vs

Simulation

Results should
be very similar.
"""


########## Formula vs Simulation ##########

"""
A formula gives
the theoretical answer.

A simulation gives
an experimental answer.

If both agree:

The mathematical model
matches reality.

This is an important idea
in statistics.
"""


########## Normal vs Binomial ##########

"""
Normal Distribution

↓

Continuous Values

Examples:

Height

Weight

Temperature

Movie Length


Binomial Distribution

↓

Success Counts

Examples:

Sales

Clicks

Approvals

TV-MA Titles
"""


########## Why This Matters For AI ##########

"""
Linear Algebra

↓

How Data Moves


Statistics

↓

How Data Behaves


Normal Distribution

↓

Understand Variation


Binomial Distribution

↓

Understand Probability


Machine Learning

↓

Uses Both
"""
########## Conditional Probability ##########

"""
Conditional probability means:

The probability of something

given

that we already know
something else.

Written as:

P(A | B)

Read as:

Probability of A

given B

New information

↓

Updated probability.
"""


########## Example ##########

"""
Question:

What is the probability
that a title is TV-MA?

That is:

P(TV-MA)

Now suppose we know
the title is a Movie.

Question changes:

P(TV-MA | Movie)

The probability can change.

This is conditional probability.
"""


########## Why Conditional Probability Matters ##########

"""
Many machine learning systems
make predictions using
additional information.

Examples:

Spam Detection

Medical Diagnosis

Fraud Detection

Recommendation Systems

Additional Information

↓

Better Probability Estimates
"""


########## Conditional Probability Using Netflix Data ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

df = pd.read_csv(
    "netflix_titles.csv"
)

df["is_movie"] = (
    df["type"] == "Movie"
)

df["is_tvma"] = (
    df["rating"] == "TV-MA"
)

P(Movie)

↓

Chance a random title
is a movie.

P(TV-MA)

↓

Chance a random title
is TV-MA.

P(TV-MA | Movie)

↓

Chance a title is TV-MA

given

that it is a Movie.
"""


########## Important Observation ##########

"""
P(TV-MA | Movie)

and

P(Movie | TV-MA)

are NOT the same thing.

Order matters.

Example:

Probability of Rain

given Clouds

≠

Probability of Clouds

given Rain

Conditional probabilities
change direction.
"""


########## Independence ##########

"""
Two events are independent when:

Learning one event

does not change

the probability of the other.

If independent:

P(A and B)

=

P(A) * P(B)

If the values differ,

the events are related.
"""


########## Netflix Independence Check ##########

"""
Compare:

P(Movie and TV-MA)

with

P(Movie) * P(TV-MA)

If the values differ,

Movie Type

and

Rating

are not independent.
"""


########## Bayes' Theorem ##########

"""
Bayes' Theorem updates
probabilities using evidence.

Formula:

P(A | B)

=

P(B | A) * P(A)

----------------
      P(B)

Prior Belief

↓

Evidence

↓

Updated Belief
"""


########## Why Bayes Matters ##########

"""
Bayes is one of the most important
ideas in Artificial Intelligence.

Used in:

Spam Filters

Medical AI

Search Ranking

Fraud Detection

Recommendation Systems

New Evidence

↓

Updated Probability
"""


########## Law of Total Probability ##########

"""
Bayes depends on another rule.

Law of Total Probability.

Example:

P(TV-MA)

=

P(TV-MA | Movie)

* P(Movie)

+

P(TV-MA | TV Show)

* P(TV Show)

This combines all possible ways
that TV-MA can occur.
"""


########## Bayes Using Netflix Data ##########

"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

Calculate:

P(Movie | TV-MA)

using:

Bayes' Theorem

Then compare it with:

The actual value
counted directly
from the dataset.

If they match,

Bayes works exactly
as expected.
"""


########## Base Rate Trap ##########

"""
One of the most common
probability mistakes.

A test can be:

90% accurate

but still be wrong
most of the time.

Why?

Because the event
being tested is rare.

This is called:

Base Rate Neglect.
"""


########## Example ##########

"""
Suppose:

1%

of items have a problem.

A test catches:

90%

of real problems.

Sounds great.

But the test also
produces false positives.

Many flagged items

↓

Are actually fine.

The rarity of the problem
changes the result.
"""


########## Why Base Rates Matter ##########

"""
Medical Testing

Fraud Detection

Cybersecurity

Quality Control

Machine Learning

Rare events can make
probabilities behave in
surprising ways.

Always consider:

Base Rate

before interpreting results.
"""


########## Base Rate Simulation Using Notebook ##########

"""
prevalence = 0.01

sensitivity = 0.90

false_positive = 0.05

True Problem

↓

1%

Test Accuracy

↓

90%

False Positives

↓

5%

Bayes shows that:

P(problem | flagged)

is much lower than 90%.

Because the problem
is rare.
"""


########## Country Given Type ##########

"""
Conditional probabilities
always depend on direction.

Example:

P(United States | Movie)

and

P(Movie | United States)

answer different questions.

One conditions on:

Movie

The other conditions on:

United States

Same variables.

Different probability.
"""


########## Country Probability Using Netflix Data ##########

"""
is_us

↓

Title contains:

United States

is_movie

↓

Title Type = Movie

Compare:

P(US | Movie)

and

P(Movie | US)

Notice:

Different conditions

↓

Different probabilities.
"""
"""21   Discrete probability

General notation
We say “P sub i is the probability that X equals i. The probabilities of all C classes sum to one.”

This example
We say “The three probabilities are 0.2, 0.5 and 0.3. They add to 1 and each is at least zero.”

Goodfellow, Bengio & Courville, Deep Learning, §3.3.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/prob.html"

CARD_NOTATION = (
    r"p_i=P(X=i),\qquad \sum_{i=1}^C p_i=1",
    r"p_1+p_2+p_3=0.2+0.5+0.3=1,\quad p_i\geq 0",
)


# %% 21.01  One of two classes
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{1}{1+1}=\frac{1}{2}=0.5
# We say “The probability of E is the sum of 1, divided by the sum of 1 plus 1. That is 1
# over 2, which equals 0.5.”
def example_01():
    """The class counts are [1, 1]. Choose one observation uniformly. Find the probability of the event with class 2."""
    counts = [1, 1]
    selected = [2]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.02  Even faces on a die
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{1+1+1}{1+1+1+1+1+1}=\frac{3}{6}=0.5
# We say “The probability of E is the sum of 1 plus 1 plus 1, divided by the sum of 1 plus 1
# plus 1 plus 1 plus 1 plus 1. That is 3 over 6, which equals 0.5.”
def example_02():
    """The class counts are [1, 1, 1, 1, 1, 1]. Choose one observation uniformly. Find the probability of the event with classes [2, 4, 6]."""
    counts = [1, 1, 1, 1, 1, 1]
    selected = [2, 4, 6]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.03  Disjoint classes
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{2+5}{2+3+5}=\frac{7}{10}=0.7
# We say “The probability of E is the sum of 2 plus 5, divided by the sum of 2 plus 3 plus
# 5. That is 7 over 10, which equals 0.7.”
def example_03():
    """The class counts are [2, 3, 5]. Choose one observation uniformly. Find the probability of the event with classes [1, 3]."""
    counts = [2, 3, 5]
    selected = [1, 3]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.04  A zero count
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{0}{0+3+1}=\frac{0}{4}=0
# We say “The probability of E is the sum of 0, divided by the sum of 0 plus 3 plus 1. That
# is 0 over 4, which equals 0.”
def example_04():
    """The class counts are [0, 3, 1]. Choose one observation uniformly. Find the probability of the event with class 1."""
    counts = [0, 3, 1]
    selected = [1]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.05  A single class
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{7}{7}=\frac{7}{7}=1
# We say “The probability of E is the sum of 7, divided by the sum of 7. That is 7 over 7,
# which equals 1.”
def example_05():
    """The class counts are [7]. Choose one observation uniformly. Find the probability of the event with class 1."""
    counts = [7]
    selected = [1]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.06  The empty event
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{0}{4+1+2}=\frac{0}{7}=0
# We say “The probability of E is the sum of zero, divided by the sum of 4 plus 1 plus 2.
# That is 0 over 7, which equals 0.”
def example_06():
    """The class counts are [4, 1, 2]. Choose one observation uniformly. Find the probability of the event with no classes."""
    counts = [4, 1, 2]
    selected = []
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.07  The whole space
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{3+1+0}{3+1+0}=\frac{4}{4}=1
# We say “The probability of E is the sum of 3 plus 1 plus 0, divided by the sum of 3 plus 1
# plus 0. That is 4 over 4, which equals 1.”
def example_07():
    """The class counts are [3, 1, 0]. Choose one observation uniformly. Find the probability of the event with classes [1, 2, 3]."""
    counts = [3, 1, 0]
    selected = [1, 2, 3]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.08  An upper tail
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{3+4}{1+2+3+4}=\frac{7}{10}=0.7
# We say “The probability of E is the sum of 3 plus 4, divided by the sum of 1 plus 2 plus 3
# plus 4. That is 7 over 10, which equals 0.7.”
def example_08():
    """The class counts are [1, 2, 3, 4]. Choose one observation uniformly. Find the probability of the event with classes [3, 4]."""
    counts = [1, 2, 3, 4]
    selected = [3, 4]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.09  One middle class
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{2}{1+2+1}=\frac{2}{4}=0.5
# We say “The probability of E is the sum of 2, divided by the sum of 1 plus 2 plus 1. That
# is 2 over 4, which equals 0.5.”
def example_09():
    """The class counts are [1, 2, 1]. Choose one observation uniformly. Find the probability of the event with class 2."""
    counts = [1, 2, 1]
    selected = [2]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.10  Two rare extremes
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{1+1}{1+98+1}=\frac{2}{100}=0.02
# We say “The probability of E is the sum of 1 plus 1, divided by the sum of 1 plus 98 plus
# 1. That is 2 over 100, which equals 0.02.”
def example_10():
    """The class counts are [1, 98, 1]. Choose one observation uniformly. Find the probability of the event with classes [1, 3]."""
    counts = [1, 98, 1]
    selected = [1, 3]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.11  Responses that missed cache
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{15+5}{80+15+5}=\frac{20}{100}=0.2
# We say “The probability of E is the sum of 15 plus 5, divided by the sum of 80 plus 15
# plus 5. That is 20 over 100, which equals 0.2.”
def example_11():
    """A log groups requests as hits, misses or stale entries. The class counts are [80, 15, 5]. Choose one observation uniformly. Find the probability of the event with classes [2, 3]."""
    counts = [80, 15, 5]
    selected = [2, 3]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.12  Selecting a blue tile
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{4}{4+9+7}=\frac{4}{20}=0.2
# We say “The probability of E is the sum of 4, divided by the sum of 4 plus 9 plus 7. That
# is 4 over 20, which equals 0.2.”
def example_12():
    """A bag holds blue, white and green tiles. Draw one tile uniformly. The class counts are [4, 9, 7]. Choose one observation uniformly. Find the probability of the event with class 1."""
    counts = [4, 9, 7]
    selected = [1]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.13  Failed batch jobs
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{1}{27+2+1}=\frac{1}{30}\approx 0.0333333
# We say “The probability of E is the sum of 1, divided by the sum of 27 plus 2 plus 1. That
# is 1 over 30, which is about 0.0333333.”
def example_13():
    """Jobs finish on time, finish late or fail. Select one job uniformly. The class counts are [27, 2, 1]. Choose one observation uniformly. Find the probability of the event with class 3."""
    counts = [27, 2, 1]
    selected = [3]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.14  Two shifts combined
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{10+35}{10+35+5}=\frac{45}{50}=0.9
# We say “The probability of E is the sum of 10 plus 35, divided by the sum of 10 plus 35
# plus 5. That is 45 over 50, which equals 0.9.”
def example_14():
    """Records belong to morning, evening or night shifts. Select morning or evening. The class counts are [10, 35, 5]. Choose one observation uniformly. Find the probability of the event with classes [1, 2]."""
    counts = [10, 35, 5]
    selected = [1, 2]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# %% 21.15  A queue audit
# General notation  P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}
# We say “The probability of E is the sum of counts n sub i for i in E, divided by the sum
# of counts from i equals 1 through C.”
# This example      P(E)=\frac{12+3}{35+12+3}=\frac{15}{50}=0.3
# We say “The probability of E is the sum of 12 plus 3, divided by the sum of 35 plus 12
# plus 3. That is 15 over 50, which equals 0.3.”
def example_15():
    """Tickets are unassigned, open or resolved. Count tickets that have been assigned. The class counts are [35, 12, 3]. Choose one observation uniformly. Find the probability of the event with classes [2, 3]."""
    counts = [35, 12, 3]
    selected = [2, 3]
    favorable = sum(counts[k-1] for k in selected)
    result = favorable / sum(counts)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'One of two classes',
     'question': 'The class counts are [1, 1]. Choose one observation uniformly. Find the '
                 'probability of the event with class 2.',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{1}{1+1}=\frac{1}{2}=0.5",
     'reading': 'The probability of this event equals the selected count, 1, divided by the sample '
                'size, 2.',
     'steps': ['Add all the class counts to get 2. Every individual observation has probability '
               '1/2, even when classes differ in size.',
               'Class positions start at 1. Look up position 2 at Python index 1. Its count is 1.',
               'The selected count is 1. Each observation belongs to only one class, so we can add '
               'counts without overlap.',
               'Divide 1 by 2. This gives 1/2, or about 0.5. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 50%.',
     'check': 'The complement contains 1 observations. The two probabilities add to (1 + 1) / 2 = '
              '1.'},
 2: {'title': 'Even faces on a die',
     'question': 'The class counts are [1, 1, 1, 1, 1, 1]. Choose one observation uniformly. Find '
                 'the probability of the event with classes [2, 4, 6].',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{1+1+1}{1+1+1+1+1+1}=\frac{3}{6}=0.5",
     'reading': 'The probability of this event equals the selected count, 3, divided by the sample '
                'size, 6.',
     'steps': ['Add all the class counts to get 6. Every individual observation has probability '
               '1/6, even when classes differ in size.',
               'Class positions start at 1. Look up position 2 at Python index 1. Its count is 1.',
               'The selected count is 1 + 1 + 1 = 3. Each observation belongs to only one class, '
               'so we can add counts without overlap.',
               'Divide 3 by 6. This gives 1/2, or about 0.5. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 50%.',
     'check': 'The complement contains 3 observations. The two probabilities add to (3 + 3) / 6 = '
              '1.'},
 3: {'title': 'Disjoint classes',
     'question': 'The class counts are [2, 3, 5]. Choose one observation uniformly. Find the '
                 'probability of the event with classes [1, 3].',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{2+5}{2+3+5}=\frac{7}{10}=0.7",
     'reading': 'The probability of this event equals the selected count, 7, divided by the sample '
                'size, 10.',
     'steps': ['Add all the class counts to get 10. Every individual observation has probability '
               '1/10, even when classes differ in size.',
               'Class positions start at 1. Look up position 1 at Python index 0. Its count is 2.',
               'The selected count is 2 + 5 = 7. Each observation belongs to only one class, so we '
               'can add counts without overlap.',
               'Divide 7 by 10. This gives 7/10, or about 0.7. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 70%.',
     'check': 'The complement contains 3 observations. The two probabilities add to (7 + 3) / 10 = '
              '1.'},
 4: {'title': 'A zero count',
     'question': 'The class counts are [0, 3, 1]. Choose one observation uniformly. Find the '
                 'probability of the event with class 1.',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{0}{0+3+1}=\frac{0}{4}=0",
     'reading': 'The probability of this event equals the selected count, 0, divided by the sample '
                'size, 4.',
     'steps': ['Add all the class counts to get 4. Every individual observation has probability '
               '1/4, even when classes differ in size.',
               'Class positions start at 1. Look up position 1 at Python index 0. Its count is 0.',
               'The selected count is 0. The event is possible only in classes with nonzero '
               'counts.',
               'Divide 0 by 4. This gives 0, or about 0. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 0%.',
     'check': 'The complement contains 4 observations. The two probabilities add to (0 + 4) / 4 = '
              '1.'},
 5: {'title': 'A single class',
     'question': 'The class counts are [7]. Choose one observation uniformly. Find the probability '
                 'of the event with class 1.',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{7}{7}=\frac{7}{7}=1",
     'reading': 'The probability of this event equals the selected count, 7, divided by the sample '
                'size, 7.',
     'steps': ['Add all the class counts to get 7. Every individual observation has probability '
               '1/7, even when classes differ in size.',
               'Class positions start at 1. Look up position 1 at Python index 0. Its count is 7.',
               'The selected count is 7. Every class is included, even one with zero mass.',
               'Divide 7 by 7. This gives 1, or about 1. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 100%.',
     'check': 'The complement contains 0 observations. The two probabilities add to (7 + 0) / 7 = '
              '1.'},
 6: {'title': 'The empty event',
     'question': 'The class counts are [4, 1, 2]. Choose one observation uniformly. Find the '
                 'probability of the event with no classes.',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{0}{4+1+2}=\frac{0}{7}=0",
     'reading': 'The probability of this event equals the selected count, 0, divided by the sample '
                'size, 7.',
     'steps': ['Add all the class counts to get 7. Every individual observation has probability '
               '1/7, even when classes differ in size.',
               'Class positions start at 1. The selection list is empty, so skip every lookup.',
               'The selected count is 0. An empty event has no favorable observations.',
               'Divide 0 by 7. This gives 0, or about 0. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 0%.',
     'check': 'The complement contains 7 observations. The two probabilities add to (0 + 7) / 7 = '
              '1.'},
 7: {'title': 'The whole space',
     'question': 'The class counts are [3, 1, 0]. Choose one observation uniformly. Find the '
                 'probability of the event with classes [1, 2, 3].',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{3+1+0}{3+1+0}=\frac{4}{4}=1",
     'reading': 'The probability of this event equals the selected count, 4, divided by the sample '
                'size, 4.',
     'steps': ['Add all the class counts to get 4. Every individual observation has probability '
               '1/4, even when classes differ in size.',
               'Class positions start at 1. Look up position 1 at Python index 0. Its count is 3.',
               'The selected count is 3 + 1 + 0 = 4. Every class is included, even one with zero '
               'mass.',
               'Divide 4 by 4. This gives 1, or about 1. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 100%.',
     'check': 'The complement contains 0 observations. The two probabilities add to (4 + 0) / 4 = '
              '1.'},
 8: {'title': 'An upper tail',
     'question': 'The class counts are [1, 2, 3, 4]. Choose one observation uniformly. Find the '
                 'probability of the event with classes [3, 4].',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{3+4}{1+2+3+4}=\frac{7}{10}=0.7",
     'reading': 'The probability of this event equals the selected count, 7, divided by the sample '
                'size, 10.',
     'steps': ['Add all the class counts to get 10. Every individual observation has probability '
               '1/10, even when classes differ in size.',
               'Class positions start at 1. Look up position 3 at Python index 2. Its count is 3.',
               'The selected count is 3 + 4 = 7. Each observation belongs to only one class, so we '
               'can add counts without overlap.',
               'Divide 7 by 10. This gives 7/10, or about 0.7. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 70%.',
     'check': 'The complement contains 3 observations. The two probabilities add to (7 + 3) / 10 = '
              '1.'},
 9: {'title': 'One middle class',
     'question': 'The class counts are [1, 2, 1]. Choose one observation uniformly. Find the '
                 'probability of the event with class 2.',
     'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
     'substitution': r"P(E)=\frac{2}{1+2+1}=\frac{2}{4}=0.5",
     'reading': 'The probability of this event equals the selected count, 2, divided by the sample '
                'size, 4.',
     'steps': ['Add all the class counts to get 4. Every individual observation has probability '
               '1/4, even when classes differ in size.',
               'Class positions start at 1. Look up position 2 at Python index 1. Its count is 2.',
               'The selected count is 2. Each observation belongs to only one class, so we can add '
               'counts without overlap.',
               'Divide 2 by 4. This gives 1/2, or about 0.5. The plot gives separate class '
               'probabilities.'],
     'answer': 'Probability of the event is about 50%.',
     'check': 'The complement contains 2 observations. The two probabilities add to (2 + 2) / 4 = '
              '1.'},
 10: {'title': 'Two rare extremes',
      'question': 'The class counts are [1, 98, 1]. Choose one observation uniformly. Find the '
                  'probability of the event with classes [1, 3].',
      'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
      'substitution': r"P(E)=\frac{1+1}{1+98+1}=\frac{2}{100}=0.02",
      'reading': 'The probability of this event equals the selected count, 2, divided by the '
                 'sample size, 100.',
      'steps': ['Add all the class counts to get 100. Every individual observation has probability '
                '1/100, even when classes differ in size.',
                'Class positions start at 1. Look up position 1 at Python index 0. Its count is 1.',
                'The selected count is 1 + 1 = 2. Each observation belongs to only one class, so '
                'we can add counts without overlap.',
                'Divide 2 by 100. This gives 1/50, or about 0.02. The plot gives separate class '
                'probabilities.'],
      'answer': 'Probability of the event is about 2%.',
      'check': 'The complement contains 98 observations. The two probabilities add to (2 + 98) / '
               '100 = 1.'},
 11: {'title': 'Responses that missed cache',
      'question': 'A log groups requests as hits, misses or stale entries. The class counts are '
                  '[80, 15, 5]. Choose one observation uniformly. Find the probability of the '
                  'event with classes [2, 3].',
      'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
      'substitution': r"P(E)=\frac{15+5}{80+15+5}=\frac{20}{100}=0.2",
      'reading': 'The probability of this event equals the selected count, 20, divided by the '
                 'sample size, 100.',
      'steps': ['Add all the class counts to get 100. Every individual observation has probability '
                '1/100, even when classes differ in size.',
                'Class positions start at 1. Look up position 2 at Python index 1. Its count is '
                '15.',
                'The selected count is 15 + 5 = 20. Each observation belongs to only one class, so '
                'we can add counts without overlap.',
                'Divide 20 by 100. This gives 1/5, or about 0.2. The plot gives separate class '
                'probabilities.'],
      'answer': 'Probability of a miss or stale entry is about 20%.',
      'check': 'The complement contains 80 observations. The two probabilities add to (20 + 80) / '
               '100 = 1.'},
 12: {'title': 'Selecting a blue tile',
      'question': 'A bag holds blue, white and green tiles. Draw one tile uniformly. The class '
                  'counts are [4, 9, 7]. Choose one observation uniformly. Find the probability of '
                  'the event with class 1.',
      'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
      'substitution': r"P(E)=\frac{4}{4+9+7}=\frac{4}{20}=0.2",
      'reading': 'The probability of this event equals the selected count, 4, divided by the '
                 'sample size, 20.',
      'steps': ['Add all the class counts to get 20. Every individual observation has probability '
                '1/20, even when classes differ in size.',
                'Class positions start at 1. Look up position 1 at Python index 0. Its count is 4.',
                'The selected count is 4. Each observation belongs to only one class, so we can '
                'add counts without overlap.',
                'Divide 4 by 20. This gives 1/5, or about 0.2. The plot gives separate class '
                'probabilities.'],
      'answer': 'Probability of drawing blue is about 20%.',
      'check': 'The complement contains 16 observations. The two probabilities add to (4 + 16) / '
               '20 = 1.'},
 13: {'title': 'Failed batch jobs',
      'question': 'Jobs finish on time, finish late or fail. Select one job uniformly. The class '
                  'counts are [27, 2, 1]. Choose one observation uniformly. Find the probability '
                  'of the event with class 3.',
      'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
      'substitution': r"P(E)=\frac{1}{27+2+1}=\frac{1}{30}\approx 0.0333333",
      'reading': 'The probability of this event equals the selected count, 1, divided by the '
                 'sample size, 30.',
      'steps': ['Add all the class counts to get 30. Every individual observation has probability '
                '1/30, even when classes differ in size.',
                'Class positions start at 1. Look up position 3 at Python index 2. Its count is 1.',
                'The selected count is 1. Each observation belongs to only one class, so we can '
                'add counts without overlap.',
                'Divide 1 by 30. This gives 1/30, or about 0.0333333. The plot gives separate '
                'class probabilities.'],
      'answer': 'Probability of a failed job is about 3.33333%.',
      'check': 'The complement contains 29 observations. The two probabilities add to (1 + 29) / '
               '30 = 1.'},
 14: {'title': 'Two shifts combined',
      'question': 'Records belong to morning, evening or night shifts. Select morning or evening. '
                  'The class counts are [10, 35, 5]. Choose one observation uniformly. Find the '
                  'probability of the event with classes [1, 2].',
      'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
      'substitution': r"P(E)=\frac{10+35}{10+35+5}=\frac{45}{50}=0.9",
      'reading': 'The probability of this event equals the selected count, 45, divided by the '
                 'sample size, 50.',
      'steps': ['Add all the class counts to get 50. Every individual observation has probability '
                '1/50, even when classes differ in size.',
                'Class positions start at 1. Look up position 1 at Python index 0. Its count is '
                '10.',
                'The selected count is 10 + 35 = 45. Each observation belongs to only one class, '
                'so we can add counts without overlap.',
                'Divide 45 by 50. This gives 9/10, or about 0.9. The plot gives separate class '
                'probabilities.'],
      'answer': 'Probability of a morning or evening record is about 90%.',
      'check': 'The complement contains 5 observations. The two probabilities add to (45 + 5) / 50 '
               '= 1.'},
 15: {'title': 'A queue audit',
      'question': 'Tickets are unassigned, open or resolved. Count tickets that have been '
                  'assigned. The class counts are [35, 12, 3]. Choose one observation uniformly. '
                  'Find the probability of the event with classes [2, 3].',
      'notation': r"P(E)=\frac{\sum_{i\in E}n_i}{\sum_{i=1}^C n_i}",
      'substitution': r"P(E)=\frac{12+3}{35+12+3}=\frac{15}{50}=0.3",
      'reading': 'The probability of this event equals the selected count, 15, divided by the '
                 'sample size, 50.',
      'steps': ['Add all the class counts to get 50. Every individual observation has probability '
                '1/50, even when classes differ in size.',
                'Class positions start at 1. Look up position 2 at Python index 1. Its count is '
                '12.',
                'The selected count is 12 + 3 = 15. Each observation belongs to only one class, so '
                'we can add counts without overlap.',
                'Divide 15 by 50. This gives 3/10, or about 0.3. The plot gives separate class '
                'probabilities.'],
      'answer': 'Probability of an assigned ticket is about 30%.',
      'check': 'The complement contains 35 observations. The two probabilities add to (15 + 35) / '
               '50 = 1.'}}

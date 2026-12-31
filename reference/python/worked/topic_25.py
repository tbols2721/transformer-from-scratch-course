"""25   Causal masking

General notation
We say “S tilde sub i j equals s sub i j plus M sub i j.”

This example
We say “Add zero and negative infinity to the entries 3 and 1. The result is 3 and negative infinity. Adding two zeros leaves 2 and 4 unchanged.”

Vaswani et al., Attention Is All You Need (2017), §3.2.1, Eq. (1) and §3.2.3
"""

SOURCE = "https://arxiv.org/pdf/1706.03762#page=5"

CARD_NOTATION = (
    r"\tilde{s}_{ij}=s_{ij}+M_{ij}",
    r"(3,1)+(0,-\infty)=(3,-\infty),\quad (2,4)+(0,0)=(2,4)",
)


# %% 25.01  A single token
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{1}=\mathrm{softmax}(5)
# We say “Row 1 of the weights is the softmax of 5.”
def example_01():
    """Scores are [5]. Apply a causal mask at position 1, then compute the weights."""
    import math
    z, i = [5], 1
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.02  Hide a high future score
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{1}=\mathrm{softmax}(1,-\infty)
# We say “Row 1 of the weights is the softmax of 1, negative infinity.”
def example_02():
    """Scores are [1, 9]. Apply a causal mask at position 1, then compute the weights."""
    import math
    z, i = [1, 9], 1
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.03  Reveal the second position
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{2}=\mathrm{softmax}(1,9)
# We say “Row 2 of the weights is the softmax of 1, 9.”
def example_03():
    """Scores are [1, 9]. Apply a causal mask at position 2, then compute the weights."""
    import math
    z, i = [1, 9], 2
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.04  Two identical visible scores
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{2}=\mathrm{softmax}(-3,-3,-\infty)
# We say “Row 2 of the weights is the softmax of negative 3, negative 3, negative infinity.”
def example_04():
    """Scores are [-3, -3, 20]. Apply a causal mask at position 2, then compute the weights."""
    import math
    z, i = [-3, -3, 20], 2
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.05  At the last position
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{3}=\mathrm{softmax}(1,2,3)
# We say “Row 3 of the weights is the softmax of 1, 2, 3.”
def example_05():
    """Scores are [1, 2, 3]. Apply a causal mask at position 3, then compute the weights."""
    import math
    z, i = [1, 2, 3], 3
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.06  A uniform prefix
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{2}=\mathrm{softmax}(0,0,-\infty,-\infty)
# We say “Row 2 of the weights is the softmax of 0, 0, negative infinity, negative
# infinity.”
def example_06():
    """Scores are [0, 0, 0, 0]. Apply a causal mask at position 2, then compute the weights."""
    import math
    z, i = [0, 0, 0, 0], 2
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.07  A negative visible row
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{3}=\mathrm{softmax}(-2,-3,-4,-\infty)
# We say “Row 3 of the weights is the softmax of negative 2, negative 3, negative 4,
# negative infinity.”
def example_07():
    """Scores are [-2, -3, -4, 0]. Apply a causal mask at position 3, then compute the weights."""
    import math
    z, i = [-2, -3, -4, 0], 3
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.08  One visible entry
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{1}=\mathrm{softmax}(0,-\infty,-\infty,-\infty)
# We say “Row 1 of the weights is the softmax of 0, negative infinity, negative infinity,
# negative infinity.”
def example_08():
    """Scores are [0, 7, -1, 2]. Apply a causal mask at position 1, then compute the weights."""
    import math
    z, i = [0, 7, -1, 2], 1
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.09  Tied visible leaders
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{3}=\mathrm{softmax}(2,1,2,-\infty)
# We say “Row 3 of the weights is the softmax of 2, 1, 2, negative infinity.”
def example_09():
    """Scores are [2, 1, 2, 4]. Apply a causal mask at position 3, then compute the weights."""
    import math
    z, i = [2, 1, 2, 4], 3
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.10  Four visible positions
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{4}=\mathrm{softmax}(3,2,1,0,-\infty)
# We say “Row 4 of the weights is the softmax of 3, 2, 1, 0, negative infinity.”
def example_10():
    """Scores are [3, 2, 1, 0, -1]. Apply a causal mask at position 4, then compute the weights."""
    import math
    z, i = [3, 2, 1, 0, -1], 4
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.11  Streaming captions
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{2}=\mathrm{softmax}(1,2,-\infty)
# We say “Row 2 of the weights is the softmax of 1, 2, negative infinity.”
def example_11():
    """At word 2, a captioning system uses only the transcript available through this word. Scores are [1, 2, 9]. Apply a causal mask at position 2, then compute the weights."""
    import math
    z, i = [1, 2, 9], 2
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.12  Sensor history
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{3}=\mathrm{softmax}(-1,0,1,-\infty)
# We say “Row 3 of the weights is the softmax of negative 1, 0, 1, negative infinity.”
def example_12():
    """A forecast model predicts reading 4 after reading 3 arrives. Include the latest observed sample. Scores are [-1, 0, 1, 8]. Apply a causal mask at position 3, then compute the weights."""
    import math
    z, i = [-1, 0, 1, 8], 3
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.13  First action in a replay
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{1}=\mathrm{softmax}(4,-\infty,-\infty,-\infty)
# We say “Row 1 of the weights is the softmax of 4, negative infinity, negative infinity,
# negative infinity.”
def example_13():
    """Replay a four-action sequence. At action 1, hide all later actions. Scores are [4, 9, 2, 3]. Apply a causal mask at position 1, then compute the weights."""
    import math
    z, i = [4, 9, 2, 3], 1
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.14  Live request history
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{3}=\mathrm{softmax}(0,1,0,-\infty,-\infty)
# We say “Row 3 of the weights is the softmax of 0, 1, 0, negative infinity, negative
# infinity.”
def example_14():
    """At request 3, build a representation for predicting the next request. Scores are [0, 1, 0, 7, 4]. Apply a causal mask at position 3, then compute the weights."""
    import math
    z, i = [0, 1, 0, 7, 4], 3
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# %% 25.15  Notes entered in order
# General notation  \mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)
# We say “The weights in row i equal the softmax of the score row s sub i plus the mask row
# M sub i.”
# This example      \mathbf{a}_{2}=\mathrm{softmax}(3,2,-\infty,-\infty)
# We say “Row 2 of the weights is the softmax of 3, 2, negative infinity, negative
# infinity.”
def example_15():
    """Summarize the record through its second note. Later notes must remain hidden. Scores are [3, 2, 3, 5]. Apply a causal mask at position 2, then compute the weights."""
    import math
    z, i = [3, 2, 3, 5], 2
    visible = z[:i]
    m = max(visible)
    e = [math.exp(x-m) for x in visible]
    s = sum(e)
    result = [v/s for v in e] + [0]*(len(z)-i)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A single token',
     'question': 'Scores are [5]. Apply a causal mask at position 1, then compute the weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{1}=\mathrm{softmax}(5)",
     'reading': 'Allow source j through destination 1, including 1 itself. Hide any source with a '
                'larger index.',
     'steps': ['Give the only source position 1. Keep j ≤ 1. In Python, z[:1] returns exactly '
               'these scores, [5].',
               'This is the final position. No source has index above 1. All scores are visible.',
               'Use the maximum of the visible scores, 5, for stability. Subtract it and '
               'exponentiate. The visible numerators are [1].',
               'The denominator is about 1. Divide each visible numerator by this same sum. For '
               'the first source, 1 / 1 gives 1.',
               'Keep the single original slot. The row has no padding. Each visible score '
               'contributes a positive numerator.'],
     'answer': 'Weights at position 1 are approximately [1].',
     'check': 'With all positions visible, the weights must agree with unmasked softmax. They sum '
              'to one.'},
 2: {'title': 'Hide a high future score',
     'question': 'Scores are [1, 9]. Apply a causal mask at position 1, then compute the weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{1}=\mathrm{softmax}(1,-\infty)",
     'reading': 'Allow source j through destination 1, including 1 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 2 sources from one. Keep j ≤ 1. In Python, z[:1] returns exactly these '
               'scores, [1].',
               'At source 2, 2 > 1. Replace 9 with negative infinity. Every later source also '
               'receives zero weight.',
               'Use the maximum of the visible scores, 1, for stability. Subtract it and '
               'exponentiate. The visible numerators are [1].',
               'The denominator is about 1. Divide each visible numerator by this same sum. For '
               'the first source, 1 / 1 gives 1.',
               'Keep all 2 original slots. The shaded positions are hidden. Their scores cannot '
               'affect the denominator.'],
     'answer': 'Weights at position 1 are approximately [1, 0].',
     'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
              'stay identical.'},
 3: {'title': 'Reveal the second position',
     'question': 'Scores are [1, 9]. Apply a causal mask at position 2, then compute the weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{2}=\mathrm{softmax}(1,9)",
     'reading': 'Allow source j through destination 2, including 2 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 2 sources from one. Keep j ≤ 2. In Python, z[:2] returns exactly these '
               'scores, [1, 9].',
               'This is the final position. No source has index above 2. All scores are visible.',
               'Use the maximum of the visible scores, 9, for stability. Subtract it and '
               'exponentiate. The visible numerators are [0.000335463, 1].',
               'The denominator is about 1.00034. Divide each visible numerator by this same sum. '
               'For the first source, 0.000335463 / 1.00034 gives 0.00033535.',
               'Keep all 2 original slots. The row has no padding. Each visible score contributes '
               'a positive numerator.'],
     'answer': 'Weights at position 2 are approximately [0.00033535, 0.999665].',
     'check': 'With all positions visible, the weights must agree with unmasked softmax. They sum '
              'to one.'},
 4: {'title': 'Two identical visible scores',
     'question': 'Scores are [-3, -3, 20]. Apply a causal mask at position 2, then compute the '
                 'weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{2}=\mathrm{softmax}(-3,-3,-\infty)",
     'reading': 'Allow source j through destination 2, including 2 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 3 sources from one. Keep j ≤ 2. In Python, z[:2] returns exactly these '
               'scores, [-3, -3].',
               'At source 3, 3 > 2. Replace 20 with negative infinity. Every later source also '
               'receives zero weight.',
               'Use the maximum of the visible scores, -3, for stability. Subtract it and '
               'exponentiate. The visible numerators are [1, 1].',
               'The denominator is about 2. Divide each visible numerator by this same sum. For '
               'the first source, 1 / 2 gives 0.5.',
               'Keep all 3 original slots. The shaded positions are hidden. Their scores cannot '
               'affect the denominator.'],
     'answer': 'Weights at position 2 are approximately [0.5, 0.5, 0].',
     'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
              'stay identical.'},
 5: {'title': 'At the last position',
     'question': 'Scores are [1, 2, 3]. Apply a causal mask at position 3, then compute the '
                 'weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{3}=\mathrm{softmax}(1,2,3)",
     'reading': 'Allow source j through destination 3, including 3 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 3 sources from one. Keep j ≤ 3. In Python, z[:3] returns exactly these '
               'scores, [1, 2, 3].',
               'This is the final position. No source has index above 3. All scores are visible.',
               'Use the maximum of the visible scores, 3, for stability. Subtract it and '
               'exponentiate. The visible numerators are [0.135335, 0.367879, 1].',
               'The denominator is about 1.50321. Divide each visible numerator by this same sum. '
               'For the first source, 0.135335 / 1.50321 gives 0.0900306.',
               'Keep all 3 original slots. The row has no padding. Each visible score contributes '
               'a positive numerator.'],
     'answer': 'Weights at position 3 are approximately [0.0900306, 0.244728, 0.665241].',
     'check': 'With all positions visible, the weights must agree with unmasked softmax. They sum '
              'to one.'},
 6: {'title': 'A uniform prefix',
     'question': 'Scores are [0, 0, 0, 0]. Apply a causal mask at position 2, then compute the '
                 'weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{2}=\mathrm{softmax}(0,0,-\infty,-\infty)",
     'reading': 'Allow source j through destination 2, including 2 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 4 sources from one. Keep j ≤ 2. In Python, z[:2] returns exactly these '
               'scores, [0, 0].',
               'At source 3, 3 > 2. Replace 0 with negative infinity. Every later source also '
               'receives zero weight.',
               'Use the maximum of the visible scores, 0, for stability. Subtract it and '
               'exponentiate. The visible numerators are [1, 1].',
               'The denominator is about 2. Divide each visible numerator by this same sum. For '
               'the first source, 1 / 2 gives 0.5.',
               'Keep all 4 original slots. The shaded positions are hidden. Their scores cannot '
               'affect the denominator.'],
     'answer': 'Weights at position 2 are approximately [0.5, 0.5, 0, 0].',
     'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
              'stay identical.'},
 7: {'title': 'A negative visible row',
     'question': 'Scores are [-2, -3, -4, 0]. Apply a causal mask at position 3, then compute the '
                 'weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{3}=\mathrm{softmax}(-2,-3,-4,-\infty)",
     'reading': 'Allow source j through destination 3, including 3 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 4 sources from one. Keep j ≤ 3. In Python, z[:3] returns exactly these '
               'scores, [-2, -3, -4].',
               'At source 4, 4 > 3. Replace 0 with negative infinity. Every later source also '
               'receives zero weight.',
               'Use the maximum of the visible scores, -2, for stability. Subtract it and '
               'exponentiate. The visible numerators are [1, 0.367879, 0.135335].',
               'The denominator is about 1.50321. Divide each visible numerator by this same sum. '
               'For the first source, 1 / 1.50321 gives 0.665241.',
               'Keep all 4 original slots. The shaded positions are hidden. Their scores cannot '
               'affect the denominator.'],
     'answer': 'Weights at position 3 are approximately [0.665241, 0.244728, 0.0900306, 0].',
     'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
              'stay identical.'},
 8: {'title': 'One visible entry',
     'question': 'Scores are [0, 7, -1, 2]. Apply a causal mask at position 1, then compute the '
                 'weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{1}=\mathrm{softmax}(0,-\infty,-\infty,-\infty)",
     'reading': 'Allow source j through destination 1, including 1 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 4 sources from one. Keep j ≤ 1. In Python, z[:1] returns exactly these '
               'scores, [0].',
               'At source 2, 2 > 1. Replace 7 with negative infinity. Every later source also '
               'receives zero weight.',
               'Use the maximum of the visible scores, 0, for stability. Subtract it and '
               'exponentiate. The visible numerators are [1].',
               'The denominator is about 1. Divide each visible numerator by this same sum. For '
               'the first source, 1 / 1 gives 1.',
               'Keep all 4 original slots. The shaded positions are hidden. Their scores cannot '
               'affect the denominator.'],
     'answer': 'Weights at position 1 are approximately [1, 0, 0, 0].',
     'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
              'stay identical.'},
 9: {'title': 'Tied visible leaders',
     'question': 'Scores are [2, 1, 2, 4]. Apply a causal mask at position 3, then compute the '
                 'weights.',
     'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
     'substitution': r"\mathbf{a}_{3}=\mathrm{softmax}(2,1,2,-\infty)",
     'reading': 'Allow source j through destination 3, including 3 itself. Hide any source with a '
                'larger index.',
     'steps': ['Number the 4 sources from one. Keep j ≤ 3. In Python, z[:3] returns exactly these '
               'scores, [2, 1, 2].',
               'At source 4, 4 > 3. Replace 4 with negative infinity. Every later source also '
               'receives zero weight.',
               'Use the maximum of the visible scores, 2, for stability. Subtract it and '
               'exponentiate. The visible numerators are [1, 0.367879, 1].',
               'The denominator is about 2.36788. Divide each visible numerator by this same sum. '
               'For the first source, 1 / 2.36788 gives 0.422319.',
               'Keep all 4 original slots. The shaded positions are hidden. Their scores cannot '
               'affect the denominator.'],
     'answer': 'Weights at position 3 are approximately [0.422319, 0.155362, 0.422319, 0].',
     'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
              'stay identical.'},
 10: {'title': 'Four visible positions',
      'question': 'Scores are [3, 2, 1, 0, -1]. Apply a causal mask at position 4, then compute '
                  'the weights.',
      'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
      'substitution': r"\mathbf{a}_{4}=\mathrm{softmax}(3,2,1,0,-\infty)",
      'reading': 'Allow source j through destination 4, including 4 itself. Hide any source with a '
                 'larger index.',
      'steps': ['Number the 5 sources from one. Keep j ≤ 4. In Python, z[:4] returns exactly these '
                'scores, [3, 2, 1, 0].',
                'At source 5, 5 > 4. Replace -1 with negative infinity. Every later source also '
                'receives zero weight.',
                'Use the maximum of the visible scores, 3, for stability. Subtract it and '
                'exponentiate. The visible numerators are [1, 0.367879, 0.135335, 0.0497871].',
                'The denominator is about 1.553. Divide each visible numerator by this same sum. '
                'For the first source, 1 / 1.553 gives 0.643914.',
                'Keep all 5 original slots. The shaded positions are hidden. Their scores cannot '
                'affect the denominator.'],
      'answer': 'Weights at position 4 are approximately [0.643914, 0.236883, 0.0871443, '
                '0.0320586, 0].',
      'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
               'stay identical.'},
 11: {'title': 'Streaming captions',
      'question': 'At word 2, a captioning system uses only the transcript available through this '
                  'word. Scores are [1, 2, 9]. Apply a causal mask at position 2, then compute the '
                  'weights.',
      'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
      'substitution': r"\mathbf{a}_{2}=\mathrm{softmax}(1,2,-\infty)",
      'reading': 'Allow source j through destination 2, including 2 itself. Hide any source with a '
                 'larger index.',
      'steps': ['Number the 3 sources from one. Keep j ≤ 2. In Python, z[:2] returns exactly these '
                'scores, [1, 2].',
                'At source 3, 3 > 2. Replace 9 with negative infinity. Every later source also '
                'receives zero weight.',
                'Use the maximum of the visible scores, 2, for stability. Subtract it and '
                'exponentiate. The visible numerators are [0.367879, 1].',
                'The denominator is about 1.36788. Divide each visible numerator by this same sum. '
                'For the first source, 0.367879 / 1.36788 gives 0.268941.',
                'Keep all 3 original slots. The shaded positions are hidden. Their scores cannot '
                'affect the denominator.'],
      'answer': 'Weights at word 2 are approximately [0.268941, 0.731059, 0].',
      'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
               'stay identical.'},
 12: {'title': 'Sensor history',
      'question': 'A forecast model predicts reading 4 after reading 3 arrives. Include the latest '
                  'observed sample. Scores are [-1, 0, 1, 8]. Apply a causal mask at position 3, '
                  'then compute the weights.',
      'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
      'substitution': r"\mathbf{a}_{3}=\mathrm{softmax}(-1,0,1,-\infty)",
      'reading': 'Allow source j through destination 3, including 3 itself. Hide any source with a '
                 'larger index.',
      'steps': ['Number the 4 sources from one. Keep j ≤ 3. In Python, z[:3] returns exactly these '
                'scores, [-1, 0, 1].',
                'At source 4, 4 > 3. Replace 8 with negative infinity. Every later source also '
                'receives zero weight.',
                'Use the maximum of the visible scores, 1, for stability. Subtract it and '
                'exponentiate. The visible numerators are [0.135335, 0.367879, 1].',
                'The denominator is about 1.50321. Divide each visible numerator by this same sum. '
                'For the first source, 0.135335 / 1.50321 gives 0.0900306.',
                'Keep all 4 original slots. The shaded positions are hidden. Their scores cannot '
                'affect the denominator.'],
      'answer': 'Weights at reading 3 are approximately [0.0900306, 0.244728, 0.665241, 0].',
      'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
               'stay identical.'},
 13: {'title': 'First action in a replay',
      'question': 'Replay a four-action sequence. At action 1, hide all later actions. Scores are '
                  '[4, 9, 2, 3]. Apply a causal mask at position 1, then compute the weights.',
      'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
      'substitution': r"\mathbf{a}_{1}=\mathrm{softmax}(4,-\infty,-\infty,-\infty)",
      'reading': 'Allow source j through destination 1, including 1 itself. Hide any source with a '
                 'larger index.',
      'steps': ['Number the 4 sources from one. Keep j ≤ 1. In Python, z[:1] returns exactly these '
                'scores, [4].',
                'At source 2, 2 > 1. Replace 9 with negative infinity. Every later source also '
                'receives zero weight.',
                'Use the maximum of the visible scores, 4, for stability. Subtract it and '
                'exponentiate. The visible numerators are [1].',
                'The denominator is about 1. Divide each visible numerator by this same sum. For '
                'the first source, 1 / 1 gives 1.',
                'Keep all 4 original slots. The shaded positions are hidden. Their scores cannot '
                'affect the denominator.'],
      'answer': 'Weights at action 1 are approximately [1, 0, 0, 0].',
      'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
               'stay identical.'},
 14: {'title': 'Live request history',
      'question': 'At request 3, build a representation for predicting the next request. Scores '
                  'are [0, 1, 0, 7, 4]. Apply a causal mask at position 3, then compute the '
                  'weights.',
      'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
      'substitution': r"\mathbf{a}_{3}=\mathrm{softmax}(0,1,0,-\infty,-\infty)",
      'reading': 'Allow source j through destination 3, including 3 itself. Hide any source with a '
                 'larger index.',
      'steps': ['Number the 5 sources from one. Keep j ≤ 3. In Python, z[:3] returns exactly these '
                'scores, [0, 1, 0].',
                'At source 4, 4 > 3. Replace 7 with negative infinity. Every later source also '
                'receives zero weight.',
                'Use the maximum of the visible scores, 1, for stability. Subtract it and '
                'exponentiate. The visible numerators are [0.367879, 1, 0.367879].',
                'The denominator is about 1.73576. Divide each visible numerator by this same sum. '
                'For the first source, 0.367879 / 1.73576 gives 0.211942.',
                'Keep all 5 original slots. The shaded positions are hidden. Their scores cannot '
                'affect the denominator.'],
      'answer': 'Weights at request 3 are approximately [0.211942, 0.576117, 0.211942, 0, 0].',
      'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
               'stay identical.'},
 15: {'title': 'Notes entered in order',
      'question': 'Summarize the record through its second note. Later notes must remain hidden. '
                  'Scores are [3, 2, 3, 5]. Apply a causal mask at position 2, then compute the '
                  'weights.',
      'notation': r"\mathbf{a}_i=\mathrm{softmax}(\mathbf{s}_i+\mathbf{M}_i)",
      'substitution': r"\mathbf{a}_{2}=\mathrm{softmax}(3,2,-\infty,-\infty)",
      'reading': 'Allow source j through destination 2, including 2 itself. Hide any source with a '
                 'larger index.',
      'steps': ['Number the 4 sources from one. Keep j ≤ 2. In Python, z[:2] returns exactly these '
                'scores, [3, 2].',
                'At source 3, 3 > 2. Replace 3 with negative infinity. Every later source also '
                'receives zero weight.',
                'Use the maximum of the visible scores, 3, for stability. Subtract it and '
                'exponentiate. The visible numerators are [1, 0.367879].',
                'The denominator is about 1.36788. Divide each visible numerator by this same sum. '
                'For the first source, 1 / 1.36788 gives 0.731059.',
                'Keep all 4 original slots. The shaded positions are hidden. Their scores cannot '
                'affect the denominator.'],
      'answer': 'Weights at note 2 are approximately [0.731059, 0.268941, 0, 0].',
      'check': 'Replace every hidden score by 10,000. The prefix stays identical, so all weights '
               'stay identical.'}}

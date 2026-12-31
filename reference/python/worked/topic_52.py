"""52   Scatter plots and residuals

General notation
We say “E sub i equals the observed y sub i minus y hat sub i.”

This example
We say “The second residual equals 3 minus the product of 2 and 1, which equals 1.”

OpenStax, Algebra and Trigonometry 2e, §4.3  Fitting linear models to data
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-3-fitting-linear-models-to-data"

CARD_NOTATION = (
    r"e_i=y_i-\widehat{y}_i",
    r"e_2=3-2\cdot 1=1",
)


# %% 52.01  An exact line
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{3}=2-[1\cdot 2+0]=0
# We say “Error number 3 equals 2 minus the quantity (1 times 2 plus 0). The residual equals
# 0.”
def example_01():
    """Pair x = [0, 1, 2, 3] with y = [0, 1, 2, 3]. Compare point 3 with y = x."""
    xs, ys = [0, 1, 2, 3], [0, 1, 2, 3]
    m, b, k = 1, 0, 2
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.02  Point above the line
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{2}=3-[2\cdot 1+0]=1
# We say “Error number 2 equals 3 minus the quantity (2 times 1 plus 0). The residual equals
# 1.”
def example_02():
    """Pair x = [0, 1, 2, 3] with y = [0, 3, 4, 6]. Compare point 2 with y = 2x."""
    xs, ys = [0, 1, 2, 3], [0, 3, 4, 6]
    m, b, k = 2, 0, 1
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.03  Point below the line
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{3}=2-[(-1)\cdot 2+5]=-1
# We say “Error number 3 equals 2 minus the quantity (negative 1 times 2 plus 5). The
# residual equals negative 1.”
def example_03():
    """Pair x = [0, 1, 2, 3] with y = [5, 4, 2, 2]. Compare point 3 with y = −x + 5."""
    xs, ys = [0, 1, 2, 3], [5, 4, 2, 2]
    m, b, k = -1, 5, 2
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.04  A curved pattern
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{3}=0-[0\cdot 0+2]=-2
# We say “Error number 3 equals 0 minus the quantity (0 times 0 plus 2). The residual equals
# negative 2.”
def example_04():
    """Pair x = [-2, -1, 0, 1, 2] with y = [4, 1, 0, 1, 4]. Compare point 3 with y = 2."""
    xs, ys = [-2, -1, 0, 1, 2], [4, 1, 0, 1, 4]
    m, b, k = 0, 2, 2
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.05  A large isolated error
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{4}=9-[1\cdot 3+1]=5
# We say “Error number 4 equals 9 minus the quantity (1 times 3 plus 1). The residual equals
# 5.”
def example_05():
    """Pair x = [0, 1, 2, 3, 4] with y = [1, 2, 3, 9, 5]. Compare point 4 with y = x + 1."""
    xs, ys = [0, 1, 2, 3, 4], [1, 2, 3, 9, 5]
    m, b, k = 1, 1, 3
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.06  Repeated inputs
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{2}=4-[2\cdot 1+0]=2
# We say “Error number 2 equals 4 minus the quantity (2 times 1 plus 0). The residual equals
# 2.”
def example_06():
    """Pair x = [1, 1, 2, 2] with y = [2, 4, 4, 6]. Compare point 2 with y = 2x."""
    xs, ys = [1, 1, 2, 2], [2, 4, 4, 6]
    m, b, k = 2, 0, 1
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.07  A horizontal model
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{4}=2-[0\cdot 3+3]=-1
# We say “Error number 4 equals 2 minus the quantity (0 times 3 plus 3). The residual equals
# negative 1.”
def example_07():
    """Pair x = [0, 1, 2, 3] with y = [3, 4, 3, 2]. Compare point 4 with y = 3."""
    xs, ys = [0, 1, 2, 3], [3, 4, 3, 2]
    m, b, k = 0, 3, 3
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.08  Uneven sampling
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{2}=3-[0.5\cdot 1+2]=0.5
# We say “Error number 2 equals 3 minus the quantity (0.5 times 1 plus 2). The residual
# equals 0.5.”
def example_08():
    """Pair x = [0, 1, 3, 6] with y = [2, 3, 4, 5]. Compare point 2 with y = 0.5x + 2."""
    xs, ys = [0, 1, 3, 6], [2, 3, 4, 5]
    m, b, k = 0.5, 2, 1
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.09  Negative coordinates
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{2}=-1-[2\cdot (-1)+0]=1
# We say “Error number 2 equals negative 1 minus the quantity (2 times negative 1 plus 0).
# The residual equals 1.”
def example_09():
    """Pair x = [-2, -1, 0, 1] with y = [-4, -1, 0, 2]. Compare point 2 with y = 2x."""
    xs, ys = [-2, -1, 0, 1], [-4, -1, 0, 2]
    m, b, k = 2, 0, 1
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.10  A widening gap
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{5}=16-[3\cdot 4+0]=4
# We say “Error number 5 equals 16 minus the quantity (3 times 4 plus 0). The residual
# equals 4.”
def example_10():
    """Pair x = [0, 1, 2, 3, 4] with y = [1, 2, 4, 8, 16]. Compare point 5 with y = 3x."""
    xs, ys = [0, 1, 2, 3, 4], [1, 2, 4, 8, 16]
    m, b, k = 3, 0, 4
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.11  File size and latency
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{3}=35-[10\cdot 3+2]=3
# We say “Error number 3 equals 35 minus the quantity (10 times 3 plus 2). The residual
# equals 3.”
def example_11():
    """Predict latency in ms from file size in MB. Pair x = [1, 2, 3, 4] with y = [12, 21, 35, 42]. Compare point 3 with y = 10x + 2."""
    xs, ys = [1, 2, 3, 4], [12, 21, 35, 42]
    m, b, k = 10, 2, 2
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.12  Temperature measurements
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{2}=17-[(-2)\cdot 1+20]=-1
# We say “Error number 2 equals 17 minus the quantity (negative 2 times 1 plus 20). The
# residual equals negative 1.”
def example_12():
    """Compare room temperatures in °C with a cooling model in hours. Pair x = [0, 1, 2, 3] with y = [20, 17, 16, 13]. Compare point 2 with y = -2x + 20."""
    xs, ys = [0, 1, 2, 3], [20, 17, 16, 13]
    m, b, k = -2, 20, 1
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.13  Print timing
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{4}=39-[5\cdot 5+13]=1
# We say “Error number 4 equals 39 minus the quantity (5 times 5 plus 13). The residual
# equals 1.”
def example_13():
    """Predict seconds from page count. Pair x = [1, 2, 4, 5] with y = [18, 23, 33, 39]. Compare point 4 with y = 5x + 13."""
    xs, ys = [1, 2, 4, 5], [18, 23, 33, 39]
    m, b, k = 5, 13, 3
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.14  Walking distance
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{3}=14-[5\cdot 3+0]=-1
# We say “Error number 3 equals 14 minus the quantity (5 times 3 plus 0). The residual
# equals negative 1.”
def example_14():
    """Use minutes and meters to compare pace. Pair x = [1, 2, 3, 4] with y = [5, 10, 14, 20]. Compare point 3 with y = 5x."""
    xs, ys = [1, 2, 3, 4], [5, 10, 14, 20]
    m, b, k = 5, 0, 2
    result = ys[k] - (m*xs[k] + b)
    return result


# %% 52.15  Job runtime
# General notation  e_i=y_i-(mx_i+b)
# We say “Error e sub i equals observed y sub i minus the predicted value, m times x sub i
# plus b.”
# This example      e_{3}=13-[3\cdot 2+9]=-2
# We say “Error number 3 equals 13 minus the quantity (3 times 2 plus 9). The residual
# equals negative 2.”
def example_15():
    """Predict job runtime in seconds from the number of jobs. Pair x = [0, 1, 2, 3] with y = [9, 12, 13, 18]. Compare point 3 with y = 3x + 9."""
    xs, ys = [0, 1, 2, 3], [9, 12, 13, 18]
    m, b, k = 3, 9, 2
    result = ys[k] - (m*xs[k] + b)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'An exact line',
     'question': 'Pair x = [0, 1, 2, 3] with y = [0, 1, 2, 3]. Compare point 3 with y = x.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{3}=2-[1\cdot 2+0]=0",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 3 has Python index 2. Its '
               'coordinates are (2, 2).',
               'Hold x at 2. The line predicts 1 × 2 + 0 = 2. Compare heights along this vertical '
               'line.',
               'Subtract in observation-first order. 2 − 2 = 0. All residuals vanish on this '
               'sample. A new point could still deviate.'],
     'answer': 'The signed residual is 0. Its absolute size is 0.',
     'check': 'Add the residual to the prediction. 2 + 0 gives the original reading 2. This checks '
              'one point only.'},
 2: {'title': 'Point above the line',
     'question': 'Pair x = [0, 1, 2, 3] with y = [0, 3, 4, 6]. Compare point 2 with y = 2x.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{2}=3-[2\cdot 1+0]=1",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 2 has Python index 1. Its '
               'coordinates are (1, 3).',
               'Hold x at 1. The line predicts 2 × 1 + 0 = 2. Compare heights along this vertical '
               'line.',
               'Subtract in observation-first order. 3 − 2 = 1. The point is above the dashed '
               'line, so the prediction is too small.'],
     'answer': 'The signed residual is 1. Its absolute size is 1.',
     'check': 'Add the residual to the prediction. 2 + 1 gives the original reading 3. This checks '
              'one point only.'},
 3: {'title': 'Point below the line',
     'question': 'Pair x = [0, 1, 2, 3] with y = [5, 4, 2, 2]. Compare point 3 with y = −x + 5.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{3}=2-[(-1)\cdot 2+5]=-1",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 3 has Python index 2. Its '
               'coordinates are (2, 2).',
               'Hold x at 2. The line predicts -1 × 2 + 5 = 3. Compare heights along this vertical '
               'line.',
               'Subtract in observation-first order. 2 − 3 = -1. The point lies below the line. '
               'The model predicted too much.'],
     'answer': 'The signed residual is -1. Its absolute size is 1.',
     'check': 'Add the residual to the prediction. 3 + (-1) gives the original reading 2. This '
              'checks one point only.'},
 4: {'title': 'A curved pattern',
     'question': 'Pair x = [-2, -1, 0, 1, 2] with y = [4, 1, 0, 1, 4]. Compare point 3 with y = 2.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{3}=0-[0\cdot 0+2]=-2",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 3 has Python index 2. Its '
               'coordinates are (0, 0).',
               'Hold x at 0. The line predicts 0 × 0 + 2 = 2. Compare heights along this vertical '
               'line.',
               'Subtract in observation-first order. 0 − 2 = -2. Both ends are high and the middle '
               'is low. A flat model misses that pattern.'],
     'answer': 'The signed residual is -2. Its absolute size is 2.',
     'check': 'Add the residual to the prediction. 2 + (-2) gives the original reading 0. This '
              'checks one point only.'},
 5: {'title': 'A large isolated error',
     'question': 'Pair x = [0, 1, 2, 3, 4] with y = [1, 2, 3, 9, 5]. Compare point 4 with y = x + '
                 '1.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{4}=9-[1\cdot 3+1]=5",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 4 has Python index 3. Its '
               'coordinates are (3, 9).',
               'Hold x at 3. The line predicts 1 × 3 + 1 = 4. Compare heights along this vertical '
               'line.',
               'Subtract in observation-first order. 9 − 4 = 5. Inspect this large gap before '
               'deciding whether to exclude any data.'],
     'answer': 'The signed residual is 5. Its absolute size is 5.',
     'check': 'Add the residual to the prediction. 4 + 5 gives the original reading 9. This checks '
              'one point only.'},
 6: {'title': 'Repeated inputs',
     'question': 'Pair x = [1, 1, 2, 2] with y = [2, 4, 4, 6]. Compare point 2 with y = 2x.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{2}=4-[2\cdot 1+0]=2",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 2 has Python index 1. Its '
               'coordinates are (1, 4).',
               'Hold x at 1. The line predicts 2 × 1 + 0 = 2. Compare heights along this vertical '
               'line.',
               'Subtract in observation-first order. 4 − 2 = 2. Two measurements at x = 1 differ. '
               'Keep both observations visible.'],
     'answer': 'The signed residual is 2. Its absolute size is 2.',
     'check': 'Add the residual to the prediction. 2 + 2 gives the original reading 4. This checks '
              'one point only.'},
 7: {'title': 'A horizontal model',
     'question': 'Pair x = [0, 1, 2, 3] with y = [3, 4, 3, 2]. Compare point 4 with y = 3.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{4}=2-[0\cdot 3+3]=-1",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 4 has Python index 3. Its '
               'coordinates are (3, 2).',
               'Hold x at 3. The line predicts 0 × 3 + 3 = 3. Compare heights along this vertical '
               'line.',
               'Subtract in observation-first order. 2 − 3 = -1. A constant reference makes '
               'departures from level 3 easy to see.'],
     'answer': 'The signed residual is -1. Its absolute size is 1.',
     'check': 'Add the residual to the prediction. 3 + (-1) gives the original reading 2. This '
              'checks one point only.'},
 8: {'title': 'Uneven sampling',
     'question': 'Pair x = [0, 1, 3, 6] with y = [2, 3, 4, 5]. Compare point 2 with y = 0.5x + 2.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{2}=3-[0.5\cdot 1+2]=0.5",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 2 has Python index 1. Its '
               'coordinates are (1, 3).',
               'Hold x at 1. The line predicts 0.5 × 1 + 2 = 2.5. Compare heights along this '
               'vertical line.',
               'Subtract in observation-first order. 3 − 2.5 = 0.5. Uneven x spacing must stay '
               'visible. Equal spacing would distort the slope.'],
     'answer': 'The signed residual is 0.5. Its absolute size is 0.5.',
     'check': 'Add the residual to the prediction. 2.5 + 0.5 gives the original reading 3. This '
              'checks one point only.'},
 9: {'title': 'Negative coordinates',
     'question': 'Pair x = [-2, -1, 0, 1] with y = [-4, -1, 0, 2]. Compare point 2 with y = 2x.',
     'notation': r"e_i=y_i-(mx_i+b)",
     'substitution': r"e_{2}=-1-[2\cdot (-1)+0]=1",
     'reading': 'A residual is the observed height minus the predicted height at the same input.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y in '
               'the same position. Draw separate dots. Lines between observations could suggest '
               'unmeasured behavior.',
               'Draw the supplied dashed reference line. Sample point 2 has Python index 1. Its '
               'coordinates are (-1, -1).',
               'Hold x at -1. The line predicts 2 × (-1) + 0 = -2. Compare heights along this '
               'vertical line.',
               'Subtract in observation-first order. -1 − (-2) = 1. Subtract the entire negative '
               'prediction, including its sign.'],
     'answer': 'The signed residual is 1. Its absolute size is 1.',
     'check': 'Add the residual to the prediction. -2 + 1 gives the original reading -1. This '
              'checks one point only.'},
 10: {'title': 'A widening gap',
      'question': 'Pair x = [0, 1, 2, 3, 4] with y = [1, 2, 4, 8, 16]. Compare point 5 with y = '
                  '3x.',
      'notation': r"e_i=y_i-(mx_i+b)",
      'substitution': r"e_{5}=16-[3\cdot 4+0]=4",
      'reading': 'A residual is the observed height minus the predicted height at the same input.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Pair each x with the y '
                'in the same position. Draw separate dots. Lines between observations could '
                'suggest unmeasured behavior.',
                'Draw the supplied dashed reference line. Sample point 5 has Python index 4. Its '
                'coordinates are (4, 16).',
                'Hold x at 4. The line predicts 3 × 4 + 0 = 12. Compare heights along this '
                'vertical line.',
                'Subtract in observation-first order. 16 − 12 = 4. The last two residuals differ '
                'in sign. A short sample cannot establish future growth.'],
      'answer': 'The signed residual is 4. Its absolute size is 4.',
      'check': 'Add the residual to the prediction. 12 + 4 gives the original reading 16. This '
               'checks one point only.'},
 11: {'title': 'File size and latency',
      'question': 'Predict latency in ms from file size in MB. Pair x = [1, 2, 3, 4] with y = [12, '
                  '21, 35, 42]. Compare point 3 with y = 10x + 2.',
      'notation': r"e_i=y_i-(mx_i+b)",
      'substitution': r"e_{3}=35-[10\cdot 3+2]=3",
      'reading': 'A residual is the observed height minus the predicted height at the same input.',
      'steps': ['Put size (MB) on the horizontal axis and latency (ms) on the vertical axis. Pair '
                'each x with the y in the same position. Draw separate dots. Lines between '
                'observations could suggest unmeasured behavior.',
                'Draw the supplied dashed reference line. Sample point 3 has Python index 2. Its '
                'coordinates are (3, 35).',
                'Hold x at 3. The line predicts 10 × 3 + 2 = 32. Compare heights along this '
                'vertical line.',
                'Subtract in observation-first order. 35 − 32 = 3. A positive error means more '
                'delay than the model predicted.'],
      'answer': 'The signed residual is 3 ms. Its absolute size is 3.',
      'check': 'Add the residual to the prediction. 32 + 3 gives the original reading 35. This '
               'checks one point only.'},
 12: {'title': 'Temperature measurements',
      'question': 'Compare room temperatures in °C with a cooling model in hours. Pair x = [0, 1, '
                  '2, 3] with y = [20, 17, 16, 13]. Compare point 2 with y = -2x + 20.',
      'notation': r"e_i=y_i-(mx_i+b)",
      'substitution': r"e_{2}=17-[(-2)\cdot 1+20]=-1",
      'reading': 'A residual is the observed height minus the predicted height at the same input.',
      'steps': ['Put time (h) on the horizontal axis and temp. (°C) on the vertical axis. Pair '
                'each x with the y in the same position. Draw separate dots. Lines between '
                'observations could suggest unmeasured behavior.',
                'Draw the supplied dashed reference line. Sample point 2 has Python index 1. Its '
                'coordinates are (1, 17).',
                'Hold x at 1. The line predicts -2 × 1 + 20 = 18. Compare heights along this '
                'vertical line.',
                'Subtract in observation-first order. 17 − 18 = -1. The actual room was cooler '
                'than the model predicted.'],
      'answer': 'The signed residual is -1 °C. Its absolute size is 1.',
      'check': 'Add the residual to the prediction. 18 + (-1) gives the original reading 17. This '
               'checks one point only.'},
 13: {'title': 'Print timing',
      'question': 'Predict seconds from page count. Pair x = [1, 2, 4, 5] with y = [18, 23, 33, '
                  '39]. Compare point 4 with y = 5x + 13.',
      'notation': r"e_i=y_i-(mx_i+b)",
      'substitution': r"e_{4}=39-[5\cdot 5+13]=1",
      'reading': 'A residual is the observed height minus the predicted height at the same input.',
      'steps': ['Put pages on the horizontal axis and time (s) on the vertical axis. Pair each x '
                'with the y in the same position. Draw separate dots. Lines between observations '
                'could suggest unmeasured behavior.',
                'Draw the supplied dashed reference line. Sample point 4 has Python index 3. Its '
                'coordinates are (5, 39).',
                'Hold x at 5. The line predicts 5 × 5 + 13 = 38. Compare heights along this '
                'vertical line.',
                'Subtract in observation-first order. 39 − 38 = 1. This job took longer than the '
                'reference time.'],
      'answer': 'The signed residual is 1 s. Its absolute size is 1.',
      'check': 'Add the residual to the prediction. 38 + 1 gives the original reading 39. This '
               'checks one point only.'},
 14: {'title': 'Walking distance',
      'question': 'Use minutes and meters to compare pace. Pair x = [1, 2, 3, 4] with y = [5, 10, '
                  '14, 20]. Compare point 3 with y = 5x.',
      'notation': r"e_i=y_i-(mx_i+b)",
      'substitution': r"e_{3}=14-[5\cdot 3+0]=-1",
      'reading': 'A residual is the observed height minus the predicted height at the same input.',
      'steps': ['Put time (min) on the horizontal axis and distance (m) on the vertical axis. Pair '
                'each x with the y in the same position. Draw separate dots. Lines between '
                'observations could suggest unmeasured behavior.',
                'Draw the supplied dashed reference line. Sample point 3 has Python index 2. Its '
                'coordinates are (3, 14).',
                'Hold x at 3. The line predicts 5 × 3 + 0 = 15. Compare heights along this '
                'vertical line.',
                'Subtract in observation-first order. 14 − 15 = -1. The walker covered less '
                'distance than the reference pace predicts.'],
      'answer': 'The signed residual is -1 m. Its absolute size is 1.',
      'check': 'Add the residual to the prediction. 15 + (-1) gives the original reading 14. This '
               'checks one point only.'},
 15: {'title': 'Job runtime',
      'question': 'Predict job runtime in seconds from the number of jobs. Pair x = [0, 1, 2, 3] '
                  'with y = [9, 12, 13, 18]. Compare point 3 with y = 3x + 9.',
      'notation': r"e_i=y_i-(mx_i+b)",
      'substitution': r"e_{3}=13-[3\cdot 2+9]=-2",
      'reading': 'A residual is the observed height minus the predicted height at the same input.',
      'steps': ['Put jobs on the horizontal axis and runtime (s) on the vertical axis. Pair each x '
                'with the y in the same position. Draw separate dots. Lines between observations '
                'could suggest unmeasured behavior.',
                'Draw the supplied dashed reference line. Sample point 3 has Python index 2. Its '
                'coordinates are (2, 13).',
                'Hold x at 2. The line predicts 3 × 2 + 9 = 15. Compare heights along this '
                'vertical line.',
                'Subtract in observation-first order. 13 − 15 = -2. The observed runtime is below '
                'the model estimate.'],
      'answer': 'The signed residual is -2 s. Its absolute size is 2.',
      'check': 'Add the residual to the prediction. 15 + (-2) gives the original reading 13. This '
               'checks one point only.'}}

"""34   Gradient descent

General notation
We say “The new weight vector w sub t plus one equals w sub t minus eta times the gradient of L evaluated at w sub t.”

This example
We say “Subtract 0.25 times (4, 2) from (2, 1). The new point is (1, 0.5).”

Goodfellow, Bengio & Courville, Deep Learning, §4.3
"""

SOURCE = "https://www.deeplearningbook.org/contents/numerical.html"

CARD_NOTATION = (
    r"\mathbf{w}_{t+1}=\mathbf{w}_t-\eta\,\nabla L(\mathbf{w}_t)",
    r"(2,1)-0.25(4,2)=(1,0.5)",
)


# %% 34.01  Start above zero
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=4-0.1\cdot 2\cdot 1(4-0)=3.2
# We say “The next weight equals 4 minus 0.1 times 2 times 1 times the difference (4 minus
# 0). The new weight equals 3.2.”
def example_01():
    """Take one step on L(w) = 1(w − 0)² from w = 4, with learning rate 0.1."""
    a, target, w, eta = 1, 0, 4, 0.1
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.02  Start below zero
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=-4-0.1\cdot 2\cdot 1(-4-0)=-3.2
# We say “The next weight equals negative 4 minus 0.1 times 2 times 1 times the difference
# (negative 4 minus 0). The new weight equals negative 3.2.”
def example_02():
    """Take one step on L(w) = 1(w − 0)² from w = -4, with learning rate 0.1."""
    a, target, w, eta = 1, 0, -4, 0.1
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.03  Land on the minimum
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=3-0.5\cdot 2\cdot 1(3-0)=0
# We say “The next weight equals 3 minus 0.5 times 2 times 1 times the difference (3 minus
# 0). The new weight equals 0.”
def example_03():
    """Take one step on L(w) = 1(w − 0)² from w = 3, with learning rate 0.5."""
    a, target, w, eta = 1, 0, 3, 0.5
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.04  Cross the minimum
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=2-0.75\cdot 2\cdot 1(2-0)=-1
# We say “The next weight equals 2 minus 0.75 times 2 times 1 times the difference (2 minus
# 0). The new weight equals negative 1.”
def example_04():
    """Take one step on L(w) = 1(w − 0)² from w = 2, with learning rate 0.75."""
    a, target, w, eta = 1, 0, 2, 0.75
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.05  An equal-loss step
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=2-1\cdot 2\cdot 1(2-0)=-2
# We say “The next weight equals 2 minus 1 times 2 times 1 times the difference (2 minus 0).
# The new weight equals negative 2.”
def example_05():
    """Take one step on L(w) = 1(w − 0)² from w = 2, with learning rate 1."""
    a, target, w, eta = 1, 0, 2, 1
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.06  A step too large
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=2-1.25\cdot 2\cdot 1(2-0)=-3
# We say “The next weight equals 2 minus 1.25 times 2 times 1 times the difference (2 minus
# 0). The new weight equals negative 3.”
def example_06():
    """Take one step on L(w) = 1(w − 0)² from w = 2, with learning rate 1.25."""
    a, target, w, eta = 1, 0, 2, 1.25
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.07  Zero learning rate
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=3-0\cdot 2\cdot 2(3-1)=3
# We say “The next weight equals 3 minus 0 times 2 times 2 times the difference (3 minus 1).
# The new weight equals 3.”
def example_07():
    """Take one step on L(w) = 2(w − 1)² from w = 3, with learning rate 0."""
    a, target, w, eta = 2, 1, 3, 0
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.08  Start at the minimum
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=3-0.2\cdot 2\cdot 1(3-3)=3
# We say “The next weight equals 3 minus 0.2 times 2 times 1 times the difference (3 minus
# 3). The new weight equals 3.”
def example_08():
    """Take one step on L(w) = 1(w − 3)² from w = 3, with learning rate 0.2."""
    a, target, w, eta = 1, 3, 3, 0.2
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.09  A shallow bowl
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=-2-0.3\cdot 2\cdot 0.5(-2-2)=-0.8
# We say “The next weight equals negative 2 minus 0.3 times 2 times 0.5 times the difference
# (negative 2 minus 2). The new weight equals negative 0.8.”
def example_09():
    """Take one step on L(w) = 0.5(w − 2)² from w = -2, with learning rate 0.3."""
    a, target, w, eta = 0.5, 2, -2, 0.3
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.10  A steeper bowl
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=1-0.1\cdot 2\cdot 3(1-(-1))=-0.2
# We say “The next weight equals 1 minus 0.1 times 2 times 3 times the difference (1 minus
# negative 1). The new weight equals negative 0.2.”
def example_10():
    """Take one step on L(w) = 3(w − (-1))² from w = 1, with learning rate 0.1."""
    a, target, w, eta = 3, -1, 1, 0.1
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.11  Sensor offset
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=4-0.25\cdot 2\cdot 1(4-10)=7
# We say “The next weight equals 4 minus 0.25 times 2 times 1 times the difference (4 minus
# 10). The new weight equals 7.”
def example_11():
    """A sensor correction w in units of signal should approach the reference 10. Take one step on L(w) = 1(w − 10)² from w = 4, with learning rate 0.25."""
    a, target, w, eta = 1, 10, 4, 0.25
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.12  Demand estimate
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=12-0.5\cdot 2\cdot 0.5(12-8)=10
# We say “The next weight equals 12 minus 0.5 times 2 times 0.5 times the difference (12
# minus 8). The new weight equals 10.”
def example_12():
    """A weekly forecast w is compared with 8 observed units. Take one step on L(w) = 0.5(w − 8)² from w = 12, with learning rate 0.5."""
    a, target, w, eta = 0.5, 8, 12, 0.5
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.13  Gain tuning
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=1-0.1\cdot 2\cdot 2(1-3)=1.8
# We say “The next weight equals 1 minus 0.1 times 2 times 2 times the difference (1 minus
# 3). The new weight equals 1.8.”
def example_13():
    """A test bench penalizes squared gain error with double weight. Target gain is 3. Take one step on L(w) = 2(w − 3)² from w = 1, with learning rate 0.1."""
    a, target, w, eta = 2, 3, 1, 0.1
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.14  Centering a cursor
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=5-0.2\cdot 2\cdot 1(5-0)=3
# We say “The next weight equals 5 minus 0.2 times 2 times 1 times the difference (5 minus
# 0). The new weight equals 3.”
def example_14():
    """The cursor is 5 pixels right of center. Penalize its squared offset from zero. Take one step on L(w) = 1(w − 0)² from w = 5, with learning rate 0.2."""
    a, target, w, eta = 1, 0, 5, 0.2
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# %% 34.15  Constant predictor
# General notation  L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)
# We say “The loss is a times the square of w minus b. Subtract eta times two a times the
# difference between w sub t and b from w sub t to get the next weight.”
# This example      w_{t+1}=10-0.3\cdot 2\cdot 1(10-7)=8.2
# We say “The next weight equals 10 minus 0.3 times 2 times 1 times the difference (10 minus
# 7). The new weight equals 8.2.”
def example_15():
    """A constant prediction w is fitted to a reference duration of 7 seconds. Take one step on L(w) = 1(w − 7)² from w = 10, with learning rate 0.3."""
    a, target, w, eta = 1, 7, 10, 0.3
    slope = 2*a*(w-target)
    result = w - eta*slope
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Start above zero',
     'question': 'Take one step on L(w) = 1(w − 0)² from w = 4, with learning rate 0.1.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=4-0.1\cdot 2\cdot 1(4-0)=3.2",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is 4 − 0 = 4. Square this and '
               'multiply by 1 to obtain starting loss 16.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 1 × 4 = 8.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 0.1 × '
               '8 = 0.8.',
               'Keep the sign when subtracting. 4 − 0.8 = 3.2. Recompute the loss at this new '
               'weight to obtain 10.24.',
               'The loss decreased. The update stayed on the same side of the minimum.'],
     'answer': 'The updated weight is 3.2.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.1 = 0.8. The new error '
              'is 3.2.'},
 2: {'title': 'Start below zero',
     'question': 'Take one step on L(w) = 1(w − 0)² from w = -4, with learning rate 0.1.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=-4-0.1\cdot 2\cdot 1(-4-0)=-3.2",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is -4 − 0 = -4. Square this and '
               'multiply by 1 to obtain starting loss 16.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 1 × (-4) = -8.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 0.1 × '
               '(-8) = -0.8.',
               'Keep the sign when subtracting. -4 − (-0.8) = -3.2. Recompute the loss at this new '
               'weight to obtain 10.24.',
               'The loss decreased. The update stayed on the same side of the minimum.'],
     'answer': 'The updated weight is -3.2.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.1 = 0.8. The new error '
              'is -3.2.'},
 3: {'title': 'Land on the minimum',
     'question': 'Take one step on L(w) = 1(w − 0)² from w = 3, with learning rate 0.5.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=3-0.5\cdot 2\cdot 1(3-0)=0",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is 3 − 0 = 3. Square this and '
               'multiply by 1 to obtain starting loss 9.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 1 × 3 = 6.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 0.5 × '
               '6 = 3.',
               'Keep the sign when subtracting. 3 − 3 = 0. Recompute the loss at this new weight '
               'to obtain 0.',
               'The loss decreased. The new point is at the minimum.'],
     'answer': 'The updated weight is 0.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.5 = 0. The new error is '
              '0.'},
 4: {'title': 'Cross the minimum',
     'question': 'Take one step on L(w) = 1(w − 0)² from w = 2, with learning rate 0.75.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=2-0.75\cdot 2\cdot 1(2-0)=-1",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is 2 − 0 = 2. Square this and '
               'multiply by 1 to obtain starting loss 4.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 1 × 2 = 4.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 0.75 '
               '× 4 = 3.',
               'Keep the sign when subtracting. 2 − 3 = -1. Recompute the loss at this new weight '
               'to obtain 1.',
               'The loss decreased. The step crossed the minimum.'],
     'answer': 'The updated weight is -1.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.75 = -0.5. The new '
              'error is -1.'},
 5: {'title': 'An equal-loss step',
     'question': 'Take one step on L(w) = 1(w − 0)² from w = 2, with learning rate 1.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=2-1\cdot 2\cdot 1(2-0)=-2",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is 2 − 0 = 2. Square this and '
               'multiply by 1 to obtain starting loss 4.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 1 × 2 = 4.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 1 × 4 '
               '= 4.',
               'Keep the sign when subtracting. 2 − 4 = -2. Recompute the loss at this new weight '
               'to obtain 4.',
               'The loss stayed equal. The step crossed the minimum.'],
     'answer': 'The updated weight is -2.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 1 = -1. The new error is '
              '-2.'},
 6: {'title': 'A step too large',
     'question': 'Take one step on L(w) = 1(w − 0)² from w = 2, with learning rate 1.25.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=2-1.25\cdot 2\cdot 1(2-0)=-3",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is 2 − 0 = 2. Square this and '
               'multiply by 1 to obtain starting loss 4.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 1 × 2 = 4.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 1.25 '
               '× 4 = 5.',
               'Keep the sign when subtracting. 2 − 5 = -3. Recompute the loss at this new weight '
               'to obtain 9.',
               'The loss increased. The step crossed the minimum.'],
     'answer': 'The updated weight is -3.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 1.25 = -1.5. The new '
              'error is -3.'},
 7: {'title': 'Zero learning rate',
     'question': 'Take one step on L(w) = 2(w − 1)² from w = 3, with learning rate 0.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=3-0\cdot 2\cdot 2(3-1)=3",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is 3 − 1 = 2. Square this and '
               'multiply by 2 to obtain starting loss 8.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 2 × 2 = 8.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 0 × 8 '
               '= 0.',
               'Keep the sign when subtracting. 3 − 0 = 3. Recompute the loss at this new weight '
               'to obtain 8.',
               'The loss stayed equal. The update did not move the parameter.'],
     'answer': 'The updated weight is 3.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 2 × 0 = 1. The new error is '
              '2.'},
 8: {'title': 'Start at the minimum',
     'question': 'Take one step on L(w) = 1(w − 3)² from w = 3, with learning rate 0.2.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=3-0.2\cdot 2\cdot 1(3-3)=3",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is 3 − 3 = 0. Square this and '
               'multiply by 1 to obtain starting loss 0.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 1 × 0 = 0.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 0.2 × '
               '0 = 0.',
               'Keep the sign when subtracting. 3 − 0 = 3. Recompute the loss at this new weight '
               'to obtain 0.',
               'The loss stayed equal. The update did not move the parameter.'],
     'answer': 'The updated weight is 3.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.2 = 0.6. The new error '
              'is 0.'},
 9: {'title': 'A shallow bowl',
     'question': 'Take one step on L(w) = 0.5(w − 2)² from w = -2, with learning rate 0.3.',
     'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
     'substitution': r"w_{t+1}=-2-0.3\cdot 2\cdot 0.5(-2-2)=-0.8",
     'reading': 'The updated weight equals the old weight minus eta times the slope of the loss at '
                'the old weight.',
     'steps': ['This example has one parameter. Its signed error is -2 − 2 = -4. Square this and '
               'multiply by 0.5 to obtain starting loss 8.',
               'Differentiate the squared error. The inner slope is 1. The loss slope is therefore '
               '2 × 0.5 × (-4) = -4.',
               'Multiply the gradient by the learning rate. The signed amount to subtract is 0.3 × '
               '(-4) = -1.2.',
               'Keep the sign when subtracting. -2 − (-1.2) = -0.8. Recompute the loss at this new '
               'weight to obtain 3.92.',
               'The loss decreased. The update stayed on the same side of the minimum.'],
     'answer': 'The updated weight is -0.8.',
     'check': 'For this quadratic the signed error scales by 1 − 2 × 0.5 × 0.3 = 0.7. The new '
              'error is -2.8.'},
 10: {'title': 'A steeper bowl',
      'question': 'Take one step on L(w) = 3(w − (-1))² from w = 1, with learning rate 0.1.',
      'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
      'substitution': r"w_{t+1}=1-0.1\cdot 2\cdot 3(1-(-1))=-0.2",
      'reading': 'The updated weight equals the old weight minus eta times the slope of the loss '
                 'at the old weight.',
      'steps': ['This example has one parameter. Its signed error is 1 − (-1) = 2. Square this and '
                'multiply by 3 to obtain starting loss 12.',
                'Differentiate the squared error. The inner slope is 1. The loss slope is '
                'therefore 2 × 3 × 2 = 12.',
                'Multiply the gradient by the learning rate. The signed amount to subtract is 0.1 '
                '× 12 = 1.2.',
                'Keep the sign when subtracting. 1 − 1.2 = -0.2. Recompute the loss at this new '
                'weight to obtain 1.92.',
                'The loss decreased. The update stayed on the same side of the minimum.'],
      'answer': 'The updated weight is -0.2.',
      'check': 'For this quadratic the signed error scales by 1 − 2 × 3 × 0.1 = 0.4. The new error '
               'is 0.8.'},
 11: {'title': 'Sensor offset',
      'question': 'A sensor correction w in units of signal should approach the reference 10. Take '
                  'one step on L(w) = 1(w − 10)² from w = 4, with learning rate 0.25.',
      'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
      'substitution': r"w_{t+1}=4-0.25\cdot 2\cdot 1(4-10)=7",
      'reading': 'The updated weight equals the old weight minus eta times the slope of the loss '
                 'at the old weight.',
      'steps': ['This example has one parameter. Its signed error is 4 − 10 = -6. Square this and '
                'multiply by 1 to obtain starting loss 36.',
                'Differentiate the squared error. The inner slope is 1. The loss slope is '
                'therefore 2 × 1 × (-6) = -12.',
                'Multiply the gradient by the learning rate. The signed amount to subtract is 0.25 '
                '× (-12) = -3.',
                'Keep the sign when subtracting. 4 − (-3) = 7. Recompute the loss at this new '
                'weight to obtain 9.',
                'The loss decreased. The update stayed on the same side of the minimum.'],
      'answer': 'The updated weight is 7 signal units.',
      'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.25 = 0.5. The new '
               'error is -3.'},
 12: {'title': 'Demand estimate',
      'question': 'A weekly forecast w is compared with 8 observed units. Take one step on L(w) = '
                  '0.5(w − 8)² from w = 12, with learning rate 0.5.',
      'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
      'substitution': r"w_{t+1}=12-0.5\cdot 2\cdot 0.5(12-8)=10",
      'reading': 'The updated weight equals the old weight minus eta times the slope of the loss '
                 'at the old weight.',
      'steps': ['This example has one parameter. Its signed error is 12 − 8 = 4. Square this and '
                'multiply by 0.5 to obtain starting loss 8.',
                'Differentiate the squared error. The inner slope is 1. The loss slope is '
                'therefore 2 × 0.5 × 4 = 4.',
                'Multiply the gradient by the learning rate. The signed amount to subtract is 0.5 '
                '× 4 = 2.',
                'Keep the sign when subtracting. 12 − 2 = 10. Recompute the loss at this new '
                'weight to obtain 2.',
                'The loss decreased. The update stayed on the same side of the minimum.'],
      'answer': 'The updated weight is 10 units.',
      'check': 'For this quadratic the signed error scales by 1 − 2 × 0.5 × 0.5 = 0.5. The new '
               'error is 2.'},
 13: {'title': 'Gain tuning',
      'question': 'A test bench penalizes squared gain error with double weight. Target gain is 3. '
                  'Take one step on L(w) = 2(w − 3)² from w = 1, with learning rate 0.1.',
      'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
      'substitution': r"w_{t+1}=1-0.1\cdot 2\cdot 2(1-3)=1.8",
      'reading': 'The updated weight equals the old weight minus eta times the slope of the loss '
                 'at the old weight.',
      'steps': ['This example has one parameter. Its signed error is 1 − 3 = -2. Square this and '
                'multiply by 2 to obtain starting loss 8.',
                'Differentiate the squared error. The inner slope is 1. The loss slope is '
                'therefore 2 × 2 × (-2) = -8.',
                'Multiply the gradient by the learning rate. The signed amount to subtract is 0.1 '
                '× (-8) = -0.8.',
                'Keep the sign when subtracting. 1 − (-0.8) = 1.8. Recompute the loss at this new '
                'weight to obtain 2.88.',
                'The loss decreased. The update stayed on the same side of the minimum.'],
      'answer': 'The updated weight is 1.8 gain units.',
      'check': 'For this quadratic the signed error scales by 1 − 2 × 2 × 0.1 = 0.6. The new error '
               'is -1.2.'},
 14: {'title': 'Centering a cursor',
      'question': 'The cursor is 5 pixels right of center. Penalize its squared offset from zero. '
                  'Take one step on L(w) = 1(w − 0)² from w = 5, with learning rate 0.2.',
      'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
      'substitution': r"w_{t+1}=5-0.2\cdot 2\cdot 1(5-0)=3",
      'reading': 'The updated weight equals the old weight minus eta times the slope of the loss '
                 'at the old weight.',
      'steps': ['This example has one parameter. Its signed error is 5 − 0 = 5. Square this and '
                'multiply by 1 to obtain starting loss 25.',
                'Differentiate the squared error. The inner slope is 1. The loss slope is '
                'therefore 2 × 1 × 5 = 10.',
                'Multiply the gradient by the learning rate. The signed amount to subtract is 0.2 '
                '× 10 = 2.',
                'Keep the sign when subtracting. 5 − 2 = 3. Recompute the loss at this new weight '
                'to obtain 9.',
                'The loss decreased. The update stayed on the same side of the minimum.'],
      'answer': 'The updated weight is 3 pixels.',
      'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.2 = 0.6. The new error '
               'is 3.'},
 15: {'title': 'Constant predictor',
      'question': 'A constant prediction w is fitted to a reference duration of 7 seconds. Take '
                  'one step on L(w) = 1(w − 7)² from w = 10, with learning rate 0.3.',
      'notation': r"L(w)=a(w-b)^2,\quad w_{t+1}=w_t-\eta\,2a(w_t-b)",
      'substitution': r"w_{t+1}=10-0.3\cdot 2\cdot 1(10-7)=8.2",
      'reading': 'The updated weight equals the old weight minus eta times the slope of the loss '
                 'at the old weight.',
      'steps': ['This example has one parameter. Its signed error is 10 − 7 = 3. Square this and '
                'multiply by 1 to obtain starting loss 9.',
                'Differentiate the squared error. The inner slope is 1. The loss slope is '
                'therefore 2 × 1 × 3 = 6.',
                'Multiply the gradient by the learning rate. The signed amount to subtract is 0.3 '
                '× 6 = 1.8.',
                'Keep the sign when subtracting. 10 − 1.8 = 8.2. Recompute the loss at this new '
                'weight to obtain 1.44.',
                'The loss decreased. The update stayed on the same side of the minimum.'],
      'answer': 'The updated weight is 8.2 seconds.',
      'check': 'For this quadratic the signed error scales by 1 − 2 × 1 × 0.3 = 0.4. The new error '
               'is 1.2.'}}

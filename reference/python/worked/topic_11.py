"""11   Scalars

General notation
We say “S is a real number.”

This example
We say “Delta s equals 4 minus 6.5, which is negative 2.5.”

Goodfellow, Bengio & Courville, Deep Learning, §2.1
"""

SOURCE = "https://www.deeplearningbook.org/contents/linear_algebra.html"

CARD_NOTATION = (
    r"s\in\mathbb{R}",
    r"\Delta s=4.0-6.5=-2.5",
)


# %% 11.01  Move right
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=5-1=4
# We say “Delta s equals 5 minus 1 equals 4.”
def example_01():
    """Find the signed change from 1 to 5."""
    before, after = 1, 5
    result = after - before
    return result


# %% 11.02  Move left
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=1-5=-4
# We say “Delta s equals 1 minus 5 equals negative 4.”
def example_02():
    """Find the signed change from 5 to 1."""
    before, after = 5, 1
    result = after - before
    return result


# %% 11.03  Cross zero upward
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=2-(-3)=5
# We say “Delta s equals 2 minus negative 3 equals 5.”
def example_03():
    """Find the signed change from -3 to 2."""
    before, after = -3, 2
    result = after - before
    return result


# %% 11.04  Cross zero downward
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=-3-2=-5
# We say “Delta s equals negative 3 minus 2 equals negative 5.”
def example_04():
    """Find the signed change from 2 to -3."""
    before, after = 2, -3
    result = after - before
    return result


# %% 11.05  Two negative readings
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=-5-(-8)=3
# We say “Delta s equals negative 5 minus negative 8 equals 3.”
def example_05():
    """Find the signed change from -8 to -5."""
    before, after = -8, -5
    result = after - before
    return result


# %% 11.06  Move farther below zero
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=-7-(-4)=-3
# We say “Delta s equals negative 7 minus negative 4 equals negative 3.”
def example_06():
    """Find the signed change from -4 to -7."""
    before, after = -4, -7
    result = after - before
    return result


# %% 11.07  No change
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=1-1=0
# We say “Delta s equals 1 minus 1 equals 0.”
def example_07():
    """Find the signed change from 1 to 1."""
    before, after = 1, 1
    result = after - before
    return result


# %% 11.08  Fractional drop
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=0.25-0.5=-0.25
# We say “Delta s equals 0.25 minus 0.5 equals negative 0.25.”
def example_08():
    """Find the signed change from 0.5 to 0.25."""
    before, after = 0.5, 0.25
    result = after - before
    return result


# %% 11.09  From zero
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=3-0=3
# We say “Delta s equals 3 minus 0 equals 3.”
def example_09():
    """Find the signed change from 0 to 3."""
    before, after = 0, 3
    result = after - before
    return result


# %% 11.10  Back to zero
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=0-3=-3
# We say “Delta s equals 0 minus 3 equals negative 3.”
def example_10():
    """Find the signed change from 3 to 0."""
    before, after = 3, 0
    result = after - before
    return result


# %% 11.11  Request latency
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=35-50=-15
# We say “Delta s equals 35 minus 50 equals negative 15.”
def example_11():
    """A request took 50 ms before a change and 35 ms afterward. Find the signed change from 50 to 35."""
    before, after = 50, 35
    result = after - before
    return result


# %% 11.12  Queue depth
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=18-12=6
# We say “Delta s equals 18 minus 12 equals 6.”
def example_12():
    """A work queue rose from 12 to 18 jobs. Find the signed change from 12 to 18."""
    before, after = 12, 18
    result = after - before
    return result


# %% 11.13  Outdoor temperature
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=3-(-4)=7
# We say “Delta s equals 3 minus negative 4 equals 7.”
def example_13():
    """The reading went from −4 °C to 3 °C. Find the signed change from -4 to 3."""
    before, after = -4, 3
    result = after - before
    return result


# %% 11.14  Disk space
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=420-450=-30
# We say “Delta s equals 420 minus 450 equals negative 30.”
def example_14():
    """Free space changed from 450 GB to 420 GB. Find the signed change from 450 to 420."""
    before, after = 450, 420
    result = after - before
    return result


# %% 11.15  A running distance
# General notation  \Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}
# We say “Delta s equals the final value of s minus its initial value.”
# This example      \Delta s=3.25-2.5=0.75
# We say “Delta s equals 3.25 minus 2.5 equals 0.75.”
def example_15():
    """A weekly run increased from 2.5 to 3.25 km. Find the signed change from 2.5 to 3.25."""
    before, after = 2.5, 3.25
    result = after - before
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Move right',
     'question': 'Find the signed change from 1 to 5.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=5-1=4",
     'reading': 'The change is the final value 5 minus the starting value 1.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is 1.',
               'Subtract the reference from the new value. Write 5 − 1. Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as 5 + '
               '(-1).',
               'The change is positive. Its magnitude is 4. The sign tells us the reading rose.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is 4.',
     'check': 'Add the change to the starting value. 1 + 4 = 5.'},
 2: {'title': 'Move left',
     'question': 'Find the signed change from 5 to 1.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=1-5=-4",
     'reading': 'The change is the final value 1 minus the starting value 5.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is 5.',
               'Subtract the reference from the new value. Write 1 − 5. Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as 1 + '
               '(-5).',
               'The change is negative. Its magnitude is 4. The sign tells us the reading fell.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is -4.',
     'check': 'Add the change to the starting value. 5 + (-4) = 1.'},
 3: {'title': 'Cross zero upward',
     'question': 'Find the signed change from -3 to 2.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=2-(-3)=5",
     'reading': 'The change is the final value 2 minus the starting value -3.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is -3.',
               'Subtract the reference from the new value. Write 2 − (-3). Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as 2 + 3.',
               'The change is positive. Its magnitude is 5. The sign tells us the reading rose.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is 5.',
     'check': 'Add the change to the starting value. -3 + 5 = 2.'},
 4: {'title': 'Cross zero downward',
     'question': 'Find the signed change from 2 to -3.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=-3-2=-5",
     'reading': 'The change is the final value -3 minus the starting value 2.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is 2.',
               'Subtract the reference from the new value. Write -3 − 2. Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as -3 + '
               '(-2).',
               'The change is negative. Its magnitude is 5. The sign tells us the reading fell.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is -5.',
     'check': 'Add the change to the starting value. 2 + (-5) = -3.'},
 5: {'title': 'Two negative readings',
     'question': 'Find the signed change from -8 to -5.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=-5-(-8)=3",
     'reading': 'The change is the final value -5 minus the starting value -8.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is -8.',
               'Subtract the reference from the new value. Write -5 − (-8). Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as -5 + 8.',
               'The change is positive. Its magnitude is 3. The sign tells us the reading rose.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is 3.',
     'check': 'Add the change to the starting value. -8 + 3 = -5.'},
 6: {'title': 'Move farther below zero',
     'question': 'Find the signed change from -4 to -7.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=-7-(-4)=-3",
     'reading': 'The change is the final value -7 minus the starting value -4.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is -4.',
               'Subtract the reference from the new value. Write -7 − (-4). Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as -7 + 4.',
               'The change is negative. Its magnitude is 3. The sign tells us the reading fell.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is -3.',
     'check': 'Add the change to the starting value. -4 + (-3) = -7.'},
 7: {'title': 'No change',
     'question': 'Find the signed change from 1 to 1.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=1-1=0",
     'reading': 'The change is the final value 1 minus the starting value 1.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is 1.',
               'Subtract the reference from the new value. Write 1 − 1. Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as 1 + '
               '(-1).',
               'The change is zero. Its magnitude is 0. The sign tells us the reading stayed '
               'fixed.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is 0.',
     'check': 'Add the change to the starting value. 1 + 0 = 1.'},
 8: {'title': 'Fractional drop',
     'question': 'Find the signed change from 0.5 to 0.25.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=0.25-0.5=-0.25",
     'reading': 'The change is the final value 0.25 minus the starting value 0.5.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is 0.5.',
               'Subtract the reference from the new value. Write 0.25 − 0.5. Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as 0.25 + '
               '(-0.5).',
               'The change is negative. Its magnitude is 0.25. The sign tells us the reading fell.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is -0.25.',
     'check': 'Add the change to the starting value. 0.5 + (-0.25) = 0.25.'},
 9: {'title': 'From zero',
     'question': 'Find the signed change from 0 to 3.',
     'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
     'substitution': r"\Delta s=3-0=3",
     'reading': 'The change is the final value 3 minus the starting value 0.',
     'steps': ['Each reading is one scalar. Keep the order. The starting reference is 0.',
               'Subtract the reference from the new value. Write 3 − 0. Reversing the order '
               'reverses the direction.',
               'Subtracting a number means adding its opposite. Rewrite the expression as 3 + 0.',
               'The change is positive. Its magnitude is 3. The sign tells us the reading rose.',
               'Read the height of the second bar relative to the first. A bar below zero is a '
               'negative reading. To determine the change, compare both heights.'],
     'answer': 'The signed change is 3.',
     'check': 'Add the change to the starting value. 0 + 3 = 3.'},
 10: {'title': 'Back to zero',
      'question': 'Find the signed change from 3 to 0.',
      'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
      'substitution': r"\Delta s=0-3=-3",
      'reading': 'The change is the final value 0 minus the starting value 3.',
      'steps': ['Each reading is one scalar. Keep the order. The starting reference is 3.',
                'Subtract the reference from the new value. Write 0 − 3. Reversing the order '
                'reverses the direction.',
                'Subtracting a number means adding its opposite. Rewrite the expression as 0 + '
                '(-3).',
                'The change is negative. Its magnitude is 3. The sign tells us the reading fell.',
                'Read the height of the second bar relative to the first. A bar below zero is a '
                'negative reading. To determine the change, compare both heights.'],
      'answer': 'The signed change is -3.',
      'check': 'Add the change to the starting value. 3 + (-3) = 0.'},
 11: {'title': 'Request latency',
      'question': 'A request took 50 ms before a change and 35 ms afterward. Find the signed '
                  'change from 50 to 35.',
      'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
      'substitution': r"\Delta s=35-50=-15",
      'reading': 'The change is the final value 35 minus the starting value 50.',
      'steps': ['Each reading is one scalar. Keep the order. The starting reference is 50 ms.',
                'Subtract the reference from the new value. Write 35 − 50. Reversing the order '
                'reverses the direction.',
                'Subtracting a number means adding its opposite. Rewrite the expression as 35 + '
                '(-50).',
                'The change is negative. Its magnitude is 15 ms. The sign tells us the reading '
                'fell.',
                'Read the height of the second bar relative to the first. A bar below zero is a '
                'negative reading. To determine the change, compare both heights.'],
      'answer': 'The signed change is -15 ms.',
      'check': 'Add the change to the starting value. 50 + (-15) = 35.'},
 12: {'title': 'Queue depth',
      'question': 'A work queue rose from 12 to 18 jobs. Find the signed change from 12 to 18.',
      'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
      'substitution': r"\Delta s=18-12=6",
      'reading': 'The change is the final value 18 minus the starting value 12.',
      'steps': ['Each reading is one scalar. Keep the order. The starting reference is 12 jobs.',
                'Subtract the reference from the new value. Write 18 − 12. Reversing the order '
                'reverses the direction.',
                'Subtracting a number means adding its opposite. Rewrite the expression as 18 + '
                '(-12).',
                'The change is positive. Its magnitude is 6 jobs. The sign tells us the reading '
                'rose.',
                'Read the height of the second bar relative to the first. A bar below zero is a '
                'negative reading. To determine the change, compare both heights.'],
      'answer': 'The signed change is 6 jobs.',
      'check': 'Add the change to the starting value. 12 + 6 = 18.'},
 13: {'title': 'Outdoor temperature',
      'question': 'The reading went from −4 °C to 3 °C. Find the signed change from -4 to 3.',
      'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
      'substitution': r"\Delta s=3-(-4)=7",
      'reading': 'The change is the final value 3 minus the starting value -4.',
      'steps': ['Each reading is one scalar. Keep the order. The starting reference is -4 °C.',
                'Subtract the reference from the new value. Write 3 − (-4). Reversing the order '
                'reverses the direction.',
                'Subtracting a number means adding its opposite. Rewrite the expression as 3 + 4.',
                'The change is positive. Its magnitude is 7 °C. The sign tells us the reading '
                'rose.',
                'Read the height of the second bar relative to the first. A bar below zero is a '
                'negative reading. To determine the change, compare both heights.'],
      'answer': 'The signed change is 7 °C.',
      'check': 'Add the change to the starting value. -4 + 7 = 3.'},
 14: {'title': 'Disk space',
      'question': 'Free space changed from 450 GB to 420 GB. Find the signed change from 450 to '
                  '420.',
      'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
      'substitution': r"\Delta s=420-450=-30",
      'reading': 'The change is the final value 420 minus the starting value 450.',
      'steps': ['Each reading is one scalar. Keep the order. The starting reference is 450 GB.',
                'Subtract the reference from the new value. Write 420 − 450. Reversing the order '
                'reverses the direction.',
                'Subtracting a number means adding its opposite. Rewrite the expression as 420 + '
                '(-450).',
                'The change is negative. Its magnitude is 30 GB. The sign tells us the reading '
                'fell.',
                'Read the height of the second bar relative to the first. A bar below zero is a '
                'negative reading. To determine the change, compare both heights.'],
      'answer': 'The signed change is -30 GB.',
      'check': 'Add the change to the starting value. 450 + (-30) = 420.'},
 15: {'title': 'A running distance',
      'question': 'A weekly run increased from 2.5 to 3.25 km. Find the signed change from 2.5 to '
                  '3.25.',
      'notation': r"\Delta s=s_{\mathrm{after}}-s_{\mathrm{before}}",
      'substitution': r"\Delta s=3.25-2.5=0.75",
      'reading': 'The change is the final value 3.25 minus the starting value 2.5.',
      'steps': ['Each reading is one scalar. Keep the order. The starting reference is 2.5 km.',
                'Subtract the reference from the new value. Write 3.25 − 2.5. Reversing the order '
                'reverses the direction.',
                'Subtracting a number means adding its opposite. Rewrite the expression as 3.25 + '
                '(-2.5).',
                'The change is positive. Its magnitude is 0.75 km. The sign tells us the reading '
                'rose.',
                'Read the height of the second bar relative to the first. A bar below zero is a '
                'negative reading. To determine the change, compare both heights.'],
      'answer': 'The signed change is 0.75 km.',
      'check': 'Add the change to the starting value. 2.5 + 0.75 = 3.25.'}}

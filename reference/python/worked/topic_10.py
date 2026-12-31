"""10   Modular arithmetic

General notation
We say “A is congruent to b modulo n.”

This example
We say “Seventeen minus 5 equals 1 times 12. Seventeen is congruent to 5 modulo 12.”

Levin, Discrete Mathematics, Introduction to Number Theory
"""

SOURCE = "https://discrete.openmathbooks.org/dmoi3/sec_addtops-numbth.html"

CARD_NOTATION = (
    r"a\equiv b\ (\mathrm{mod}\ n)",
    r"17-5=1\cdot12,\quad 17\equiv 5\ (\mathrm{mod}\ 12)",
)


# %% 10.01  Several full turns
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      17=3\cdot 5+2,\quad 17\equiv 2\ (\mathrm{mod}\ 5)
# We say “17 equals 3 times 5 plus 2. So 17 is congruent to 2 modulo 5.”
def example_01():
    """Find 17 modulo 5."""
    a, m = 17, 5
    result = a % m
    return result


# %% 10.02  An exact multiple
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      12=4\cdot 3+0,\quad 12\equiv 0\ (\mathrm{mod}\ 3)
# We say “12 equals 4 times 3 plus 0. So 12 is congruent to 0 modulo 3.”
def example_02():
    """Find 12 modulo 3."""
    a, m = 12, 3
    result = a % m
    return result


# %% 10.03  A small dividend
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      3=0\cdot 9+3,\quad 3\equiv 3\ (\mathrm{mod}\ 9)
# We say “3 equals 0 times 9 plus 3. So 3 is congruent to 3 modulo 9.”
def example_03():
    """Find 3 modulo 9."""
    a, m = 3, 9
    result = a % m
    return result


# %% 10.04  Start at zero
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      0=0\cdot 7+0,\quad 0\equiv 0\ (\mathrm{mod}\ 7)
# We say “0 equals 0 times 7 plus 0. So 0 is congruent to 0 modulo 7.”
def example_04():
    """Find 0 modulo 7."""
    a, m = 0, 7
    result = a % m
    return result


# %% 10.05  One step backward
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      -1=(-1)\cdot 5+4,\quad -1\equiv 4\ (\mathrm{mod}\ 5)
# We say “negative 1 equals negative 1 times 5 plus 4. So negative 1 is congruent to 4
# modulo 5.”
def example_05():
    """Find -1 modulo 5."""
    a, m = -1, 5
    result = a % m
    return result


# %% 10.06  Several turns backward
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      -13=(-3)\cdot 6+5,\quad -13\equiv 5\ (\mathrm{mod}\ 6)
# We say “negative 13 equals negative 3 times 6 plus 5. So negative 13 is congruent to 5
# modulo 6.”
def example_06():
    """Find -13 modulo 6."""
    a, m = -13, 6
    result = a % m
    return result


# %% 10.07  A single slot
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      16=16\cdot 1+0,\quad 16\equiv 0\ (\mathrm{mod}\ 1)
# We say “16 equals 16 times 1 plus 0. So 16 is congruent to 0 modulo 1.”
def example_07():
    """Find 16 modulo 1."""
    a, m = 16, 1
    result = a % m
    return result


# %% 10.08  Decimal last digit
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      21=2\cdot 10+1,\quad 21\equiv 1\ (\mathrm{mod}\ 10)
# We say “21 equals 2 times 10 plus 1. So 21 is congruent to 1 modulo 10.”
def example_08():
    """Find 21 modulo 10."""
    a, m = 21, 10
    result = a % m
    return result


# %% 10.09  A week-sized cycle
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      30=4\cdot 7+2,\quad 30\equiv 2\ (\mathrm{mod}\ 7)
# We say “30 equals 4 times 7 plus 2. So 30 is congruent to 2 modulo 7.”
def example_09():
    """Find 30 modulo 7."""
    a, m = 30, 7
    result = a % m
    return result


# %% 10.10  A negative multiple
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      -20=(-4)\cdot 5+0,\quad -20\equiv 0\ (\mathrm{mod}\ 5)
# We say “negative 20 equals negative 4 times 5 plus 0. So negative 20 is congruent to 0
# modulo 5.”
def example_10():
    """Find -20 modulo 5."""
    a, m = -20, 5
    result = a % m
    return result


# %% 10.11  A 24-hour clock
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      29=1\cdot 24+5,\quad 29\equiv 5\ (\mathrm{mod}\ 24)
# We say “29 equals 1 times 24 plus 5. So 29 is congruent to 5 modulo 24.”
def example_11():
    """It is 21:00. Eight hours later the unwrapped hour is 29. Find the displayed hour. Find 29 modulo 24."""
    a, m = 29, 24
    result = a % m
    return result


# %% 10.12  Ring buffer
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      19=2\cdot 8+3,\quad 19\equiv 3\ (\mathrm{mod}\ 8)
# We say “19 equals 2 times 8 plus 3. So 19 is congruent to 3 modulo 8.”
def example_12():
    """A circular buffer has eight slots numbered from zero. Store sample number 19. Find 19 modulo 8."""
    a, m = 19, 8
    result = a % m
    return result


# %% 10.13  Day of the week
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      100=14\cdot 7+2,\quad 100\equiv 2\ (\mathrm{mod}\ 7)
# We say “100 equals 14 times 7 plus 2. So 100 is congruent to 2 modulo 7.”
def example_13():
    """Monday is day zero. Advance 100 days. Use Monday through Sunday as indices 0 through 6. Find 100 modulo 7."""
    a, m = 100, 7
    result = a % m
    return result


# %% 10.14  Memory page offset
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      257=16\cdot 16+1,\quad 257\equiv 1\ (\mathrm{mod}\ 16)
# We say “257 equals 16 times 16 plus 1. So 257 is congruent to 1 modulo 16.”
def example_14():
    """Each page holds 16 bytes. Find the offset of zero-based byte address 257. Find 257 modulo 16."""
    a, m = 257, 16
    result = a % m
    return result


# %% 10.15  Rotating duty
# General notation  a=qn+r,\quad 0\leq r<n
# We say “a equals q times n plus r. The remainder r is at least zero and less than n.”
# This example      45=11\cdot 4+1,\quad 45\equiv 1\ (\mathrm{mod}\ 4)
# We say “45 equals 11 times 4 plus 1. So 45 is congruent to 1 modulo 4.”
def example_15():
    """Four people take turns starting with person 0 on shift 0. Identify the person on shift 45. Find 45 modulo 4."""
    a, m = 45, 4
    result = a % m
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Several full turns',
     'question': 'Find 17 modulo 5.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"17=3\cdot 5+2,\quad 17\equiv 2\ (\mathrm{mod}\ 5)",
     'reading': '17 is congruent to its remainder modulo 5.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 4.',
               'Divide 17 by 5 to get approximately 3.4. Round down toward negative infinity to '
               'select quotient 3.',
               'The whole cycles account for 3 × 5 = 15. Remove those cycles by subtraction.',
               '17 − 15 = 2. The difference between 17 and 2 is divisible by 5.',
               'The ring has 5 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 2 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 2.',
     'check': 'Rebuild the input. 3 × 5 + 2 = 17. Also 0 ≤ 2 < 5.'},
 2: {'title': 'An exact multiple',
     'question': 'Find 12 modulo 3.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"12=4\cdot 3+0,\quad 12\equiv 0\ (\mathrm{mod}\ 3)",
     'reading': '12 is congruent to its remainder modulo 3.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 2.',
               'Divide 12 by 3 to get approximately 4. Round down toward negative infinity to '
               'select quotient 4.',
               'The whole cycles account for 4 × 3 = 12. Remove those cycles by subtraction.',
               '12 − 12 = 0. The difference between 12 and 0 is divisible by 3.',
               'The ring has 3 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 0 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 0.',
     'check': 'Rebuild the input. 4 × 3 + 0 = 12. Also 0 ≤ 0 < 3.'},
 3: {'title': 'A small dividend',
     'question': 'Find 3 modulo 9.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"3=0\cdot 9+3,\quad 3\equiv 3\ (\mathrm{mod}\ 9)",
     'reading': '3 is congruent to its remainder modulo 9.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 8.',
               'Divide 3 by 9 to get approximately 0.333333. Round down toward negative infinity '
               'to select quotient 0.',
               'The whole cycles account for 0 × 9 = 0. Remove those cycles by subtraction.',
               '3 − 0 = 3. The difference between 3 and 3 is divisible by 9.',
               'The ring has 9 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 3 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 3.',
     'check': 'Rebuild the input. 0 × 9 + 3 = 3. Also 0 ≤ 3 < 9.'},
 4: {'title': 'Start at zero',
     'question': 'Find 0 modulo 7.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"0=0\cdot 7+0,\quad 0\equiv 0\ (\mathrm{mod}\ 7)",
     'reading': '0 is congruent to its remainder modulo 7.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 6.',
               'Divide 0 by 7 to get approximately 0. Round down toward negative infinity to '
               'select quotient 0.',
               'The whole cycles account for 0 × 7 = 0. Remove those cycles by subtraction.',
               '0 − 0 = 0. The difference between 0 and 0 is divisible by 7.',
               'The ring has 7 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 0 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 0.',
     'check': 'Rebuild the input. 0 × 7 + 0 = 0. Also 0 ≤ 0 < 7.'},
 5: {'title': 'One step backward',
     'question': 'Find -1 modulo 5.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"-1=(-1)\cdot 5+4,\quad -1\equiv 4\ (\mathrm{mod}\ 5)",
     'reading': '-1 is congruent to its remainder modulo 5.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 4.',
               'Divide -1 by 5 to get approximately -0.2. Round down toward negative infinity to '
               'select quotient -1.',
               'The whole cycles account for -1 × 5 = -5. Remove those cycles by subtraction.',
               '-1 − (-5) = 4. The difference between -1 and 4 is divisible by 5.',
               'The ring has 5 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 4 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 4.',
     'check': 'Rebuild the input. -1 × 5 + 4 = -1. Also 0 ≤ 4 < 5.'},
 6: {'title': 'Several turns backward',
     'question': 'Find -13 modulo 6.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"-13=(-3)\cdot 6+5,\quad -13\equiv 5\ (\mathrm{mod}\ 6)",
     'reading': '-13 is congruent to its remainder modulo 6.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 5.',
               'Divide -13 by 6 to get approximately -2.16667. Round down toward negative infinity '
               'to select quotient -3.',
               'The whole cycles account for -3 × 6 = -18. Remove those cycles by subtraction.',
               '-13 − (-18) = 5. The difference between -13 and 5 is divisible by 6.',
               'The ring has 6 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 5 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 5.',
     'check': 'Rebuild the input. -3 × 6 + 5 = -13. Also 0 ≤ 5 < 6.'},
 7: {'title': 'A single slot',
     'question': 'Find 16 modulo 1.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"16=16\cdot 1+0,\quad 16\equiv 0\ (\mathrm{mod}\ 1)",
     'reading': '16 is congruent to its remainder modulo 1.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 0.',
               'Divide 16 by 1 to get approximately 16. Round down toward negative infinity to '
               'select quotient 16.',
               'The whole cycles account for 16 × 1 = 16. Remove those cycles by subtraction.',
               '16 − 16 = 0. The difference between 16 and 0 is divisible by 1.',
               'The ring has 1 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 0 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 0.',
     'check': 'Rebuild the input. 16 × 1 + 0 = 16. Also 0 ≤ 0 < 1.'},
 8: {'title': 'Decimal last digit',
     'question': 'Find 21 modulo 10.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"21=2\cdot 10+1,\quad 21\equiv 1\ (\mathrm{mod}\ 10)",
     'reading': '21 is congruent to its remainder modulo 10.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 9.',
               'Divide 21 by 10 to get approximately 2.1. Round down toward negative infinity to '
               'select quotient 2.',
               'The whole cycles account for 2 × 10 = 20. Remove those cycles by subtraction.',
               '21 − 20 = 1. The difference between 21 and 1 is divisible by 10.',
               'The ring has 10 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 1 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 1.',
     'check': 'Rebuild the input. 2 × 10 + 1 = 21. Also 0 ≤ 1 < 10.'},
 9: {'title': 'A week-sized cycle',
     'question': 'Find 30 modulo 7.',
     'notation': r"a=qn+r,\quad 0\leq r<n",
     'substitution': r"30=4\cdot 7+2,\quad 30\equiv 2\ (\mathrm{mod}\ 7)",
     'reading': '30 is congruent to its remainder modulo 7.',
     'steps': ['Use one representative per slot. The allowed integers run from 0 through 6.',
               'Divide 30 by 7 to get approximately 4.28571. Round down toward negative infinity '
               'to select quotient 4.',
               'The whole cycles account for 4 × 7 = 28. Remove those cycles by subtraction.',
               '30 − 28 = 2. The difference between 30 and 2 is divisible by 7.',
               'The ring has 7 distinct positions. One full turn returns to the same slot. Find '
               'the marked remainder 2 on the rim and compare it with the center label.'],
     'answer': 'The remainder is 2.',
     'check': 'Rebuild the input. 4 × 7 + 2 = 30. Also 0 ≤ 2 < 7.'},
 10: {'title': 'A negative multiple',
      'question': 'Find -20 modulo 5.',
      'notation': r"a=qn+r,\quad 0\leq r<n",
      'substitution': r"-20=(-4)\cdot 5+0,\quad -20\equiv 0\ (\mathrm{mod}\ 5)",
      'reading': '-20 is congruent to its remainder modulo 5.',
      'steps': ['Use one representative per slot. The allowed integers run from 0 through 4.',
                'Divide -20 by 5 to get approximately -4. Round down toward negative infinity to '
                'select quotient -4.',
                'The whole cycles account for -4 × 5 = -20. Remove those cycles by subtraction.',
                '-20 − (-20) = 0. The difference between -20 and 0 is divisible by 5.',
                'The ring has 5 distinct positions. One full turn returns to the same slot. Find '
                'the marked remainder 0 on the rim and compare it with the center label.'],
      'answer': 'The remainder is 0.',
      'check': 'Rebuild the input. -4 × 5 + 0 = -20. Also 0 ≤ 0 < 5.'},
 11: {'title': 'A 24-hour clock',
      'question': 'It is 21:00. Eight hours later the unwrapped hour is 29. Find the displayed '
                  'hour. Find 29 modulo 24.',
      'notation': r"a=qn+r,\quad 0\leq r<n",
      'substitution': r"29=1\cdot 24+5,\quad 29\equiv 5\ (\mathrm{mod}\ 24)",
      'reading': '29 is congruent to its remainder modulo 24.',
      'steps': ['Use one representative per slot. The allowed integers run from 0 through 23.',
                'Divide 29 by 24 to get approximately 1.20833. Round down toward negative infinity '
                'to select quotient 1.',
                'The whole cycles account for 1 × 24 = 24. Remove those cycles by subtraction.',
                '29 − 24 = 5. The difference between 29 and 5 is divisible by 24.',
                'The ring has 24 distinct positions. One full turn returns to the same slot. Find '
                'the marked remainder 5 on the rim and compare it with the center label.'],
      'answer': 'The clock reads 05:00.',
      'check': 'Rebuild the input. 1 × 24 + 5 = 29. Also 0 ≤ 5 < 24.'},
 12: {'title': 'Ring buffer',
      'question': 'A circular buffer has eight slots numbered from zero. Store sample number 19. '
                  'Find 19 modulo 8.',
      'notation': r"a=qn+r,\quad 0\leq r<n",
      'substitution': r"19=2\cdot 8+3,\quad 19\equiv 3\ (\mathrm{mod}\ 8)",
      'reading': '19 is congruent to its remainder modulo 8.',
      'steps': ['Use one representative per slot. The allowed integers run from 0 through 7.',
                'Divide 19 by 8 to get approximately 2.375. Round down toward negative infinity to '
                'select quotient 2.',
                'The whole cycles account for 2 × 8 = 16. Remove those cycles by subtraction.',
                '19 − 16 = 3. The difference between 19 and 3 is divisible by 8.',
                'The ring has 8 distinct positions. One full turn returns to the same slot. Find '
                'the marked remainder 3 on the rim and compare it with the center label.'],
      'answer': 'Write to slot 3.',
      'check': 'Rebuild the input. 2 × 8 + 3 = 19. Also 0 ≤ 3 < 8.'},
 13: {'title': 'Day of the week',
      'question': 'Monday is day zero. Advance 100 days. Use Monday through Sunday as indices 0 '
                  'through 6. Find 100 modulo 7.',
      'notation': r"a=qn+r,\quad 0\leq r<n",
      'substitution': r"100=14\cdot 7+2,\quad 100\equiv 2\ (\mathrm{mod}\ 7)",
      'reading': '100 is congruent to its remainder modulo 7.',
      'steps': ['Use one representative per slot. The allowed integers run from 0 through 6.',
                'Divide 100 by 7 to get approximately 14.2857. Round down toward negative infinity '
                'to select quotient 14.',
                'The whole cycles account for 14 × 7 = 98. Remove those cycles by subtraction.',
                '100 − 98 = 2. The difference between 100 and 2 is divisible by 7.',
                'The ring has 7 distinct positions. One full turn returns to the same slot. Find '
                'the marked remainder 2 on the rim and compare it with the center label.'],
      'answer': 'The index is 2, which means Wednesday.',
      'check': 'Rebuild the input. 14 × 7 + 2 = 100. Also 0 ≤ 2 < 7.'},
 14: {'title': 'Memory page offset',
      'question': 'Each page holds 16 bytes. Find the offset of zero-based byte address 257. Find '
                  '257 modulo 16.',
      'notation': r"a=qn+r,\quad 0\leq r<n",
      'substitution': r"257=16\cdot 16+1,\quad 257\equiv 1\ (\mathrm{mod}\ 16)",
      'reading': '257 is congruent to its remainder modulo 16.',
      'steps': ['Use one representative per slot. The allowed integers run from 0 through 15.',
                'Divide 257 by 16 to get approximately 16.0625. Round down toward negative '
                'infinity to select quotient 16.',
                'The whole cycles account for 16 × 16 = 256. Remove those cycles by subtraction.',
                '257 − 256 = 1. The difference between 257 and 1 is divisible by 16.',
                'The ring has 16 distinct positions. One full turn returns to the same slot. Find '
                'the marked remainder 1 on the rim and compare it with the center label.'],
      'answer': 'The byte is 1 byte from the start of its page.',
      'check': 'Rebuild the input. 16 × 16 + 1 = 257. Also 0 ≤ 1 < 16.'},
 15: {'title': 'Rotating duty',
      'question': 'Four people take turns starting with person 0 on shift 0. Identify the person '
                  'on shift 45. Find 45 modulo 4.',
      'notation': r"a=qn+r,\quad 0\leq r<n",
      'substitution': r"45=11\cdot 4+1,\quad 45\equiv 1\ (\mathrm{mod}\ 4)",
      'reading': '45 is congruent to its remainder modulo 4.',
      'steps': ['Use one representative per slot. The allowed integers run from 0 through 3.',
                'Divide 45 by 4 to get approximately 11.25. Round down toward negative infinity to '
                'select quotient 11.',
                'The whole cycles account for 11 × 4 = 44. Remove those cycles by subtraction.',
                '45 − 44 = 1. The difference between 45 and 1 is divisible by 4.',
                'The ring has 4 distinct positions. One full turn returns to the same slot. Find '
                'the marked remainder 1 on the rim and compare it with the center label.'],
      'answer': 'Person 1 takes this shift.',
      'check': 'Rebuild the input. 11 × 4 + 1 = 45. Also 0 ≤ 1 < 4.'}}

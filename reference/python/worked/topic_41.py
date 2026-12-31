"""41   Complex numbers

General notation
We say “Z equals a plus b times i, or r times the quantity cosine theta plus i times sine theta.”

This example
We say “Three plus 4 i equals 5 times (cosine theta plus i times sine theta). Theta equals the arctangent of 4 over 3.”

OpenStax, Algebra and Trigonometry 2e, §10.5  Polar form of complex numbers
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-5-polar-form-of-complex-numbers"

CARD_NOTATION = (
    r"z=a+bi=r(\cos\theta+i\sin\theta)",
    r"3+4i=5(\cos\theta+i\sin\theta),\quad \theta=\arctan(4/3)",
)


# %% 41.01  First quadrant
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{3^2+4^2}=5,\quad \theta=\mathrm{atan2}(4,3)\approx 0.927295
# We say “The square root of (the square of 3 plus the square of 4) equals 5. The angle from
# atan two of 4 comma 3 is about 0.927295 radians.”
def example_01():
    """Find radius and angle for z = 3 + 4i."""
    import math
    x, y = 3, 4
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.02  Second quadrant
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{(-3)^2+4^2}=5,\quad \theta=\mathrm{atan2}(4,-3)\approx 2.2143
# We say “The square root of (the square of negative 3 plus the square of 4) equals 5. The
# angle from atan two of 4 comma negative 3 is about 2.2143 radians.”
def example_02():
    """Find radius and angle for z = -3 + 4i."""
    import math
    x, y = -3, 4
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.03  Third quadrant
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{(-3)^2+(-4)^2}=5,\quad \theta=\mathrm{atan2}(-4,-3)\approx -2.2143
# We say “The square root of (the square of negative 3 plus the square of negative 4) equals
# 5. The angle from atan two of negative 4 comma negative 3 is about negative 2.2143
# radians.”
def example_03():
    """Find radius and angle for z = -3 − 4i."""
    import math
    x, y = -3, -4
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.04  Fourth quadrant
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{3^2+(-4)^2}=5,\quad \theta=\mathrm{atan2}(-4,3)\approx -0.927295
# We say “The square root of (the square of 3 plus the square of negative 4) equals 5. The
# angle from atan two of negative 4 comma 3 is about negative 0.927295 radians.”
def example_04():
    """Find radius and angle for z = 3 − 4i."""
    import math
    x, y = 3, -4
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.05  Positive imaginary axis
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{0^2+2^2}=2,\quad \theta=\mathrm{atan2}(2,0)\approx 1.5708
# We say “The square root of (the square of 0 plus the square of 2) equals 2. The angle from
# atan two of 2 comma 0 is about 1.5708 radians.”
def example_05():
    """Find radius and angle for z = 0 + 2i."""
    import math
    x, y = 0, 2
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.06  Negative imaginary axis
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{0^2+(-2)^2}=2,\quad \theta=\mathrm{atan2}(-2,0)\approx -1.5708
# We say “The square root of (the square of 0 plus the square of negative 2) equals 2. The
# angle from atan two of negative 2 comma 0 is about negative 1.5708 radians.”
def example_06():
    """Find radius and angle for z = 0 − 2i."""
    import math
    x, y = 0, -2
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.07  Negative real axis
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{(-1)^2+0^2}=1,\quad \theta=\mathrm{atan2}(0,-1)\approx 3.14159
# We say “The square root of (the square of negative 1 plus the square of 0) equals 1. The
# angle from atan two of 0 comma negative 1 is about 3.14159 radians.”
def example_07():
    """Find radius and angle for z = -1 + 0i."""
    import math
    x, y = -1, 0
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.08  The origin
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{0^2+0^2}=0,\quad \theta\ \mathrm{undefined}
# We say “The square root of (the square of 0 plus the square of 0) equals 0. The angle is
# undefined at the origin.”
def example_08():
    """Find radius and angle for z = 0 + 0i."""
    import math
    x, y = 0, 0
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.09  Equal components
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{1^2+1^2}\approx 1.41421,\quad \theta=\mathrm{atan2}(1,1)\approx 0.785398
# We say “The square root of (the square of 1 plus the square of 1) is about 1.41421. The
# angle from atan two of 1 comma 1 is about 0.785398 radians.”
def example_09():
    """Find radius and angle for z = 1 + 1i."""
    import math
    x, y = 1, 1
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.10  Unit length
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{0.6^2+0.8^2}=1,\quad \theta=\mathrm{atan2}(0.8,0.6)\approx 0.927295
# We say “The square root of (the square of 0.6 plus the square of 0.8) equals 1. The angle
# from atan two of 0.8 comma 0.6 is about 0.927295 radians.”
def example_10():
    """Find radius and angle for z = 0.6 + 0.8i."""
    import math
    x, y = 0.6, 0.8
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.11  Map displacement
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{6^2+8^2}=10,\quad \theta=\mathrm{atan2}(8,6)\approx 0.927295
# We say “The square root of (the square of 6 plus the square of 8) equals 10. The angle
# from atan two of 8 comma 6 is about 0.927295 radians.”
def example_11():
    """A map displacement is 6 m east and 8 m north. Use east as the positive real direction. Find radius and angle for z = 6 + 8i."""
    import math
    x, y = 6, 8
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.12  Signal components
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{(-4)^2+3^2}=5,\quad \theta=\mathrm{atan2}(3,-4)\approx 2.49809
# We say “The square root of (the square of negative 4 plus the square of 3) equals 5. The
# angle from atan two of 3 comma negative 4 is about 2.49809 radians.”
def example_12():
    """A detector reports two perpendicular signal components of −4 and 3 mV. Find radius and angle for z = -4 + 3i."""
    import math
    x, y = -4, 3
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.13  Screen displacement
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{5^2+(-12)^2}=13,\quad \theta=\mathrm{atan2}(-12,5)\approx -1.17601
# We say “The square root of (the square of 5 plus the square of negative 12) equals 13. The
# angle from atan two of negative 12 comma 5 is about negative 1.17601 radians.”
def example_13():
    """A cursor moves 5 pixels right and 12 down. Use positive upward for the imaginary axis. Find radius and angle for z = 5 − 12i."""
    import math
    x, y = 5, -12
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.14  Robot motion
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{(-2)^2+(-2)^2}\approx 2.82843,\quad \theta=\mathrm{atan2}(-2,-2)\approx -2.35619
# We say “The square root of (the square of negative 2 plus the square of negative 2) is
# about 2.82843. The angle from atan two of negative 2 comma negative 2 is about negative
# 2.35619 radians.”
def example_14():
    """A robot moves 2 m west and 2 m south. Measure angle from east. Find radius and angle for z = -2 − 2i."""
    import math
    x, y = -2, -2
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# %% 41.15  In-phase signal
# General notation  r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)
# We say “The radius is the square root of a squared plus b squared. For a nonzero point,
# theta is atan two of b comma a.”
# This example      r=\sqrt{4^2+0^2}=4,\quad \theta=\mathrm{atan2}(0,4)=0
# We say “The square root of (the square of 4 plus the square of 0) equals 4. The angle from
# atan two of 0 comma 4 equals 0 radians.”
def example_15():
    """A signal has a real amplitude of 4 V and zero quadrature amplitude. Find radius and angle for z = 4 + 0i."""
    import math
    x, y = 4, 0
    r = math.hypot(x, y)
    angle = math.atan2(y, x) if r else None
    result = [r, angle]
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'First quadrant',
     'question': 'Find radius and angle for z = 3 + 4i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{3^2+4^2}=5,\quad \theta=\mathrm{atan2}(4,3)\approx 0.927295",
     'reading': 'Z has real part 3 and imaginary part 4. Find its magnitude and argument.',
     'steps': ['Use the real part 3 horizontally and the imaginary coefficient 4 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is 3² + 4² = 9 + 16 = 25.',
               'The radius must be nonnegative. Its value is the square root of 25, approximately '
               '5.',
               'Use atan2(4, 3) to retain both signs. The signed angle from the positive real axis '
               'is 0.927295 radians, or 53.1301 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 5. The angle is about 0.927295 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers 3. Radius times sine recovers '
              '4.'},
 2: {'title': 'Second quadrant',
     'question': 'Find radius and angle for z = -3 + 4i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{(-3)^2+4^2}=5,\quad \theta=\mathrm{atan2}(4,-3)\approx 2.2143",
     'reading': 'Z has real part -3 and imaginary part 4. Find its magnitude and argument.',
     'steps': ['Use the real part -3 horizontally and the imaginary coefficient 4 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is (-3)² + 4² = 9 + 16 = 25.',
               'The radius must be nonnegative. Its value is the square root of 25, approximately '
               '5.',
               'Use atan2(4, -3) to retain both signs. The signed angle from the positive real '
               'axis is 2.2143 radians, or 126.87 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 5. The angle is about 2.2143 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers -3. Radius times sine recovers '
              '4.'},
 3: {'title': 'Third quadrant',
     'question': 'Find radius and angle for z = -3 − 4i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{(-3)^2+(-4)^2}=5,\quad \theta=\mathrm{atan2}(-4,-3)\approx -2.2143",
     'reading': 'Z has real part -3 and imaginary part -4. Find its magnitude and argument.',
     'steps': ['Use the real part -3 horizontally and the imaginary coefficient -4 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is (-3)² + (-4)² = 9 + 16 = 25.',
               'The radius must be nonnegative. Its value is the square root of 25, approximately '
               '5.',
               'Use atan2(-4, -3) to retain both signs. The signed angle from the positive real '
               'axis is -2.2143 radians, or -126.87 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 5. The angle is about -2.2143 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers -3. Radius times sine recovers '
              '-4.'},
 4: {'title': 'Fourth quadrant',
     'question': 'Find radius and angle for z = 3 − 4i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{3^2+(-4)^2}=5,\quad \theta=\mathrm{atan2}(-4,3)\approx -0.927295",
     'reading': 'Z has real part 3 and imaginary part -4. Find its magnitude and argument.',
     'steps': ['Use the real part 3 horizontally and the imaginary coefficient -4 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is 3² + (-4)² = 9 + 16 = 25.',
               'The radius must be nonnegative. Its value is the square root of 25, approximately '
               '5.',
               'Use atan2(-4, 3) to retain both signs. The signed angle from the positive real '
               'axis is -0.927295 radians, or -53.1301 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 5. The angle is about -0.927295 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers 3. Radius times sine recovers '
              '-4.'},
 5: {'title': 'Positive imaginary axis',
     'question': 'Find radius and angle for z = 0 + 2i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{0^2+2^2}=2,\quad \theta=\mathrm{atan2}(2,0)\approx 1.5708",
     'reading': 'Z has real part 0 and imaginary part 2. Find its magnitude and argument.',
     'steps': ['Use the real part 0 horizontally and the imaginary coefficient 2 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is 0² + 2² = 0 + 4 = 4.',
               'The radius must be nonnegative. Its value is the square root of 4, approximately '
               '2.',
               'Use atan2(2, 0) to retain both signs. The signed angle from the positive real axis '
               'is 1.5708 radians, or 90 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 2. The angle is about 1.5708 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers 0. Radius times sine recovers '
              '2.'},
 6: {'title': 'Negative imaginary axis',
     'question': 'Find radius and angle for z = 0 − 2i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{0^2+(-2)^2}=2,\quad \theta=\mathrm{atan2}(-2,0)\approx -1.5708",
     'reading': 'Z has real part 0 and imaginary part -2. Find its magnitude and argument.',
     'steps': ['Use the real part 0 horizontally and the imaginary coefficient -2 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is 0² + (-2)² = 0 + 4 = 4.',
               'The radius must be nonnegative. Its value is the square root of 4, approximately '
               '2.',
               'Use atan2(-2, 0) to retain both signs. The signed angle from the positive real '
               'axis is -1.5708 radians, or -90 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 2. The angle is about -1.5708 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers 0. Radius times sine recovers '
              '-2.'},
 7: {'title': 'Negative real axis',
     'question': 'Find radius and angle for z = -1 + 0i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{(-1)^2+0^2}=1,\quad \theta=\mathrm{atan2}(0,-1)\approx 3.14159",
     'reading': 'Z has real part -1 and imaginary part 0. Find its magnitude and argument.',
     'steps': ['Use the real part -1 horizontally and the imaginary coefficient 0 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is (-1)² + 0² = 1 + 0 = 1.',
               'The radius must be nonnegative. Its value is the square root of 1, approximately '
               '1.',
               'Use atan2(0, -1) to retain both signs. The signed angle from the positive real '
               'axis is 3.14159 radians, or 180 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 1. The angle is about 3.14159 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers -1. Radius times sine recovers '
              '0.'},
 8: {'title': 'The origin',
     'question': 'Find radius and angle for z = 0 + 0i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{0^2+0^2}=0,\quad \theta\ \mathrm{undefined}",
     'reading': 'Z has real part 0 and imaginary part 0. Find its magnitude and argument.',
     'steps': ['Use the real part 0 horizontally and the imaginary coefficient 0 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is 0² + 0² = 0 + 0 = 0.',
               'The radius must be nonnegative. Its value is the square root of 0, approximately '
               '0.',
               'A zero arrow has no direction. Every angle gives the same point when multiplied by '
               'radius zero. Use None in the code for this missing direction.'],
     'answer': 'The radius is about 0. The angle is undefined.',
     'check': 'Any angle gives zero in both coordinates when the radius is zero.'},
 9: {'title': 'Equal components',
     'question': 'Find radius and angle for z = 1 + 1i.',
     'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
     'substitution': r"r=\sqrt{1^2+1^2}\approx 1.41421,\quad \theta=\mathrm{atan2}(1,1)\approx 0.785398",
     'reading': 'Z has real part 1 and imaginary part 1. Find its magnitude and argument.',
     'steps': ['Use the real part 1 horizontally and the imaginary coefficient 1 vertically. The '
               'graph uses equal distances for one unit on both axes.',
               'Apply the Pythagorean theorem. The squared length is 1² + 1² = 1 + 1 = 2.',
               'The radius must be nonnegative. Its value is the square root of 2, approximately '
               '1.41421.',
               'Use atan2(1, 1) to retain both signs. The signed angle from the positive real axis '
               'is 0.785398 radians, or 45 degrees.',
               'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
               'Adding a full turn leaves the same endpoint.'],
     'answer': 'The radius is about 1.41421. The angle is about 0.785398 radians.',
     'check': 'Use unrounded values. Radius times cosine recovers 1. Radius times sine recovers '
              '1.'},
 10: {'title': 'Unit length',
      'question': 'Find radius and angle for z = 0.6 + 0.8i.',
      'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
      'substitution': r"r=\sqrt{0.6^2+0.8^2}=1,\quad \theta=\mathrm{atan2}(0.8,0.6)\approx 0.927295",
      'reading': 'Z has real part 0.6 and imaginary part 0.8. Find its magnitude and argument.',
      'steps': ['Use the real part 0.6 horizontally and the imaginary coefficient 0.8 vertically. '
                'The graph uses equal distances for one unit on both axes.',
                'Apply the Pythagorean theorem. The squared length is 0.6² + 0.8² = 0.36 + 0.64 = '
                '1.',
                'The radius must be nonnegative. Its value is the square root of 1, approximately '
                '1.',
                'Use atan2(0.8, 0.6) to retain both signs. The signed angle from the positive real '
                'axis is 0.927295 radians, or 53.1301 degrees.',
                'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
                'Adding a full turn leaves the same endpoint.'],
      'answer': 'The radius is about 1. The angle is about 0.927295 radians.',
      'check': 'Use unrounded values. Radius times cosine recovers 0.6. Radius times sine recovers '
               '0.8.'},
 11: {'title': 'Map displacement',
      'question': 'A map displacement is 6 m east and 8 m north. Use east as the positive real '
                  'direction. Find radius and angle for z = 6 + 8i.',
      'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
      'substitution': r"r=\sqrt{6^2+8^2}=10,\quad \theta=\mathrm{atan2}(8,6)\approx 0.927295",
      'reading': 'Z has real part 6 and imaginary part 8. Find its magnitude and argument.',
      'steps': ['Use the real part 6 horizontally and the imaginary coefficient 8 vertically. The '
                'graph uses equal distances for one unit on both axes.',
                'Apply the Pythagorean theorem. The squared length is 6² + 8² = 36 + 64 = 100.',
                'The radius must be nonnegative. Its value is the square root of 100, '
                'approximately 10.',
                'Use atan2(8, 6) to retain both signs. The signed angle from the positive real '
                'axis is 0.927295 radians, or 53.1301 degrees.',
                'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
                'Adding a full turn leaves the same endpoint.'],
      'answer': 'The radius is about 10 m. The angle is about 0.927295 radians.',
      'check': 'Use unrounded values. Radius times cosine recovers 6. Radius times sine recovers '
               '8.'},
 12: {'title': 'Signal components',
      'question': 'A detector reports two perpendicular signal components of −4 and 3 mV. Find '
                  'radius and angle for z = -4 + 3i.',
      'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
      'substitution': r"r=\sqrt{(-4)^2+3^2}=5,\quad \theta=\mathrm{atan2}(3,-4)\approx 2.49809",
      'reading': 'Z has real part -4 and imaginary part 3. Find its magnitude and argument.',
      'steps': ['Use the real part -4 horizontally and the imaginary coefficient 3 vertically. The '
                'graph uses equal distances for one unit on both axes.',
                'Apply the Pythagorean theorem. The squared length is (-4)² + 3² = 16 + 9 = 25.',
                'The radius must be nonnegative. Its value is the square root of 25, approximately '
                '5.',
                'Use atan2(3, -4) to retain both signs. The signed angle from the positive real '
                'axis is 2.49809 radians, or 143.13 degrees.',
                'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
                'Adding a full turn leaves the same endpoint.'],
      'answer': 'The radius is about 5 mV. The angle is about 2.49809 radians.',
      'check': 'Use unrounded values. Radius times cosine recovers -4. Radius times sine recovers '
               '3.'},
 13: {'title': 'Screen displacement',
      'question': 'A cursor moves 5 pixels right and 12 down. Use positive upward for the '
                  'imaginary axis. Find radius and angle for z = 5 − 12i.',
      'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
      'substitution': r"r=\sqrt{5^2+(-12)^2}=13,\quad \theta=\mathrm{atan2}(-12,5)\approx -1.17601",
      'reading': 'Z has real part 5 and imaginary part -12. Find its magnitude and argument.',
      'steps': ['Use the real part 5 horizontally and the imaginary coefficient -12 vertically. '
                'The graph uses equal distances for one unit on both axes.',
                'Apply the Pythagorean theorem. The squared length is 5² + (-12)² = 25 + 144 = '
                '169.',
                'The radius must be nonnegative. Its value is the square root of 169, '
                'approximately 13.',
                'Use atan2(-12, 5) to retain both signs. The signed angle from the positive real '
                'axis is -1.17601 radians, or -67.3801 degrees.',
                'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
                'Adding a full turn leaves the same endpoint.'],
      'answer': 'The radius is about 13 pixels. The angle is about -1.17601 radians.',
      'check': 'Use unrounded values. Radius times cosine recovers 5. Radius times sine recovers '
               '-12.'},
 14: {'title': 'Robot motion',
      'question': 'A robot moves 2 m west and 2 m south. Measure angle from east. Find radius and '
                  'angle for z = -2 − 2i.',
      'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
      'substitution': r"r=\sqrt{(-2)^2+(-2)^2}\approx 2.82843,\quad \theta=\mathrm{atan2}(-2,-2)\approx -2.35619",
      'reading': 'Z has real part -2 and imaginary part -2. Find its magnitude and argument.',
      'steps': ['Use the real part -2 horizontally and the imaginary coefficient -2 vertically. '
                'The graph uses equal distances for one unit on both axes.',
                'Apply the Pythagorean theorem. The squared length is (-2)² + (-2)² = 4 + 4 = 8.',
                'The radius must be nonnegative. Its value is the square root of 8, approximately '
                '2.82843.',
                'Use atan2(-2, -2) to retain both signs. The signed angle from the positive real '
                'axis is -2.35619 radians, or -135 degrees.',
                'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
                'Adding a full turn leaves the same endpoint.'],
      'answer': 'The radius is about 2.82843 m. The angle is about -2.35619 radians.',
      'check': 'Use unrounded values. Radius times cosine recovers -2. Radius times sine recovers '
               '-2.'},
 15: {'title': 'In-phase signal',
      'question': 'A signal has a real amplitude of 4 V and zero quadrature amplitude. Find radius '
                  'and angle for z = 4 + 0i.',
      'notation': r"r=\sqrt{a^2+b^2},\quad \theta=\mathrm{atan2}(b,a)",
      'substitution': r"r=\sqrt{4^2+0^2}=4,\quad \theta=\mathrm{atan2}(0,4)=0",
      'reading': 'Z has real part 4 and imaginary part 0. Find its magnitude and argument.',
      'steps': ['Use the real part 4 horizontally and the imaginary coefficient 0 vertically. The '
                'graph uses equal distances for one unit on both axes.',
                'Apply the Pythagorean theorem. The squared length is 4² + 0² = 16 + 0 = 16.',
                'The radius must be nonnegative. Its value is the square root of 16, approximately '
                '4.',
                'Use atan2(0, 4) to retain both signs. The signed angle from the positive real '
                'axis is 0 radians, or 0 degrees.',
                'A positive angle rotates counterclockwise. A negative angle rotates clockwise. '
                'Adding a full turn leaves the same endpoint.'],
      'answer': 'The radius is about 4 V. The angle is about 0 radians.',
      'check': 'Use unrounded values. Radius times cosine recovers 4. Radius times sine recovers '
               '0.'}}

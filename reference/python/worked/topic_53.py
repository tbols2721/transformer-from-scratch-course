"""53   Sampling a periodic function

General notation
We say “Y of t equals m plus a times the sine of the quantity two pi times t divided by T plus phi.”

This example
We say “y of t equals sine of two pi t over 4. At 1 the value is 1. At 2 it is zero.”

OpenStax, Algebra and Trigonometry 2e, §8.1  Graphs of the sine and cosine functions
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/8-1-graphs-of-the-sine-and-cosine-functions"

CARD_NOTATION = (
    r"y(t)=m+a\sin(2\pi t/T+\phi)",
    r"y(t)=\sin(2\pi t/4),\quad y(1)=1,\quad y(2)=0",
)


# %% 53.01  One sample per quarter
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=4k/4,\quad y_k=0+1\sin(2\pi k/4),\quad 0\leq k\leq 4
# We say “Time at sample k is 4 times k over 4. Y sub k equals 0 plus 1 times the sine of (2
# pi k over 4). Use k from 0 through 4.”
def example_01():
    """Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 4 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 1, 4, 4, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.02  Eight equal intervals
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=4k/8,\quad y_k=0+1\sin(2\pi k/8),\quad 0\leq k\leq 8
# We say “Time at sample k is 4 times k over 8. Y sub k equals 0 plus 1 times the sine of (2
# pi k over 8). Use k from 0 through 8.”
def example_02():
    """Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 8 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 1, 4, 8, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.03  Missing the peaks
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=4k/2,\quad y_k=0+1\sin(2\pi k/2),\quad 0\leq k\leq 2
# We say “Time at sample k is 4 times k over 2. Y sub k equals 0 plus 1 times the sine of (2
# pi k over 2). Use k from 0 through 2.”
def example_03():
    """Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 2 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 1, 4, 2, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.04  A whole cycle per step
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=4k/1,\quad y_k=0+1\sin(2\pi k/1),\quad 0\leq k\leq 1
# We say “Time at sample k is 4 times k over 1. Y sub k equals 0 plus 1 times the sine of (2
# pi k over 1). Use k from 0 through 1.”
def example_04():
    """Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 1 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 1, 4, 1, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.05  Starting at the crest
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=4k/2,\quad y_k=0+1\sin(2\pi k/2+1\pi/2),\quad 0\leq k\leq 2
# We say “Time at sample k is 4 times k over 2. Y sub k equals 0 plus 1 times the sine of (2
# pi k over 2 plus 1 pi over 2). Use k from 0 through 2.”
def example_05():
    """Sample y = 0 + 1 sin(2πt/4 + 1π/2) using 2 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 1, 4, 2, 1
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.06  Double the amplitude
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=4k/4,\quad y_k=0+2\sin(2\pi k/4),\quad 0\leq k\leq 4
# We say “Time at sample k is 4 times k over 4. Y sub k equals 0 plus 2 times the sine of (2
# pi k over 4). Use k from 0 through 4.”
def example_06():
    """Sample y = 0 + 2 sin(2πt/4 + 0π/2) using 4 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 2, 4, 4, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.07  Raise the midline
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=4k/8,\quad y_k=3+1\sin(2\pi k/8),\quad 0\leq k\leq 8
# We say “Time at sample k is 4 times k over 8. Y sub k equals 3 plus 1 times the sine of (2
# pi k over 8). Use k from 0 through 8.”
def example_07():
    """Sample y = 3 + 1 sin(2πt/4 + 0π/2) using 8 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 3, 1, 4, 8, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.08  A short period
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=2k/8,\quad y_k=0+1\sin(2\pi k/8),\quad 0\leq k\leq 8
# We say “Time at sample k is 2 times k over 8. Y sub k equals 0 plus 1 times the sine of (2
# pi k over 8). Use k from 0 through 8.”
def example_08():
    """Sample y = 0 + 1 sin(2πt/2 + 0π/2) using 8 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 1, 2, 8, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.09  Start at a trough
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=8k/4,\quad y_k=0+1\sin(2\pi k/4+(-1)\pi/2),\quad 0\leq k\leq 4
# We say “Time at sample k is 8 times k over 4. Y sub k equals 0 plus 1 times the sine of (2
# pi k over 4 plus negative 1 pi over 2). Use k from 0 through 4.”
def example_09():
    """Sample y = 0 + 1 sin(2πt/8 + (-1)π/2) using 4 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 1, 8, 4, -1
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.10  Three intervals per cycle
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=3k/3,\quad y_k=0+2\sin(2\pi k/3),\quad 0\leq k\leq 3
# We say “Time at sample k is 3 times k over 3. Y sub k equals 0 plus 2 times the sine of (2
# pi k over 3). Use k from 0 through 3.”
def example_10():
    """Sample y = 0 + 2 sin(2πt/3 + 0π/2) using 3 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 0, 2, 3, 3, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.11  One model day
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=24k/8,\quad y_k=20+4\sin(2\pi k/8+(-1)\pi/2),\quad 0\leq k\leq 8
# We say “Time at sample k is 24 times k over 8. Y sub k equals 20 plus 4 times the sine of
# (2 pi k over 8 plus negative 1 pi over 2). Use k from 0 through 8.”
def example_11():
    """Model a daily temperature cycle in hours and °C. Sample y = 20 + 4 sin(2πt/24 + (-1)π/2) using 8 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 20, 4, 24, 8, -1
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.12  Water level
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=12k/4,\quad y_k=2+1\sin(2\pi k/4),\quad 0\leq k\leq 4
# We say “Time at sample k is 12 times k over 4. Y sub k equals 2 plus 1 times the sine of
# (2 pi k over 4). Use k from 0 through 4.”
def example_12():
    """Model a 12-hour water-level cycle in meters. Sample y = 2 + 1 sin(2πt/12 + 0π/2) using 4 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 2, 1, 12, 4, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.13  Server load
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=60k/2,\quad y_k=100+20\sin(2\pi k/2),\quad 0\leq k\leq 2
# We say “Time at sample k is 60 times k over 2. Y sub k equals 100 plus 20 times the sine
# of (2 pi k over 2). Use k from 0 through 2.”
def example_13():
    """A toy workload varies around 100 W every minute. Sample y = 100 + 20 sin(2πt/60 + 0π/2) using 2 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 100, 20, 60, 2, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.14  Gauge oscillation
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=20k/8,\quad y_k=50+10\sin(2\pi k/8+1\pi/2),\quad 0\leq k\leq 8
# We say “Time at sample k is 20 times k over 8. Y sub k equals 50 plus 10 times the sine of
# (2 pi k over 8 plus 1 pi over 2). Use k from 0 through 8.”
def example_14():
    """A level gauge oscillates around 50% every 20 s. Sample y = 50 + 10 sin(2πt/20 + 1π/2) using 8 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 50, 10, 20, 8, 1
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# %% 53.15  Motion readings
# General notation  t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)
# We say “Time t sub k is k T over N. Sample y sub k is m plus a times the sine of the
# quantity two pi k over N plus phi.”
# This example      t_k=10k/5,\quad y_k=5+2\sin(2\pi k/5),\quad 0\leq k\leq 5
# We say “Time at sample k is 10 times k over 5. Y sub k equals 5 plus 2 times the sine of
# (2 pi k over 5). Use k from 0 through 5.”
def example_15():
    """A float moves up and down around a height of 5 cm every 10 s. Sample y = 5 + 2 sin(2πt/10 + 0π/2) using 5 equal intervals over one cycle."""
    import math
    m, a, T, s, q = 5, 2, 10, 5, 0
    step = T / s
    result = []
    for k in range(s + 1):
        angle = 2*math.pi*k*step/T + q*math.pi/2
        result.append(m + a*math.sin(angle))
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'One sample per quarter',
     'question': 'Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 4 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=4k/4,\quad y_k=0+1\sin(2\pi k/4),\quad 0\leq k\leq 4",
     'reading': 'The midline is 0, amplitude 1, period 4 and starting phase 0 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -1 through 1. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 4 / 4 ≈ 1. Include both '
               'endpoints to get 5 samples.',
               'Start at t = 0 with y = 0. At t = 1, advance the phase by 2π/4 radians. The new '
               'reading is approximately 1.',
               'Repeat without rounding the step. The readings are approximately [0, 1, 0, -1, 0]. '
               'Mark each as a dot.',
               'Follow the dashed connection between readings. Both extremes appear in the sample. '
               'The dashed straight segments still miss curvature.'],
     'answer': 'The sampled range runs from about -1 to 1. The model range is -1 to 1.',
     'check': 'The first and last readings both equal 0 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 2: {'title': 'Eight equal intervals',
     'question': 'Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 8 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=4k/8,\quad y_k=0+1\sin(2\pi k/8),\quad 0\leq k\leq 8",
     'reading': 'The midline is 0, amplitude 1, period 4 and starting phase 0 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -1 through 1. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 4 / 8 ≈ 0.5. Include both '
               'endpoints to get 9 samples.',
               'Start at t = 0 with y = 0. At t = 0.5, advance the phase by 2π/8 radians. The new '
               'reading is approximately 0.707107.',
               'Repeat without rounding the step. The readings are approximately [0, 0.707107, 1, '
               '0.707107, 0, -0.707107, -1, -0.707107, 0]. Mark each as a dot.',
               'Follow the dashed connection between readings. Both extremes appear in the sample. '
               'The dashed straight segments still miss curvature.'],
     'answer': 'The sampled range runs from about -1 to 1. The model range is -1 to 1.',
     'check': 'The first and last readings both equal 0 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 3: {'title': 'Missing the peaks',
     'question': 'Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 2 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=4k/2,\quad y_k=0+1\sin(2\pi k/2),\quad 0\leq k\leq 2",
     'reading': 'The midline is 0, amplitude 1, period 4 and starting phase 0 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -1 through 1. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 4 / 2 ≈ 2. Include both '
               'endpoints to get 3 samples.',
               'Start at t = 0 with y = 0. At t = 2, advance the phase by 2π/2 radians. The new '
               'reading is approximately 0.',
               'Repeat without rounding the step. The readings are approximately [0, 0, 0]. Mark '
               'each as a dot.',
               'Follow the dashed connection between readings. All readings coincide. A flat '
               'sampled trace hides the wave.'],
     'answer': 'The sampled range runs from about 0 to 0. The model range is -1 to 1.',
     'check': 'The first and last readings both equal 0 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 4: {'title': 'A whole cycle per step',
     'question': 'Sample y = 0 + 1 sin(2πt/4 + 0π/2) using 1 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=4k/1,\quad y_k=0+1\sin(2\pi k/1),\quad 0\leq k\leq 1",
     'reading': 'The midline is 0, amplitude 1, period 4 and starting phase 0 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -1 through 1. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 4 / 1 ≈ 4. Include both '
               'endpoints to get 2 samples.',
               'Start at t = 0 with y = 0. At t = 4, advance the phase by 2π/1 radians. The new '
               'reading is approximately 0.',
               'Repeat without rounding the step. The readings are approximately [0, 0]. Mark each '
               'as a dot.',
               'Follow the dashed connection between readings. All readings coincide. A flat '
               'sampled trace hides the wave.'],
     'answer': 'The sampled range runs from about 0 to 0. The model range is -1 to 1.',
     'check': 'The first and last readings both equal 0 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 5: {'title': 'Starting at the crest',
     'question': 'Sample y = 0 + 1 sin(2πt/4 + 1π/2) using 2 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=4k/2,\quad y_k=0+1\sin(2\pi k/2+1\pi/2),\quad 0\leq k\leq 2",
     'reading': 'The midline is 0, amplitude 1, period 4 and starting phase 1 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -1 through 1. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 4 / 2 ≈ 2. Include both '
               'endpoints to get 3 samples.',
               'Start at t = 0 with y = 1. At t = 2, advance the phase by 2π/2 radians. The new '
               'reading is approximately -1.',
               'Repeat without rounding the step. The readings are approximately [1, -1, 1]. Mark '
               'each as a dot.',
               'Follow the dashed connection between readings. Both extremes appear in the sample. '
               'The dashed straight segments still miss curvature.'],
     'answer': 'The sampled range runs from about -1 to 1. The model range is -1 to 1.',
     'check': 'The first and last readings both equal 1 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 6: {'title': 'Double the amplitude',
     'question': 'Sample y = 0 + 2 sin(2πt/4 + 0π/2) using 4 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=4k/4,\quad y_k=0+2\sin(2\pi k/4),\quad 0\leq k\leq 4",
     'reading': 'The midline is 0, amplitude 2, period 4 and starting phase 0 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -2 through 2. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 4 / 4 ≈ 1. Include both '
               'endpoints to get 5 samples.',
               'Start at t = 0 with y = 0. At t = 1, advance the phase by 2π/4 radians. The new '
               'reading is approximately 2.',
               'Repeat without rounding the step. The readings are approximately [0, 2, 0, -2, 0]. '
               'Mark each as a dot.',
               'Follow the dashed connection between readings. Both extremes appear in the sample. '
               'The dashed straight segments still miss curvature.'],
     'answer': 'The sampled range runs from about -2 to 2. The model range is -2 to 2.',
     'check': 'The first and last readings both equal 0 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 7: {'title': 'Raise the midline',
     'question': 'Sample y = 3 + 1 sin(2πt/4 + 0π/2) using 8 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=4k/8,\quad y_k=3+1\sin(2\pi k/8),\quad 0\leq k\leq 8",
     'reading': 'The midline is 3, amplitude 1, period 4 and starting phase 0 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include 2 through 4. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 4 / 8 ≈ 0.5. Include both '
               'endpoints to get 9 samples.',
               'Start at t = 0 with y = 3. At t = 0.5, advance the phase by 2π/8 radians. The new '
               'reading is approximately 3.70711.',
               'Repeat without rounding the step. The readings are approximately [3, 3.70711, 4, '
               '3.70711, 3, 2.29289, 2, 2.29289, 3]. Mark each as a dot.',
               'Follow the dashed connection between readings. Both extremes appear in the sample. '
               'The dashed straight segments still miss curvature.'],
     'answer': 'The sampled range runs from about 2 to 4. The model range is 2 to 4.',
     'check': 'The first and last readings both equal 3 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 8: {'title': 'A short period',
     'question': 'Sample y = 0 + 1 sin(2πt/2 + 0π/2) using 8 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=2k/8,\quad y_k=0+1\sin(2\pi k/8),\quad 0\leq k\leq 8",
     'reading': 'The midline is 0, amplitude 1, period 2 and starting phase 0 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -1 through 1. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 2 / 8 ≈ 0.25. Include both '
               'endpoints to get 9 samples.',
               'Start at t = 0 with y = 0. At t = 0.25, advance the phase by 2π/8 radians. The new '
               'reading is approximately 0.707107.',
               'Repeat without rounding the step. The readings are approximately [0, 0.707107, 1, '
               '0.707107, 0, -0.707107, -1, -0.707107, 0]. Mark each as a dot.',
               'Follow the dashed connection between readings. Both extremes appear in the sample. '
               'The dashed straight segments still miss curvature.'],
     'answer': 'The sampled range runs from about -1 to 1. The model range is -1 to 1.',
     'check': 'The first and last readings both equal 0 within rounding. The gap is one full turn. '
              'Count the shared endpoint only once across adjacent cycles.'},
 9: {'title': 'Start at a trough',
     'question': 'Sample y = 0 + 1 sin(2πt/8 + (-1)π/2) using 4 equal intervals over one cycle.',
     'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
     'substitution': r"t_k=8k/4,\quad y_k=0+1\sin(2\pi k/4+(-1)\pi/2),\quad 0\leq k\leq 4",
     'reading': 'The midline is 0, amplitude 1, period 8 and starting phase -1 quarter turns.',
     'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
               'to 1. Set the vertical window to include -1 through 1. The teal curve shows the '
               'model.',
               'Divide the period by the interval count. The step is 8 / 4 ≈ 2. Include both '
               'endpoints to get 5 samples.',
               'Start at t = 0 with y = -1. At t = 2, advance the phase by 2π/4 radians. The new '
               'reading is approximately 0.',
               'Repeat without rounding the step. The readings are approximately [-1, 0, 1, 0, '
               '-1]. Mark each as a dot.',
               'Follow the dashed connection between readings. Both extremes appear in the sample. '
               'The dashed straight segments still miss curvature.'],
     'answer': 'The sampled range runs from about -1 to 1. The model range is -1 to 1.',
     'check': 'The first and last readings both equal -1 within rounding. The gap is one full '
              'turn. Count the shared endpoint only once across adjacent cycles.'},
 10: {'title': 'Three intervals per cycle',
      'question': 'Sample y = 0 + 2 sin(2πt/3 + 0π/2) using 3 equal intervals over one cycle.',
      'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
      'substitution': r"t_k=3k/3,\quad y_k=0+2\sin(2\pi k/3),\quad 0\leq k\leq 3",
      'reading': 'The midline is 0, amplitude 2, period 3 and starting phase 0 quarter turns.',
      'steps': ['Put t on the horizontal axis and y on the vertical axis. The sine ranges from −1 '
                'to 1. Set the vertical window to include -2 through 2. The teal curve shows the '
                'model.',
                'Divide the period by the interval count. The step is 3 / 3 ≈ 1. Include both '
                'endpoints to get 4 samples.',
                'Start at t = 0 with y = 0. At t = 1, advance the phase by 2π/3 radians. The new '
                'reading is approximately 1.73205.',
                'Repeat without rounding the step. The readings are approximately [0, 1.73205, '
                '-1.73205, 0]. Mark each as a dot.',
                'Follow the dashed connection between readings. The dots miss at least one '
                'extreme. Increase the sampling rate to see more of the curve.'],
      'answer': 'The sampled range runs from about -1.73205 to 1.73205. The model range is -2 to '
                '2.',
      'check': 'The first and last readings both equal 0 within rounding. The gap is one full '
               'turn. Count the shared endpoint only once across adjacent cycles.'},
 11: {'title': 'One model day',
      'question': 'Model a daily temperature cycle in hours and °C. Sample y = 20 + 4 sin(2πt/24 + '
                  '(-1)π/2) using 8 equal intervals over one cycle.',
      'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
      'substitution': r"t_k=24k/8,\quad y_k=20+4\sin(2\pi k/8+(-1)\pi/2),\quad 0\leq k\leq 8",
      'reading': 'The midline is 20, amplitude 4, period 24 and starting phase -1 quarter turns.',
      'steps': ['Put time (h) on the horizontal axis and temp. (°C) on the vertical axis. The sine '
                'ranges from −1 to 1. Set the vertical window to include 16 through 24. The teal '
                'curve shows the model.',
                'Divide the period by the interval count. The step is 24 / 8 ≈ 3. Include both '
                'endpoints to get 9 samples.',
                'Start at t = 0 with y = 16. At t = 3, advance the phase by 2π/8 radians. The new '
                'reading is approximately 17.1716.',
                'Repeat without rounding the step. The readings are approximately [16, 17.1716, '
                '20, 22.8284, 24, 22.8284, 20, 17.1716, 16]. Mark each as a dot.',
                'Follow the dashed connection between readings. Both extremes appear in the '
                'sample. The dashed straight segments still miss curvature.'],
      'answer': 'The sampled range runs from about 16 to 24. The model range is 16 to 24.',
      'check': 'The first and last readings both equal 16 within rounding. The gap is one full '
               'turn. Count the shared endpoint only once across adjacent cycles.'},
 12: {'title': 'Water level',
      'question': 'Model a 12-hour water-level cycle in meters. Sample y = 2 + 1 sin(2πt/12 + '
                  '0π/2) using 4 equal intervals over one cycle.',
      'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
      'substitution': r"t_k=12k/4,\quad y_k=2+1\sin(2\pi k/4),\quad 0\leq k\leq 4",
      'reading': 'The midline is 2, amplitude 1, period 12 and starting phase 0 quarter turns.',
      'steps': ['Put time (h) on the horizontal axis and height (m) on the vertical axis. The sine '
                'ranges from −1 to 1. Set the vertical window to include 1 through 3. The teal '
                'curve shows the model.',
                'Divide the period by the interval count. The step is 12 / 4 ≈ 3. Include both '
                'endpoints to get 5 samples.',
                'Start at t = 0 with y = 2. At t = 3, advance the phase by 2π/4 radians. The new '
                'reading is approximately 3.',
                'Repeat without rounding the step. The readings are approximately [2, 3, 2, 1, 2]. '
                'Mark each as a dot.',
                'Follow the dashed connection between readings. Both extremes appear in the '
                'sample. The dashed straight segments still miss curvature.'],
      'answer': 'The sampled range runs from about 1 to 3. The model range is 1 to 3.',
      'check': 'The first and last readings both equal 2 within rounding. The gap is one full '
               'turn. Count the shared endpoint only once across adjacent cycles.'},
 13: {'title': 'Server load',
      'question': 'A toy workload varies around 100 W every minute. Sample y = 100 + 20 sin(2πt/60 '
                  '+ 0π/2) using 2 equal intervals over one cycle.',
      'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
      'substitution': r"t_k=60k/2,\quad y_k=100+20\sin(2\pi k/2),\quad 0\leq k\leq 2",
      'reading': 'The midline is 100, amplitude 20, period 60 and starting phase 0 quarter turns.',
      'steps': ['Put time (s) on the horizontal axis and load (W) on the vertical axis. The sine '
                'ranges from −1 to 1. Set the vertical window to include 80 through 120. The teal '
                'curve shows the model.',
                'Divide the period by the interval count. The step is 60 / 2 ≈ 30. Include both '
                'endpoints to get 3 samples.',
                'Start at t = 0 with y = 100. At t = 30, advance the phase by 2π/2 radians. The '
                'new reading is approximately 100.',
                'Repeat without rounding the step. The readings are approximately [100, 100, 100]. '
                'Mark each as a dot.',
                'Follow the dashed connection between readings. All readings coincide. A flat '
                'sampled trace hides the wave.'],
      'answer': 'The sampled range runs from about 100 to 100. The model range is 80 to 120.',
      'check': 'The first and last readings both equal 100 within rounding. The gap is one full '
               'turn. Count the shared endpoint only once across adjacent cycles.'},
 14: {'title': 'Gauge oscillation',
      'question': 'A level gauge oscillates around 50% every 20 s. Sample y = 50 + 10 sin(2πt/20 + '
                  '1π/2) using 8 equal intervals over one cycle.',
      'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
      'substitution': r"t_k=20k/8,\quad y_k=50+10\sin(2\pi k/8+1\pi/2),\quad 0\leq k\leq 8",
      'reading': 'The midline is 50, amplitude 10, period 20 and starting phase 1 quarter turns.',
      'steps': ['Put time (s) on the horizontal axis and level (%) on the vertical axis. The sine '
                'ranges from −1 to 1. Set the vertical window to include 40 through 60. The teal '
                'curve shows the model.',
                'Divide the period by the interval count. The step is 20 / 8 ≈ 2.5. Include both '
                'endpoints to get 9 samples.',
                'Start at t = 0 with y = 60. At t = 2.5, advance the phase by 2π/8 radians. The '
                'new reading is approximately 57.0711.',
                'Repeat without rounding the step. The readings are approximately [60, 57.0711, '
                '50, 42.9289, 40, 42.9289, 50, 57.0711, 60]. Mark each as a dot.',
                'Follow the dashed connection between readings. Both extremes appear in the '
                'sample. The dashed straight segments still miss curvature.'],
      'answer': 'The sampled range runs from about 40 to 60. The model range is 40 to 60.',
      'check': 'The first and last readings both equal 60 within rounding. The gap is one full '
               'turn. Count the shared endpoint only once across adjacent cycles.'},
 15: {'title': 'Motion readings',
      'question': 'A float moves up and down around a height of 5 cm every 10 s. Sample y = 5 + 2 '
                  'sin(2πt/10 + 0π/2) using 5 equal intervals over one cycle.',
      'notation': r"t_k=kT/N,\quad y_k=m+a\sin(2\pi k/N+\phi)",
      'substitution': r"t_k=10k/5,\quad y_k=5+2\sin(2\pi k/5),\quad 0\leq k\leq 5",
      'reading': 'The midline is 5, amplitude 2, period 10 and starting phase 0 quarter turns.',
      'steps': ['Put time (s) on the horizontal axis and height (cm) on the vertical axis. The '
                'sine ranges from −1 to 1. Set the vertical window to include 3 through 7. The '
                'teal curve shows the model.',
                'Divide the period by the interval count. The step is 10 / 5 ≈ 2. Include both '
                'endpoints to get 6 samples.',
                'Start at t = 0 with y = 5. At t = 2, advance the phase by 2π/5 radians. The new '
                'reading is approximately 6.90211.',
                'Repeat without rounding the step. The readings are approximately [5, 6.90211, '
                '6.17557, 3.82443, 3.09789, 5]. Mark each as a dot.',
                'Follow the dashed connection between readings. The dots miss at least one '
                'extreme. Increase the sampling rate to see more of the curve.'],
      'answer': 'The sampled range runs from about 3.09789 to 6.90211. The model range is 3 to 7.',
      'check': 'The first and last readings both equal 5 within rounding. The gap is one full '
               'turn. Count the shared endpoint only once across adjacent cycles.'}}

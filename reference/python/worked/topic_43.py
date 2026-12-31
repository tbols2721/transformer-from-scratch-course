"""43   Coordinates and axis scales

General notation
We say “Point P has x-coordinate x and y-coordinate y. Read the horizontal coordinate first.”

This example
We say “P is (3, 2). Start at (0, 0), move to (3, 0), then move to (3, 2).”

OpenStax, Algebra and Trigonometry 2e, §2.1  The rectangular coordinate systems and graphs
"""

SOURCE = "https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-1-the-rectangular-coordinate-systems-and-graphs"

CARD_NOTATION = (
    r"P=(x,y)",
    r"P=(3,2),\quad (0,0)\to (3,0)\to (3,2)",
)


# %% 43.01  Both coordinates positive
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(3,2),\quad (n_x,n_y)=\left(\frac{3}{1},\frac{2}{1}\right)=(3,2)
# We say “The point is (3, 2). Move 3 divided by 1 tick intervals horizontally and 2 divided
# by 1 vertically. The signed counts are (3, 2).”
def example_01():
    """Mark (3, 2). Use tick intervals of 1 across and 1 vertically."""
    x, y = 3, 2
    dx, dy = 1, 1
    result = (x / dx, y / dy)
    return result


# %% 43.02  Upper left
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(-2,3),\quad (n_x,n_y)=\left(\frac{-2}{1},\frac{3}{1}\right)=(-2,3)
# We say “The point is (negative 2, 3). Move negative 2 divided by 1 tick intervals
# horizontally and 3 divided by 1 vertically. The signed counts are (negative 2, 3).”
def example_02():
    """Mark (-2, 3). Use tick intervals of 1 across and 1 vertically."""
    x, y = -2, 3
    dx, dy = 1, 1
    result = (x / dx, y / dy)
    return result


# %% 43.03  Lower left
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(-3,-2),\quad (n_x,n_y)=\left(\frac{-3}{1},\frac{-2}{1}\right)=(-3,-2)
# We say “The point is (negative 3, negative 2). Move negative 3 divided by 1 tick intervals
# horizontally and negative 2 divided by 1 vertically. The signed counts are (negative 3,
# negative 2).”
def example_03():
    """Mark (-3, -2). Use tick intervals of 1 across and 1 vertically."""
    x, y = -3, -2
    dx, dy = 1, 1
    result = (x / dx, y / dy)
    return result


# %% 43.04  Lower right
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(2,-3),\quad (n_x,n_y)=\left(\frac{2}{1},\frac{-3}{1}\right)=(2,-3)
# We say “The point is (2, negative 3). Move 2 divided by 1 tick intervals horizontally and
# negative 3 divided by 1 vertically. The signed counts are (2, negative 3).”
def example_04():
    """Mark (2, -3). Use tick intervals of 1 across and 1 vertically."""
    x, y = 2, -3
    dx, dy = 1, 1
    result = (x / dx, y / dy)
    return result


# %% 43.05  A point on the vertical axis
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(0,4),\quad (n_x,n_y)=\left(\frac{0}{1},\frac{4}{2}\right)=(0,2)
# We say “The point is (0, 4). Move 0 divided by 1 tick intervals horizontally and 4 divided
# by 2 vertically. The signed counts are (0, 2).”
def example_05():
    """Mark (0, 4). Use tick intervals of 1 across and 2 vertically."""
    x, y = 0, 4
    dx, dy = 1, 2
    result = (x / dx, y / dy)
    return result


# %% 43.06  A point on the horizontal axis
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(-8,0),\quad (n_x,n_y)=\left(\frac{-8}{2},\frac{0}{1}\right)=(-4,0)
# We say “The point is (negative 8, 0). Move negative 8 divided by 2 tick intervals
# horizontally and 0 divided by 1 vertically. The signed counts are (negative 4, 0).”
def example_06():
    """Mark (-8, 0). Use tick intervals of 2 across and 1 vertically."""
    x, y = -8, 0
    dx, dy = 2, 1
    result = (x / dx, y / dy)
    return result


# %% 43.07  The origin
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(0,0),\quad (n_x,n_y)=\left(\frac{0}{1},\frac{0}{1}\right)=(0,0)
# We say “The point is (0, 0). Move 0 divided by 1 tick intervals horizontally and 0 divided
# by 1 vertically. The signed counts are (0, 0).”
def example_07():
    """Mark (0, 0). Use tick intervals of 1 across and 1 vertically."""
    x, y = 0, 0
    dx, dy = 1, 1
    result = (x / dx, y / dy)
    return result


# %% 43.08  Half-unit ticks
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(1.5,-1),\quad (n_x,n_y)=\left(\frac{1.5}{0.5},\frac{-1}{0.5}\right)=(3,-2)
# We say “The point is (1.5, negative 1). Move 1.5 divided by 0.5 tick intervals
# horizontally and negative 1 divided by 0.5 vertically. The signed counts are (3, negative
# 2).”
def example_08():
    """Mark (1.5, -1). Use tick intervals of 0.5 across and 0.5 vertically."""
    x, y = 1.5, -1
    dx, dy = 0.5, 0.5
    result = (x / dx, y / dy)
    return result


# %% 43.09  Different tick sizes
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(30,2),\quad (n_x,n_y)=\left(\frac{30}{10},\frac{2}{1}\right)=(3,2)
# We say “The point is (30, 2). Move 30 divided by 10 tick intervals horizontally and 2
# divided by 1 vertically. The signed counts are (3, 2).”
def example_09():
    """Mark (30, 2). Use tick intervals of 10 across and 1 vertically."""
    x, y = 30, 2
    dx, dy = 10, 1
    result = (x / dx, y / dy)
    return result


# %% 43.10  A large vertical scale
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(-5,40),\quad (n_x,n_y)=\left(\frac{-5}{5},\frac{40}{10}\right)=(-1,4)
# We say “The point is (negative 5, 40). Move negative 5 divided by 5 tick intervals
# horizontally and 40 divided by 10 vertically. The signed counts are (negative 1, 4).”
def example_10():
    """Mark (-5, 40). Use tick intervals of 5 across and 10 vertically."""
    x, y = -5, 40
    dx, dy = 5, 10
    result = (x / dx, y / dy)
    return result


# %% 43.11  Filling a drum
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(15,60),\quad (n_x,n_y)=\left(\frac{15}{5},\frac{60}{20}\right)=(3,3)
# We say “The point is (15, 60). Move 15 divided by 5 tick intervals horizontally and 60
# divided by 20 vertically. The signed counts are (3, 3).”
def example_11():
    """A drum contains 60 L after 15 minutes. Mark (15, 60). Use tick intervals of 5 across and 20 vertically."""
    x, y = 15, 60
    dx, dy = 5, 20
    result = (x / dx, y / dy)
    return result


# %% 43.12  File storage
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(4,250),\quad (n_x,n_y)=\left(\frac{4}{1},\frac{250}{50}\right)=(4,5)
# We say “The point is (4, 250). Move 4 divided by 1 tick intervals horizontally and 250
# divided by 50 vertically. The signed counts are (4, 5).”
def example_12():
    """Four files occupy 250 MB in total. Mark (4, 250). Use tick intervals of 1 across and 50 vertically."""
    x, y = 4, 250
    dx, dy = 1, 50
    result = (x / dx, y / dy)
    return result


# %% 43.13  Mapping a trail
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(-6,4),\quad (n_x,n_y)=\left(\frac{-6}{2},\frac{4}{2}\right)=(-3,2)
# We say “The point is (negative 6, 4). Move negative 6 divided by 2 tick intervals
# horizontally and 4 divided by 2 vertically. The signed counts are (negative 3, 2).”
def example_13():
    """A marker is 6 m west and 4 m north of camp. East and north are positive. Mark (-6, 4). Use tick intervals of 2 across and 2 vertically."""
    x, y = -6, 4
    dx, dy = 2, 2
    result = (x / dx, y / dy)
    return result


# %% 43.14  A cooling log
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(30,-2),\quad (n_x,n_y)=\left(\frac{30}{10},\frac{-2}{1}\right)=(3,-2)
# We say “The point is (30, negative 2). Move 30 divided by 10 tick intervals horizontally
# and negative 2 divided by 1 vertically. The signed counts are (3, negative 2).”
def example_14():
    """At 30 minutes the sensor reads −2 °C. Mark (30, -2). Use tick intervals of 10 across and 1 vertically."""
    x, y = 30, -2
    dx, dy = 10, 1
    result = (x / dx, y / dy)
    return result


# %% 43.15  A bike ride
# General notation  P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)
# We say “Point P is x comma y. The signed tick counts are x divided by the horizontal scale
# and y divided by the vertical scale.”
# This example      P=(1.5,12),\quad (n_x,n_y)=\left(\frac{1.5}{0.5},\frac{12}{4}\right)=(3,3)
# We say “The point is (1.5, 12). Move 1.5 divided by 0.5 tick intervals horizontally and 12
# divided by 4 vertically. The signed counts are (3, 3).”
def example_15():
    """After 1.5 h a rider has covered 12 km. Mark (1.5, 12). Use tick intervals of 0.5 across and 4 vertically."""
    x, y = 1.5, 12
    dx, dy = 0.5, 4
    result = (x / dx, y / dy)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'Both coordinates positive',
     'question': 'Mark (3, 2). Use tick intervals of 1 across and 1 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(3,2),\quad (n_x,n_y)=\left(\frac{3}{1},\frac{2}{1}\right)=(3,2)",
     'reading': 'The ordered pair 3 comma 2. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 1. Divide the distance 3 by 1 to get 3 intervals. '
               'Move right.',
               'Keep x fixed at 3. The vertical distance is 2. Divide by 1 to get 2 intervals. '
               'Move up.',
               'Mark the point where the two readings meet. It lies in the upper right quadrant. '
               'The dashed path shows the order of the moves.'],
     'answer': 'The signed tick counts are (3, 2). The plotted coordinates are (3, 2).',
     'check': 'Restore the units. 3 × 1 = 3 and 2 × 1 = 2. Count spaces between ticks, starting at '
              'zero.'},
 2: {'title': 'Upper left',
     'question': 'Mark (-2, 3). Use tick intervals of 1 across and 1 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(-2,3),\quad (n_x,n_y)=\left(\frac{-2}{1},\frac{3}{1}\right)=(-2,3)",
     'reading': 'The ordered pair -2 comma 3. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 1. Divide the distance 2 by 1 to get 2 intervals. '
               'Move left.',
               'Keep x fixed at -2. The vertical distance is 3. Divide by 1 to get 3 intervals. '
               'Move up.',
               'Mark the point where the two readings meet. It lies in the upper left quadrant. '
               'The dashed path shows the order of the moves.'],
     'answer': 'The signed tick counts are (-2, 3). The plotted coordinates are (-2, 3).',
     'check': 'Restore the units. -2 × 1 = -2 and 3 × 1 = 3. Count spaces between ticks, starting '
              'at zero.'},
 3: {'title': 'Lower left',
     'question': 'Mark (-3, -2). Use tick intervals of 1 across and 1 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(-3,-2),\quad (n_x,n_y)=\left(\frac{-3}{1},\frac{-2}{1}\right)=(-3,-2)",
     'reading': 'The ordered pair -3 comma -2. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 1. Divide the distance 3 by 1 to get 3 intervals. '
               'Move left.',
               'Keep x fixed at -3. The vertical distance is 2. Divide by 1 to get 2 intervals. '
               'Move down.',
               'Mark the point where the two readings meet. It lies in the lower left quadrant. '
               'The dashed path shows the order of the moves.'],
     'answer': 'The signed tick counts are (-3, -2). The plotted coordinates are (-3, -2).',
     'check': 'Restore the units. -3 × 1 = -3 and -2 × 1 = -2. Count spaces between ticks, '
              'starting at zero.'},
 4: {'title': 'Lower right',
     'question': 'Mark (2, -3). Use tick intervals of 1 across and 1 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(2,-3),\quad (n_x,n_y)=\left(\frac{2}{1},\frac{-3}{1}\right)=(2,-3)",
     'reading': 'The ordered pair 2 comma -3. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 1. Divide the distance 2 by 1 to get 2 intervals. '
               'Move right.',
               'Keep x fixed at 2. The vertical distance is 3. Divide by 1 to get 3 intervals. '
               'Move down.',
               'Mark the point where the two readings meet. It lies in the lower right quadrant. '
               'The dashed path shows the order of the moves.'],
     'answer': 'The signed tick counts are (2, -3). The plotted coordinates are (2, -3).',
     'check': 'Restore the units. 2 × 1 = 2 and -3 × 1 = -3. Count spaces between ticks, starting '
              'at zero.'},
 5: {'title': 'A point on the vertical axis',
     'question': 'Mark (0, 4). Use tick intervals of 1 across and 2 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(0,4),\quad (n_x,n_y)=\left(\frac{0}{1},\frac{4}{2}\right)=(0,2)",
     'reading': 'The ordered pair 0 comma 4. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 1. Divide the distance 0 by 1 to get 0 intervals. '
               'Stay on the vertical axis.',
               'Keep x fixed at 0. The vertical distance is 4. Divide by 2 to get 2 intervals. '
               'Move up.',
               'Mark the point where the two readings meet. It lies on the vertical axis.'],
     'answer': 'The signed tick counts are (0, 2). The plotted coordinates are (0, 4).',
     'check': 'Restore the units. 0 × 1 = 0 and 2 × 2 = 4. Count spaces between ticks, starting at '
              'zero.'},
 6: {'title': 'A point on the horizontal axis',
     'question': 'Mark (-8, 0). Use tick intervals of 2 across and 1 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(-8,0),\quad (n_x,n_y)=\left(\frac{-8}{2},\frac{0}{1}\right)=(-4,0)",
     'reading': 'The ordered pair -8 comma 0. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 2. Divide the distance 8 by 2 to get 4 intervals. '
               'Move left.',
               'Keep x fixed at -8. The vertical distance is 0. Divide by 1 to get 0 intervals. '
               'Stay at the current height.',
               'Mark the point where the two readings meet. It lies on the horizontal axis.'],
     'answer': 'The signed tick counts are (-4, 0). The plotted coordinates are (-8, 0).',
     'check': 'Restore the units. -4 × 2 = -8 and 0 × 1 = 0. Count spaces between ticks, starting '
              'at zero.'},
 7: {'title': 'The origin',
     'question': 'Mark (0, 0). Use tick intervals of 1 across and 1 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(0,0),\quad (n_x,n_y)=\left(\frac{0}{1},\frac{0}{1}\right)=(0,0)",
     'reading': 'The ordered pair 0 comma 0. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 1. Divide the distance 0 by 1 to get 0 intervals. '
               'Stay on the vertical axis.',
               'Keep x fixed at 0. The vertical distance is 0. Divide by 1 to get 0 intervals. '
               'Stay at the current height.',
               'Mark the point where the two readings meet. It lies on the origin.'],
     'answer': 'The signed tick counts are (0, 0). The plotted coordinates are (0, 0).',
     'check': 'Restore the units. 0 × 1 = 0 and 0 × 1 = 0. Count spaces between ticks, starting at '
              'zero.'},
 8: {'title': 'Half-unit ticks',
     'question': 'Mark (1.5, -1). Use tick intervals of 0.5 across and 0.5 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(1.5,-1),\quad (n_x,n_y)=\left(\frac{1.5}{0.5},\frac{-1}{0.5}\right)=(3,-2)",
     'reading': 'The ordered pair 1.5 comma -1. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 0.5. Divide the distance 1.5 by 0.5 to get 3 '
               'intervals. Move right.',
               'Keep x fixed at 1.5. The vertical distance is 1. Divide by 0.5 to get 2 intervals. '
               'Move down.',
               'Mark the point where the two readings meet. It lies in the lower right quadrant. '
               'The dashed path shows the order of the moves.'],
     'answer': 'The signed tick counts are (3, -2). The plotted coordinates are (1.5, -1).',
     'check': 'Restore the units. 3 × 0.5 = 1.5 and -2 × 0.5 = -1. Count spaces between ticks, '
              'starting at zero.'},
 9: {'title': 'Different tick sizes',
     'question': 'Mark (30, 2). Use tick intervals of 10 across and 1 vertically.',
     'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
     'substitution': r"P=(30,2),\quad (n_x,n_y)=\left(\frac{30}{10},\frac{2}{1}\right)=(3,2)",
     'reading': 'The ordered pair 30 comma 2. Read the horizontal coordinate first.',
     'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
               'both coordinates are zero.',
               'Each horizontal interval spans 10. Divide the distance 30 by 10 to get 3 '
               'intervals. Move right.',
               'Keep x fixed at 30. The vertical distance is 2. Divide by 1 to get 2 intervals. '
               'Move up.',
               'Mark the point where the two readings meet. It lies in the upper right quadrant. '
               'The dashed path shows the order of the moves.'],
     'answer': 'The signed tick counts are (3, 2). The plotted coordinates are (30, 2).',
     'check': 'Restore the units. 3 × 10 = 30 and 2 × 1 = 2. Count spaces between ticks, starting '
              'at zero.'},
 10: {'title': 'A large vertical scale',
      'question': 'Mark (-5, 40). Use tick intervals of 5 across and 10 vertically.',
      'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
      'substitution': r"P=(-5,40),\quad (n_x,n_y)=\left(\frac{-5}{5},\frac{40}{10}\right)=(-1,4)",
      'reading': 'The ordered pair -5 comma 40. Read the horizontal coordinate first.',
      'steps': ['Put x on the horizontal axis and y on the vertical axis. Find the origin where '
                'both coordinates are zero.',
                'Each horizontal interval spans 5. Divide the distance 5 by 5 to get one interval. '
                'Move left.',
                'Keep x fixed at -5. The vertical distance is 40. Divide by 10 to get 4 intervals. '
                'Move up.',
                'Mark the point where the two readings meet. It lies in the upper left quadrant. '
                'The dashed path shows the order of the moves.'],
      'answer': 'The signed tick counts are (-1, 4). The plotted coordinates are (-5, 40).',
      'check': 'Restore the units. -1 × 5 = -5 and 4 × 10 = 40. Count spaces between ticks, '
               'starting at zero.'},
 11: {'title': 'Filling a drum',
      'question': 'A drum contains 60 L after 15 minutes. Mark (15, 60). Use tick intervals of 5 '
                  'across and 20 vertically.',
      'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
      'substitution': r"P=(15,60),\quad (n_x,n_y)=\left(\frac{15}{5},\frac{60}{20}\right)=(3,3)",
      'reading': 'The ordered pair 15 comma 60. Read the horizontal coordinate first.',
      'steps': ['Put time (min) on the horizontal axis and volume (L) on the vertical axis. Find '
                'the origin where both coordinates are zero.',
                'Each horizontal interval spans 5. Divide the distance 15 by 5 to get 3 intervals. '
                'Move right.',
                'Keep x fixed at 15. The vertical distance is 60. Divide by 20 to get 3 intervals. '
                'Move up.',
                'Mark the point where the two readings meet. It lies in the upper right quadrant. '
                'The dashed path shows the order of the moves.'],
      'answer': 'The signed tick counts are (3, 3). The plotted coordinates are (15, 60).',
      'check': 'Restore the units. 3 × 5 = 15 and 3 × 20 = 60. Count spaces between ticks, '
               'starting at zero.'},
 12: {'title': 'File storage',
      'question': 'Four files occupy 250 MB in total. Mark (4, 250). Use tick intervals of 1 '
                  'across and 50 vertically.',
      'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
      'substitution': r"P=(4,250),\quad (n_x,n_y)=\left(\frac{4}{1},\frac{250}{50}\right)=(4,5)",
      'reading': 'The ordered pair 4 comma 250. Read the horizontal coordinate first.',
      'steps': ['Put files on the horizontal axis and size (MB) on the vertical axis. Find the '
                'origin where both coordinates are zero.',
                'Each horizontal interval spans 1. Divide the distance 4 by 1 to get 4 intervals. '
                'Move right.',
                'Keep x fixed at 4. The vertical distance is 250. Divide by 50 to get 5 intervals. '
                'Move up.',
                'Mark the point where the two readings meet. It lies in the upper right quadrant. '
                'The dashed path shows the order of the moves.'],
      'answer': 'The signed tick counts are (4, 5). The plotted coordinates are (4, 250).',
      'check': 'Restore the units. 4 × 1 = 4 and 5 × 50 = 250. Count spaces between ticks, '
               'starting at zero.'},
 13: {'title': 'Mapping a trail',
      'question': 'A marker is 6 m west and 4 m north of camp. East and north are positive. Mark '
                  '(-6, 4). Use tick intervals of 2 across and 2 vertically.',
      'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
      'substitution': r"P=(-6,4),\quad (n_x,n_y)=\left(\frac{-6}{2},\frac{4}{2}\right)=(-3,2)",
      'reading': 'The ordered pair -6 comma 4. Read the horizontal coordinate first.',
      'steps': ['Put east (m) on the horizontal axis and north (m) on the vertical axis. Find the '
                'origin where both coordinates are zero.',
                'Each horizontal interval spans 2. Divide the distance 6 by 2 to get 3 intervals. '
                'Move left.',
                'Keep x fixed at -6. The vertical distance is 4. Divide by 2 to get 2 intervals. '
                'Move up.',
                'Mark the point where the two readings meet. It lies in the upper left quadrant. '
                'The dashed path shows the order of the moves.'],
      'answer': 'The signed tick counts are (-3, 2). The plotted coordinates are (-6, 4).',
      'check': 'Restore the units. -3 × 2 = -6 and 2 × 2 = 4. Count spaces between ticks, starting '
               'at zero.'},
 14: {'title': 'A cooling log',
      'question': 'At 30 minutes the sensor reads −2 °C. Mark (30, -2). Use tick intervals of 10 '
                  'across and 1 vertically.',
      'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
      'substitution': r"P=(30,-2),\quad (n_x,n_y)=\left(\frac{30}{10},\frac{-2}{1}\right)=(3,-2)",
      'reading': 'The ordered pair 30 comma -2. Read the horizontal coordinate first.',
      'steps': ['Put time (min) on the horizontal axis and temp. (°C) on the vertical axis. Find '
                'the origin where both coordinates are zero.',
                'Each horizontal interval spans 10. Divide the distance 30 by 10 to get 3 '
                'intervals. Move right.',
                'Keep x fixed at 30. The vertical distance is 2. Divide by 1 to get 2 intervals. '
                'Move down.',
                'Mark the point where the two readings meet. It lies in the lower right quadrant. '
                'The dashed path shows the order of the moves.'],
      'answer': 'The signed tick counts are (3, -2). The plotted coordinates are (30, -2).',
      'check': 'Restore the units. 3 × 10 = 30 and -2 × 1 = -2. Count spaces between ticks, '
               'starting at zero.'},
 15: {'title': 'A bike ride',
      'question': 'After 1.5 h a rider has covered 12 km. Mark (1.5, 12). Use tick intervals of '
                  '0.5 across and 4 vertically.',
      'notation': r"P=(x,y),\quad (n_x,n_y)=(x/s_x,y/s_y)",
      'substitution': r"P=(1.5,12),\quad (n_x,n_y)=\left(\frac{1.5}{0.5},\frac{12}{4}\right)=(3,3)",
      'reading': 'The ordered pair 1.5 comma 12. Read the horizontal coordinate first.',
      'steps': ['Put time (h) on the horizontal axis and distance (km) on the vertical axis. Find '
                'the origin where both coordinates are zero.',
                'Each horizontal interval spans 0.5. Divide the distance 1.5 by 0.5 to get 3 '
                'intervals. Move right.',
                'Keep x fixed at 1.5. The vertical distance is 12. Divide by 4 to get 3 intervals. '
                'Move up.',
                'Mark the point where the two readings meet. It lies in the upper right quadrant. '
                'The dashed path shows the order of the moves.'],
      'answer': 'The signed tick counts are (3, 3). The plotted coordinates are (1.5, 12).',
      'check': 'Restore the units. 3 × 0.5 = 1.5 and 3 × 4 = 12. Count spaces between ticks, '
               'starting at zero.'}}

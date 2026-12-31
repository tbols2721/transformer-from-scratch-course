"""Worked textbook pages. Each function prints its own result."""


def page_f_a():
    from fractions import Fraction
    step = Fraction(1, 6)
    distance = 8 * step
    whole, leftover = divmod(8, 6)
    print(distance)
    print(whole, leftover)


def page_f_b():
    from fractions import Fraction
    before = Fraction(6 + 4, 12)
    after = Fraction(3 + 2, 6)
    print(before, after)
    assert before == after


def page_f_c():
    from fractions import Fraction
    counts = [17, 15, 14, 13, 11]
    steps = len(counts) - 1
    delta = counts[-1] - counts[0]
    rate = Fraction(delta, steps)
    print(rate)
    assert counts[0] + steps * rate == 11


def page_f_d():
    from fractions import Fraction
    def change(a, b):
        return 100 * Fraction(b - a, a)
    print(change(80, 60))
    print(change(60, 80))


def page_f_e():
    from fractions import Fraction
    share = Fraction(3, 5)
    copied = 48
    size = copied / share
    print(size, size - copied)
    assert size * share == copied


def page_f_01():
    from fractions import Fraction
    selected, cells = 3, 8
    one_cell = Fraction(1, cells)
    share = selected * one_cell
    print(share)


def page_f_02():
    from fractions import Fraction
    a, b, k = 3, 5, 3
    top = a * k
    bottom = b * k
    print(top, bottom)
    print(Fraction(top, bottom))


def page_f_03():
    from math import gcd
    a, b = 12, 18
    g = gcd(a, b)
    top, bottom = a // g, b // g
    print(g)
    print(f"{top}/{bottom}")


def page_f_04():
    from fractions import Fraction
    a, b = 11, 4
    q, r = divmod(a, b)
    left = Fraction(r, b)
    print(q, left)
    print(q + left)


def page_f_05():
    from fractions import Fraction
    a, b, c, d = 5, 8, 2, 3
    print(a * d < b * c)
    gap = Fraction(c, d) - Fraction(a, b)
    print(gap)


def page_f_06():
    from fractions import Fraction
    a, c, b = 3, 2, 7
    total = Fraction(a + c, b)
    print(total)
    print(1 - total)


def page_f_07():
    from fractions import Fraction
    a, b, c, d = 1, 4, 1, 6
    first, second = a * d, b * c
    bottom = b * d
    print(first, second, bottom)
    print(Fraction(first + second, bottom))


def page_f_08():
    from fractions import Fraction
    start = Fraction(1, 3)
    distance = Fraction(3, 4)
    end = start - distance
    print(end)
    print(abs(end))


def page_f_09():
    from fractions import Fraction
    region = Fraction(3, 5)
    keep = Fraction(2, 3)
    area = keep * region
    print(area)
    print(region - area)


def page_f_10():
    from fractions import Fraction
    amount = Fraction(5, 6)
    size = Fraction(2, 3)
    groups = amount / size
    print(groups)
    print(groups * size)


def page_f_11():
    from fractions import Fraction
    pool = 64
    share = Fraction(3, 8)
    reserved = share * pool
    free = pool - reserved
    print(reserved, free)


def page_f_12():
    from fractions import Fraction
    length = Fraction(7, 8)
    size = Fraction(3, 16)
    n = length // size
    left = length - n * size
    print(n, left)


def page_f_13():
    from fractions import Fraction
    water = 36
    share = Fraction(3, 5)
    capacity = water / share
    print(capacity)
    print(capacity - water)


def page_f_14():
    from fractions import Fraction
    s_a, n_a = 2, 4
    s_b, n_b = 8, 10
    p = Fraction(s_a + s_b, n_a + n_b)
    a = Fraction(s_a, n_a)
    b = Fraction(s_b, n_b)
    print(p, (a + b) / 2)


def page_f_15():
    from fractions import Fraction
    masses = [2, 3, 1]
    total = sum(masses)
    weight = Fraction(masses[0], total)
    feature = 12
    print(weight)
    print(weight * feature)


def page_02_a():
    L = [4, 6, 4]
    def f(i):
        if type(i) is not int or not 0 <= i < 3:
            raise ValueError("Invalid ID")
        return L[i]

    print(f(2))
    print([f(i) for i in range(3)])


def page_02_b():
    def f(x):
        return x**2 + 2*x

    x = -3
    print(x**2, 2*x, f(x))
    print(x * (x + 2))
    print([f(i) for i in range(-3, 2)])


def page_02_c():
    T = 24
    counts = range(1, T + 1)
    legal = [n for n in counts if T % n == 0]
    pairs = [(n, T // n) for n in legal]
    print(pairs)
    print(24 % 5, 24 % 6)


def page_02_d():
    xs = list(range(-5, 6))
    hits = [x for x in xs if x*x == 16]
    print(hits)
    print([x for x in hits if x >= 0])


def page_02_e():
    def f(x):
        return x - 3

    def g(x):
        return 2*x

    print(f(7), g(f(7)), f(g(7)))


def page_02_f():
    def encode(x):
        return 3*x + 2

    def decode(y):
        return (y - 2) / 3

    print(encode(5), decode(17))
    print(encode(decode(17)))


def page_03_a():
    header = 12
    per_record = 5
    def size(n):
        return per_record*n + header

    print(size(4))
    print(size(8), 2*size(4))


def page_03_b():
    def f(x):
        return 2*x + 7

    x, h = 2, 3
    change = f(x + h) - f(x)
    print(f(x), f(x + h))
    print(change, change / h)


def page_03_c():
    initial = 36
    rate = -3
    t = 5
    remaining = initial + rate*t
    removed = -rate*t
    print(remaining)
    print(remaining + removed)


def page_03_d():
    m, b = 4, -10
    x = -b / m
    print(x)
    print(m*x + b)


def page_03_e():
    b = 1
    def gap(x):
        old = 2*x + b
        new = 5*x + b
        return new - old

    print([gap(x) for x in range(-2, 3)])


def page_03_f():
    def f(x):
        return 2*x + 3

    u, v = 2, 4
    pair = f(u) + f(v)
    once = f(u + v)
    print(pair, once, pair - once)


def page_04_a():
    paths = 1
    print(0, paths)
    for k in range(1, 5):
        paths *= 3
        print(k, paths)
    print(3**4)


def page_04_b():
    b, m, n = 2, 3, 2
    first = b**m
    second = b**n
    print(first, second)
    print(first * second, b**(m + n))


def page_04_c():
    from fractions import Fraction
    b = Fraction(5)
    for n in range(-2, 2):
        print(n, b**n)
    print(b**1 / b**3)


def page_04_d():
    bits, blocks = 2, 3
    choices = 2**bits
    print(choices**blocks)
    print(2**(bits * blocks))
    print([(2**bits)**j for j in range(4)])


def page_04_e():
    a = 3
    print((-a)**2, -a**2)
    print((-a)**3, -a**3)


def page_04_f():
    seconds = 6.4e-5
    print(round(seconds * 10**5, 1))
    for n in [-6, -5, -4]:
        print(n, round(6.4 * 10**n, 7))


def page_04_g():
    start, r = 80, 3/4
    level = start
    for t in range(4):
        print(t, level, start * r**t)
        level *= r


def page_05_a():
    from math import sqrt
    for x in range(-6, 7):
        print(x, sqrt(x**2), abs(x))


def page_05_b():
    from math import copysign, isclose
    def cube_root(x):
        return copysign(abs(x)**(1/3), x)

    for value in [-64, -8, 0, 8, 64]:
        r = cube_root(value)
        print(r, isclose(r**3, value))


def page_05_c():
    from math import isclose
    x, m, n = 27, 2, 3
    r = x**(1/n)
    a = r**m
    b = (x**m)**(1/n)
    print(r, a, b)
    print(isclose(a**n, x**m))


def page_05_d():
    from math import sqrt, isclose
    x = 72
    r = 6 * sqrt(2)
    print(round(r, 4), isclose(r*r, x))
    print(8**2, x, 9**2)


def page_05_e():
    lo, hi = 2, 3
    for _ in range(4):
        m = (lo + hi) / 2
        if m*m > 5:
            hi = m
        else:
            lo = m
        print(lo, hi, hi - lo)
    print((lo + hi) / 2)


def page_05_f():
    from math import sqrt
    for x in [-2, 3]:
        print(x, x + 6 == x*x)
        print(sqrt(x + 6), x)
        print(sqrt(x + 6) == x)


def page_05_g():
    from math import sqrt
    for width in [1, 4, 9, 16]:
        spread = sqrt(width)
        scaled = spread / sqrt(width)
        print(width, spread, scaled)


def page_06_a():
    from math import log
    size = 1
    for t in range(5):
        print(size, t)
        size *= 3
    print(log(81, 3))


def page_06_b():
    from math import log2
    for y in range(-2, 3):
        x = 2**y
        print(x, log2(x))
    print(log2(1))


def page_06_c():
    from math import log2
    rows, cols = 8, 4
    r, c = log2(rows), log2(cols)
    print(r, c, r + c)
    print(log2(rows * cols))


def page_06_d():
    from math import log2
    before, after = 96, 12
    print(log2(after / before))
    print(log2(after) - log2(before))
    for t in [96, 48, 24, 12]:
        print(t, log2(t / before))


def page_06_e():
    from math import log2
    for slots in range(1, 6):
        bits = slots * log2(4)
        print(slots, bits, log2(4**slots))
    print(2**10, 4**5)


def page_06_f():
    from math import log, isclose
    t = log(20) / log(3)
    print(t, log(20, 3))
    print(isclose(3**t, 20))
    print(3**2, 3**t, 3**3)


def page_06_g():
    from math import log, ceil
    start, rate, goal = 200, 1.25, 500
    t = log(goal/start) / log(rate)
    print(t, ceil(t))
    for k in range(6):
        print(k, start * rate**k)


def page_06_h():
    from math import log
    for p in [1/8, 1/4, 1/2, 1]:
        print(p, -log(p))
    extra = -log(1/8) + log(1/4)
    print(extra, log(2))


def page_43_a():
    origin = (0, 0)
    east, north = -4, 2
    corner = (east, 0)
    point = (east, north)
    print(origin, corner, point)
    print(point[0], point[1])


def page_43_b():
    a, b, inside = 20, 50, 5
    gaps = inside + 1
    step = (b - a) / gaps
    ticks = [a + k*step
             for k in range(gaps + 1)]
    print(ticks)
    print(ticks[4])


def page_43_c():
    sx, sy = 20, 5
    dx, dy = 1, 2
    run = sx * dx
    rise = sy * dy
    print(dy / dx)
    print(rise / run)


def page_43_d():
    import matplotlib.pyplot as plt
    times = [1, 3, 8, 9]
    counts = [7, 5, 3, 6]
    print(times[2], counts[2])
    fig, ax = plt.subplots()
    ax.scatter(times, counts)
    ax.set_xlabel("Elapsed time (s)")
    ax.set_ylabel("Queue size (jobs)")
    plt.show()


def page_44_a():
    a = 2
    pairs = []
    for x in range(5):
        y = (x - a)**2
        pairs.append((x, y))
    print(pairs)
    print(pairs[1])


def page_44_b():
    from math import sqrt
    points = []
    for i in range(5):
        x = i**2
        points.append((x, sqrt(x)))
    print(points)
    print(points[3])


def page_44_c():
    def f(x):
        return x*x

    a, b = 0, 4
    estimate = (f(a) + f(b)) / 2
    actual = f((a + b) / 2)
    print(estimate, actual)
    print(estimate - actual)


def page_44_d():
    import matplotlib.pyplot as plt
    a, b, N = -2, 2, 8
    xs = [a + i/N*(b-a) for i in range(N+1)]
    ys = [x*x for x in xs]
    print(xs[3], ys[3])
    fig, ax = plt.subplots()
    ax.plot(xs, ys, "o-")
    ax.set(xlabel="x", ylabel="x squared")
    plt.show()


def page_45_a():
    t1, p1 = 2, 14
    t2, p2 = 8, 5
    m = (p2 - p1) / (t2 - t1)
    back = (p1 - p2) / (t1 - t2)
    print(m, back)


def page_45_b():
    x1, y1 = 3, 22
    x2, y2 = 7, 46
    m = (y2 - y1) / (x2 - x1)
    x = 5
    print(y1 + m*(x - x1))
    print(y2 + m*(x - x2))


def page_45_c():
    x1, y1 = 3, -2
    x2, y2 = 3, 4
    if x1 != x2:
        print((y2 - y1) / (x2 - x1))
    elif y1 != y2:
        print("Vertical line at x =", x1)
    else:
        print("Need a distinct point")


LESSONS = {
    "F.A": {'title': 'Measure in copies of one part',
     'intro': 'A number on a ruler has two jobs. It counts intervals and identifies their size. An inch divided '
              'into quarters gives different marks from an inch divided into eighths. Draw a unit strip with six '
              'equal cells. Keep that same unit for the whole page. How many cells would you need to go past '
              'one?',
     'rule': [('\\frac{a}{b}', 'amount'),
              ('=', ''),
              ('a', 'count'),
              ('\\times', ''),
              ('\\frac{1}{b}', 'size of a part')],
     'say': 'A over b means a copies of one over b. The denominator b is a positive whole number here.',
     'numeric': [('\\frac{8}{6}', 'eight sixths'),
                 ('=', ''),
                 ('6\\cdot\\frac{1}{6}', 'first whole'),
                 ('+', ''),
                 ('2\\cdot\\frac{1}{6}', 'two more parts'),
                 ('=', ''),
                 ('1+\\frac{2}{6}', 'same amount')],
     'read': 'Eight sixths equals six times one sixth plus two times one sixth. That is one whole and two '
             'sixths.',
     'steps': ['A unit is the reference length. Label its ends zero and one. Six equal jumps take you from zero '
               'to one. A single jump therefore measures one sixth of that length.',
               'Start at zero and count jumps. Count the spaces between marks. Counting the first mark as a jump '
               'would put your endpoint one interval too early.',
               'After six jumps you reach one. Continue on a second strip of the same length. Each of the next '
               'two jumps covers one sixth of a unit, just like each earlier jump.',
               'The numerator can exceed the denominator. It counts how far you travel in the chosen parts. The '
               'denominator keeps its original job even when the count passes a whole.'],
     'plot': ('parts', [(6, 6, 'First strip'), (2, 6, 'Second strip')]),
     'caption': 'Read both strips together. A filled cell is one sixth of one strip. The two rows use the same '
                'scale.',
     'check': 'Put the two extra cells back after the six full cells. You recover the count of eight. The pair '
              'from divmod counts whole strips and spare cells.',
     'source': ('OpenStax, Prealgebra 2e, Chapter 4  Fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-introduction-to-fractions'),
     "function": page_f_a},
    "F.B": {'title': 'When cancellation is valid',
     'intro': 'Simplifying a fraction works by removing a shared factor. A factor multiplies an entire '
              'expression. A term is one part of a sum. Confusing the two can change a result without producing '
              'any obvious warning. Before simplifying a sum over a denominator, look for a number that divides '
              'every term.',
     'rule': [('\\frac{ka+kb}{kc}', 'common factor'),
              ('=', ''),
              ('\\frac{k(a+b)}{kc}', 'factor the sum'),
              ('=', ''),
              ('\\frac{a+b}{c}', 'divide by k')],
     'say': 'The sum of k times a and k times b, divided by k times c, equals k times the sum of a and b over k '
            'times c. This reduces to the sum of a and b over c.',
     'numeric': [('\\frac{6+4}{12}', 'original sum'),
                 ('=', ''),
                 ('\\frac{2(3+2)}{2(6)}', 'factor out two'),
                 ('=', ''),
                 ('\\frac{3+2}{6}', 'same scale'),
                 ('=', ''),
                 ('\\frac{5}{6}', 'reduced share')],
     'read': 'Six plus four, all over twelve, equals two times the sum of three and two, over two times six. '
             'Divide both by two. Three plus two, all over six, gives five sixths.',
     'steps': ['Assume k and c are nonzero. The distributive law lets you pull the same k out of every numerator '
               'term. Factoring reverses the operation of multiplying through parentheses.',
               'Here both six and four are even. Divide them by two to recover three and two inside the '
               'parentheses. Write the denominator as two times six.',
               'The common two now multiplies the entire top and the entire bottom. Their quotient contains a '
               'factor of two divided by two, which equals one.',
               'Check without factoring. Add first to get ten twelfths. Group those twelve equal cells into six '
               'pairs. Exactly five pairs are selected.'],
     'plot': ('parts', [(10, 12, 'Twelve cells'), (5, 6, 'Six pairs')]),
     'caption': 'A boundary between adjacent selected cells disappears when you pair them. The endpoint of the '
                'shaded region stays put.',
     'check': 'Canceling only the six against twelve would leave the four in the wrong units. Reconstruct the '
              'numerator by distributing the removed factor.',
     'source': ('OpenStax, Prealgebra 2e, Chapter 4  Fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-introduction-to-fractions'),
     "function": page_f_b},
    "F.C": {'title': 'Read a fraction as a signed number',
     'intro': 'A batch of files can grow or shrink. To describe an average change per step, give the change a '
              'sign and divide by a positive count. A fraction bar groups the entire numerator. Look for the '
              'direction of the change before you calculate its size.',
     'rule': [('r', 'average change'), ('=', ''), ('\\frac{y_2-y_1}{n}', 'net change per step')],
     'say': 'The average change r equals y sub two minus y sub one, all divided by n steps.',
     'numeric': [('r', 'files per step'),
                 ('=', ''),
                 ('\\frac{11-17}{4}', 'end minus start'),
                 ('=', ''),
                 ('\\frac{-6}{4}', 'loss over four'),
                 ('=', ''),
                 ('-\\frac{3}{2}', 'average rate')],
     'read': 'R equals eleven minus seventeen, all divided by four. Negative six fourths reduces to negative '
             'three halves of a file per step.',
     'steps': ['There were seventeen files at the start and eleven at the end. Subtract the starting count from '
               'the ending count. The change is negative because the end count is smaller.',
               'Divide the net change by four completed steps. Five observations can mark four intervals because '
               'the first observation precedes any update.',
               'Reduce the magnitude by dividing six and four by two. The sign stays negative. A minus sign in '
               'front of the fraction applies to the whole quotient.',
               'Individual updates can remove different integer counts. An average loss of one and a half files '
               'per step describes the full interval without requiring any file to be split.'],
     'plot': ('dots', 'Completed steps', 'Files', [0, 1, 2, 3, 4], [17, 15, 14, 13, 11]),
     'caption': 'Use the two endpoints for the overall rate. Consecutive gaps give the separate changes during '
                'each update.',
     'check': 'Multiply negative three halves by four. The result is negative six. Adding that change to '
              'seventeen recovers eleven.',
     'source': ('OpenStax, Prealgebra 2e, Chapter 4  Fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-introduction-to-fractions'),
     "function": page_f_c},
    "F.D": {'title': 'Choose the denominator for a percent',
     'intro': 'A percent reports a share in hundredths. When you measure a relative change, the starting amount '
              'supplies the whole. Reversing a change usually replaces that denominator. A cache shrinks from 80 '
              'entries to 60 and later returns to 80. Predict which move has the larger relative size.',
     'rule': [('p', 'percent change'),
              ('=', ''),
              ('100', 'per hundred'),
              ('\\times', ''),
              ('\\frac{b-a}{a}', 'change over start')],
     'say': 'P is one hundred times the difference of final b and initial a divided by initial a.',
     'numeric': [('p', 'percent change'),
                 ('=', ''),
                 ('100\\cdot\\frac{60-80}{80}', 'initial size 80'),
                 ('=', ''),
                 ('100\\cdot(-\\frac{1}{4})', 'loss of a quarter'),
                 ('=', ''),
                 ('-25', 'percent')],
     'read': 'P equals one hundred times the quantity sixty minus eighty over eighty. One hundred times negative '
             'one quarter gives negative twenty-five percent.',
     'steps': ['For a positive starting count a, first compute the signed change. Losing twenty entries gives a '
               'numerator of negative twenty. Divide by the original eighty entries to obtain a dimensionless '
               'share.',
               'Divide both −20 and 80 by 20 to get −1/4. Multiply the top and bottom by 25 to get −25/100. The '
               'decrease is twenty-five percent.',
               'On the return trip the gain is still twenty entries in magnitude. But now the starting count is '
               'sixty. A third of sixty equals twenty, so the increase is about 33.33 percent.',
               'The final size is back where it started. Adding the two signed percentages would combine shares '
               'measured against different wholes.'],
     'plot': ('bars', 'Change (%)', ['Shrink', 'Restore'], [-25, 33.333333333333336]),
     'caption': 'The gain bar is longer because its starting count is smaller. Both operations move exactly '
                'twenty entries.',
     'check': 'A zero starting count makes this definition undefined. Report the absolute change or choose '
              'another reference explicitly.',
     'source': ('OpenStax, Prealgebra 2e, Chapter 6  Percents',
                'https://openstax.org/books/prealgebra-2e/pages/6-introduction-to-percents'),
     "function": page_f_d},
    "F.E": {'title': 'Recover an unknown from its share',
     'intro': 'You know a part and the fraction that produced it. You need the whole. This reverses '
              'multiplication by a fraction. Imagine a transfer that has completed three fifths of its bytes and '
              'has already copied 48 megabytes. Should the full size lie above or below 48 megabytes?',
     'rule': [('\\frac{a}{b}x', 'known share'),
              ('=', ''),
              ('c', 'part'),
              ('\\Longrightarrow', ''),
              ('x', 'whole'),
              ('=', ''),
              ('\\frac{b}{a}c', 'undo the scaling')],
     'say': 'A over b times x equals c. It follows that x equals b over a times c, provided a and b are nonzero.',
     'numeric': [('\\frac{3}{5}x', 'three fifths'),
                 ('=', ''),
                 ('48', 'megabytes'),
                 ('\\Longrightarrow', ''),
                 ('x', 'full size'),
                 ('=', ''),
                 ('\\frac{5}{3}(48)=80', 'megabytes')],
     'read': 'Three fifths of x equals forty-eight. Therefore x equals five thirds times forty-eight, which is '
             'eighty megabytes.',
     'steps': ['Three equal chunks together account for 48 megabytes. One chunk must be 48 divided by three, or '
               '16 megabytes. The whole file consists of five such chunks.',
               'Multiply 16 by five to get 80. This order of operations divides by the numerator of the known '
               'share and multiplies by its denominator.',
               'To see why it works, multiply both sides of the original equation by five thirds. The product of '
               'the two reciprocal fractions on the left is one. Only x remains on that side.',
               'The result exceeds 48 as predicted. The remaining two chunks have a total size of 32 megabytes.'],
     'plot': ('bars', 'Size (MB)', ['One part', 'Copied', 'Whole'], [16, 48, 80]),
     'caption': 'One part supplies the common unit. The second bar contains three parts and the last bar '
                'contains five.',
     'check': 'If the known share were zero and the copied amount were also zero, any full size would fit. No '
              'unique size could be recovered.',
     'source': ('OpenStax, Prealgebra 2e, Chapter 4  Fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-introduction-to-fractions'),
     "function": page_f_e},
    "F.01": {'title': 'Build a fraction from equal parts',
     'rule': [('f', 'selected share'),
              ('=', ''),
              ('a', 'parts selected'),
              ('\\times', ''),
              ('\\frac{1}{b}', 'size of one part'),
              ('=', ''),
              ('\\frac{a}{b}', 'fraction of whole')],
     'say': 'The share f equals a times the fraction one over b, which is a over b.',
     'numeric': [('f', 'shaded share'),
                 ('=', ''),
                 ('3', 'shaded cells'),
                 ('\\times', ''),
                 ('\\frac{1}{8}', 'one cell'),
                 ('=', ''),
                 ('\\frac{3}{8}', 'three cells')],
     'read': 'The share f equals three times one eighth, which is three eighths.',
     'steps': ['First name the whole. The entire strip has length 1. Its eight cells must have equal lengths for '
               'a count of cells to measure a share of the strip.',
               'Divide 1 by 8. Each cell now measures 1/8 of the whole. The bottom number, called the '
               'denominator, tells you how many equal parts make one whole.',
               'Count the shaded cells from left to right. Write 3 on top. This number, the numerator, counts '
               'how many of those parts you selected.',
               'Add one eighth three times. The count increases to 3 while the size of each part stays at one '
               'eighth. In Python, Fraction(1, 8) keeps that size exact.'],
     'check': 'Half the strip takes four cells. Three shaded cells leave a gap of one eighth to the halfway '
              'mark. The five unshaded cells complete the whole.',
     'plot': ('parts', [(1, 8, 'One cell'), (3, 8, 'Selected'), (4, 8, 'Half')]),
     'caption': 'Use the same length for all three strips. Count three copies of the first shaded piece along '
                'the second strip.',
     'source': ('OpenStax, Prealgebra 2e, §4.1  Visualize fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-1-visualize-fractions'),
     'intro': 'One strip has eight equal cells. Shade three. Before calculating, predict whether you covered '
              'more or less than half the strip.',
     "function": page_f_01},
    "F.02": {'title': 'Rename a fraction without moving it',
     'rule': [('\\frac{a}{b}', 'initial share'),
              ('=', ''),
              ('\\frac{a\\times k}{b\\times k}', 'refine each part')],
     'say': 'A over b equals the product of a and k divided by the product of b and k.',
     'numeric': [('\\frac{3}{5}', 'three fifths'),
                 ('=', ''),
                 ('\\frac{3\\times3}{5\\times3}', 'three per fifth'),
                 ('=', ''),
                 ('\\frac{9}{15}', 'nine fifteenths')],
     'read': 'Three fifths equals three times three divided by the quantity five times three. That gives nine '
             'fifteenths.',
     'steps': ['Keep the same whole. In the first strip, the fifths are equal. The mark sits at the end of the '
               'third shaded fifth.',
               'Choose a positive integer k for the number of new pieces in each old part. Here k is 3. Across '
               'the entire strip, 5 groups of 3 make 15 pieces.',
               'Apply the same split inside the shaded region. Its 3 groups of 3 make 9 pieces. Multiplying both '
               'counts by 3 has the same effect as multiplying the fraction by 3/3, or 1.',
               'Keep the raw counts in Python so that you can see the new partition. If you give 9 and 15 to '
               'Fraction, it automatically reduces them to 3 and 5.'],
     'check': 'Each unshaded fifth now contains three pieces. Two such groups supply the missing six fifteenths. '
              'The two regions total 15/15.',
     'plot': ('parts', [(3, 5, 'Fifths'), (9, 15, 'Fifteenths')]),
     'caption': 'Trace down from the end of the third shaded fifth. The ninth shaded fifteenth ends in the same '
                'place.',
     'source': ('OpenStax, Prealgebra 2e, §4.1  Visualize fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-1-visualize-fractions'),
     'intro': 'Mark three fifths of a unit. Split every fifth into three equal pieces. Where will the old mark '
              'land when you count the smaller pieces?',
     "function": page_f_02},
    "F.03": {'title': 'Reduce a fraction to lowest terms',
     'rule': [('\\frac{a}{b}', 'initial share'), ('=', ''), ('\\frac{a\\div g}{b\\div g}', 'group by factor g')],
     'say': 'A over b equals a divided by g, all over b divided by g. Here g is the greatest common divisor of a '
            'and b.',
     'numeric': [('\\frac{12}{18}', 'original counts'),
                 ('=', ''),
                 ('\\frac{12\\div6}{18\\div6}', 'six per group'),
                 ('=', ''),
                 ('\\frac{2}{3}', 'reduced share')],
     'read': 'Twelve eighteenths equals twelve divided by six, all over eighteen divided by six. The result is '
             'two thirds.',
     'steps': ['A group size must divide both counts exactly. The positive divisors of 12 are 1, 2, 3, 4, 6 and '
               '12. The positive divisors of 18 are 1, 2, 3, 6, 9 and 18.',
               'Take the largest number on both lists. This greatest common divisor is 6. The Python function '
               'gcd finds it without making the lists.',
               'Divide the shaded count by 6 to get 2 groups. Divide the total by 6 to get 3 groups. The '
               'divisions have no remainder, so integer division is exact here.',
               'Each new group spans six old pieces. Two groups out of three cover the original length. The only '
               'positive factor shared by 2 and 3 is 1, so stop.'],
     'check': 'Expand the reduced fraction by multiplying both counts by 6. You recover exactly 12 selected '
              'pieces out of 18.',
     'plot': ('parts', [(12, 18, 'Pieces'), (2, 3, 'Groups')]),
     'caption': 'Match one shaded cell in the bottom strip with six in the top strip. The last group of six is '
                'unshaded.',
     'source': ('OpenStax, Prealgebra 2e, §4.2  Multiply and divide fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-2-multiply-and-divide-fractions'),
     'intro': 'A strip has 12 of its 18 equal pieces shaded. What is the largest number of pieces you can bundle '
              'into each group if both the shaded part and the whole must contain complete groups?',
     "function": page_f_03},
    "F.04": {'title': 'Find the whole units inside a fraction',
     'rule': [('\\frac{a}{b}', 'total quantity'),
              ('=', ''),
              ('q', 'whole units'),
              ('+', ''),
              ('\\frac{r}{b}', 'leftover share')],
     'say': 'A over b equals the whole-number quotient q plus the remainder r over b.',
     'numeric': [('\\frac{11}{4}', 'eleven quarters'),
                 ('=', ''),
                 ('2', 'full units'),
                 ('+', ''),
                 ('\\frac{3}{4}', 'remaining quarters')],
     'read': 'Eleven fourths equals two plus three fourths. We can also call this two and three quarters.',
     'steps': ['Four quarters make a unit. Group the first four quarters into one unit. Seven quarters remain, '
               'enough to make another full unit.',
               'Group four more. You have used eight quarters in two complete units. Subtract 8 from 11 to find '
               'the three quarters left over.',
               'For a nonnegative integer a and a positive integer b, division gives a = b times q plus r. The '
               'remainder r runs from zero up to b minus one. Python returns q and r together with divmod.',
               'Divide both sides by b. Each complete group contributes 1 and the remainder contributes r/b. In '
               'a mixed number the space between the whole and fractional parts means addition.'],
     'check': 'Count in quarters again. Each of the two full units contains four quarters. Twice four plus three '
              'recovers eleven.',
     'plot': ('parts', [(4, 4, 'Unit 1'), (4, 4, 'Unit 2'), (3, 4, 'Remainder')]),
     'caption': 'Each strip represents a separate unit of the same size. Count all the shaded quarters across '
                'the three strips.',
     'source': ('OpenStax, Prealgebra 2e, §4.1  Visualize fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-1-visualize-fractions'),
     'intro': 'You have eleven quarter units. Predict how many full units you can form. How would you write what '
              'remains in the same units?',
     "function": page_f_04},
    "F.05": {'title': 'Compare two nearby fractions',
     'rule': [('\\frac{a}{b}<\\frac{c}{d}', 'original comparison'),
              ('\\Longleftrightarrow', 'same truth value'),
              ('ad<bc', 'compare counts')],
     'say': 'With positive b and d, a over b is less than c over d if and only if a times d is less than b times '
            'c.',
     'numeric': [('\\frac{5}{8}<\\frac{2}{3}', 'which is larger?'),
                 ('\\Longleftrightarrow', ''),
                 ('5\\times3<8\\times2', 'common scale'),
                 ('\\Longleftrightarrow', ''),
                 ('15<16', 'true')],
     'read': 'Five eighths is less than two thirds exactly when five times three is less than eight times two. '
             'That comparison is fifteen less than sixteen, which is true.',
     'steps': ['Both fractions measure parts of the same whole. Use a positive common scale. The product of the '
               'denominators, 8 times 3, gives 24.',
               'Split each eighth into three smaller parts. Five eighths now cover 15 twenty-fourths. Split each '
               'third into eight parts. Two thirds now cover 16 twenty-fourths.',
               'Compare 15 with 16. Each count measures the same size piece. Subtract the smaller count from the '
               'larger one. The difference is a single cell. Two thirds is larger by exactly one twenty-fourth.',
               'Multiplication by 24 preserves the direction of the inequality because 24 is positive. This '
               'explains why comparing the two cross products in Python works. Make both denominators positive '
               'before applying this shortcut.'],
     'check': 'Add the gap to the smaller fraction. Fifteen twenty-fourths plus one twenty-fourth gives sixteen '
              'twenty-fourths, which reduces to two thirds.',
     'plot': ('parts', [(15, 24, '5/8'), (16, 24, '2/3')]),
     'caption': 'Compare the right edges of the shaded areas. The lower strip reaches just one cell farther. '
                'Decimal rounding could hide this difference.',
     'source': ('OpenStax, Prealgebra 2e, §4.1  Visualize fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-1-visualize-fractions'),
     'intro': 'Five eighths and two thirds both exceed one half. Which lies farther to the right on the number '
              'line? Predict the gap before using decimal approximations.',
     "function": page_f_05},
    "F.06": {'title': 'Add equal-size pieces',
     'rule': [('\\frac{a}{b}', 'first share'),
              ('+', ''),
              ('\\frac{c}{b}', 'second share'),
              ('=', ''),
              ('\\frac{a+c}{b}', 'combined share')],
     'say': 'A over b plus c over b equals the quantity a plus c, all over b.',
     'numeric': [('\\frac{3}{7}', 'three cells'),
                 ('+', ''),
                 ('\\frac{2}{7}', 'two more cells'),
                 ('=', ''),
                 ('\\frac{3+2}{7}', 'add the counts'),
                 ('=', ''),
                 ('\\frac{5}{7}', 'total shaded')],
     'read': 'Three sevenths plus two sevenths equals three plus two, all over seven. The total is five '
             'sevenths.',
     'steps': ['Use one strip as the whole. Its seven equal cells each measure 1/7 of a unit. Both amounts '
               'already use the same unit of measurement.',
               'Write the first share as 3 times 1/7. Write the second as 2 times 1/7. The cells do not overlap, '
               'so adding their counts measures the combined region.',
               'Apply the distributive law in reverse. Pull out the common factor 1/7. The remaining count is 3 '
               'plus 2, which equals 5.',
               'Multiply that count by 1/7 to get 5/7. The Python expression a + c updates only the count. '
               'Adding the denominators would change the measuring unit to fourteenths midway through the sum.'],
     'check': 'Two sevenths remain empty. Add them back to the five shaded sevenths. This gives seven sevenths, '
              'exactly one full strip.',
     'plot': ('parts', [(3, 7, 'First'), (2, 7, 'Extra'), (5, 7, 'Combined')]),
     'caption': 'Take the two shaded cells from the Extra strip and place them just after the first three. The '
                'bottom strip shows the combined length.',
     'source': ('OpenStax, Prealgebra 2e, §4.4  Add and subtract fractions with common denominators',
                'https://openstax.org/books/prealgebra-2e/pages/4-4-add-and-subtract-fractions-with-common-denominators'),
     'intro': 'Shade three sevenths of a strip, then two more sevenths in different cells. Which number in the '
              'fraction should stay fixed when you combine the shaded regions?',
     "function": page_f_06},
    "F.07": {'title': 'Add quarters and sixths',
     'rule': [('\\frac{a}{b}', 'first fraction'),
              ('+', ''),
              ('\\frac{c}{d}', 'second fraction'),
              ('=', ''),
              ('\\frac{ad+bc}{bd}', 'same unit')],
     'say': 'A over b plus c over d equals the sum of a times d and b times c, divided by the product of b and '
            'd.',
     'numeric': [('\\frac{1}{4}+\\frac{1}{6}', 'unequal units'),
                 ('=', ''),
                 ('\\frac{1\\times6+4\\times1}{4\\times6}', 'count equal parts'),
                 ('=', ''),
                 ('\\frac{10}{24}', 'before reducing'),
                 ('=', ''),
                 ('\\frac{5}{12}', 'sum')],
     'read': 'One fourth plus one sixth equals one times six plus four times one, all over four times six. Ten '
             'twenty-fourths reduces to five twelfths.',
     'steps': ['Choose a denominator divisible by both 4 and 6. Their product 24 always works for this pair. The '
               'smaller common denominator 12 would also work. It is the first positive multiple of 4 that is '
               'also divisible by 6.',
               'Multiply the numerator and denominator of 1/4 by 6. This gives 6/24. The length is unchanged '
               'because 6/6 equals 1.',
               'Multiply both parts of 1/6 by 4. You get 4/24. Now add the counts 6 and 4 to get 10 pieces of '
               'size 1/24.',
               'Divide 10 and 24 by their common factor 2. The answer is 5/12. The code builds the two counts '
               'separately. The Fraction constructor reduces their sum automatically.'],
     'check': 'One sixth is smaller than one quarter. Adding two quarters would give one half. Your sum is '
              'smaller by exactly one twelfth.',
     'plot': ('parts', [(3, 12, '1/4'), (2, 12, '1/6'), (5, 12, 'Sum')]),
     'caption': 'The drawing uses twelfths. Every two twenty-fourths make one of these cells. The same sum now '
                'takes only three plus two cells.',
     'source': ('OpenStax, Prealgebra 2e, §4.5  Add and subtract fractions with different denominators',
                'https://openstax.org/books/prealgebra-2e/pages/4-5-add-and-subtract-fractions-with-different-denominators'),
     'intro': 'Add one quarter and one sixth. Predict whether the sum should reach one half. How can you make '
              'both pieces the same size before you count them?',
     "function": page_f_07},
    "F.08": {'title': 'Subtract past zero',
     'rule': [('\\frac{a}{b}', 'initial position'),
              ('-', ''),
              ('\\frac{c}{d}', 'amount removed'),
              ('=', ''),
              ('\\frac{ad-bc}{bd}', 'final position')],
     'say': 'A over b minus c over d equals a times d minus b times c, all divided by b times d.',
     'numeric': [('\\frac{1}{3}-\\frac{3}{4}', 'subtract'),
                 ('=', ''),
                 ('\\frac{1\\times4-3\\times3}{3\\times4}', 'common scale'),
                 ('=', ''),
                 ('\\frac{4-9}{12}', 'signed count'),
                 ('=', ''),
                 ('-\\frac{5}{12}', 'position')],
     'read': 'One third minus three quarters equals one times four minus three times three, all over three times '
             'four. Four minus nine, all over twelve, gives negative five twelfths.',
     'steps': ['Use twelfths as the unit for each step. Multiply the two parts of 1/3 by 4. The starting '
               'position is four twelfths to the right of zero.',
               'Multiply the two parts of 3/4 by 3. This converts the full movement to nine steps of one twelfth '
               'each, all to the left. Keep the order of the subtraction because it specifies the direction.',
               'After four steps left you reach zero. Five of the nine steps remain. Take those five steps left '
               'to reach negative five twelfths.',
               'The final position has a minus sign. Its distance from zero is the positive length 5/12. Python '
               'computes this distance with abs, the absolute value operation.'],
     'check': 'Reverse the movement by adding nine twelfths. Negative five twelfths plus nine twelfths is four '
              'twelfths, or one third.',
     'plot': ('line', 'Steps to the left', 'Position (twelfths)', [0, 4, 9], [4, 0, -5]),
     'caption': 'The vertical scale counts twelfths. Moving four steps takes the height from 4 to 0. The last '
                'five steps take it below zero.',
     'source': ('OpenStax, Prealgebra 2e, §4.5  Add and subtract fractions with different denominators',
                'https://openstax.org/books/prealgebra-2e/pages/4-5-add-and-subtract-fractions-with-different-denominators'),
     'intro': 'Start at one third on a number line and move left by three quarters. Predict the sign of your '
              'final position. How far from zero will you land?',
     "function": page_f_08},
    "F.09": {'title': 'Take a fraction of a fraction',
     'rule': [('\\frac{a}{b}', 'share to keep'),
              ('\\times', ''),
              ('\\frac{c}{d}', 'initial region'),
              ('=', ''),
              ('\\frac{ac}{bd}', 'share of whole')],
     'say': 'A over b times c over d equals a times c divided by the product of b and d.',
     'numeric': [('\\frac{2}{3}', 'rows to keep'),
                 ('\\times', ''),
                 ('\\frac{3}{5}', 'chosen columns'),
                 ('=', ''),
                 ('\\frac{2\\times3}{3\\times5}', 'selected cells'),
                 ('=', ''),
                 ('\\frac{2}{5}', 'area')],
     'read': 'Two thirds times three fifths equals the product of two and three divided by the product of three '
             'and five. Six fifteenths reduces to two fifths.',
     'steps': ['Divide a unit square into five equal columns. Select three columns. Their total area is 3/5 of '
               'the square.',
               'Draw three equal rows across the entire square. The grid now has 3 times 5, or 15, equal cells. '
               'The selected columns contain 3 times 3, or 9, of those cells.',
               'Keep two of the three rows inside the selected columns. Each kept row contains three selected '
               'cells. You retain 6 cells out of the original 15.',
               'Divide both counts by 3 to obtain 2/5. In Python, the first Fraction measures the share within '
               'the selected region. Multiplication converts that share to a fraction of the whole square.'],
     'check': 'One third of the original nine cells was discarded. Those three cells occupy 1/5 of the square. '
              'Adding the discarded and retained areas gives 3/5.',
     'plot': ('parts', [(9, 15, 'Initial'), (6, 15, 'Kept'), (3, 15, 'Discarded')]),
     'caption': 'Each strip arranges the 15 cells in a row. Two groups of three cells remain shaded in the Kept '
                'strip.',
     'source': ('OpenStax, Prealgebra 2e, §4.2  Multiply and divide fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-2-multiply-and-divide-fractions'),
     'intro': 'Keep two thirds of a region that covers three fifths of a unit square. Should the selected area '
              'be larger or smaller than three fifths?',
     "function": page_f_09},
    "F.10": {'title': 'Count groups by dividing fractions',
     'rule': [('\\frac{a}{b}', 'amount'),
              ('\\div', ''),
              ('\\frac{c}{d}', 'group size'),
              ('=', ''),
              ('\\frac{a}{b}\\times\\frac{d}{c}', 'use the reciprocal')],
     'say': 'A over b divided by c over d equals a over b times d over c. The divisor must be nonzero.',
     'numeric': [('\\frac{5}{6}\\div\\frac{2}{3}', 'how many groups?'),
                 ('=', ''),
                 ('\\frac{5}{6}\\times\\frac{3}{2}', 'invert the divisor'),
                 ('=', ''),
                 ('\\frac{15}{12}', 'before reducing'),
                 ('=', ''),
                 ('\\frac{5}{4}', 'groups')],
     'read': 'Five sixths divided by two thirds equals five sixths times three halves. Fifteen twelfths reduces '
             'to five fourths of a group.',
     'steps': ['Express the group size in sixths. Two thirds is four sixths. The available amount contains five '
               'sixths, enough for one full group with one sixth left.',
               'Compare the leftover with the size of a group. A group contains four sixths. One sixth is one of '
               'those four pieces, so it fills a quarter of another group.',
               'To derive the rule, multiply both the amount and group size by 3/2. Scaling both by the same '
               'positive factor preserves how many groups fit. The group size becomes 1.',
               'The amount becomes 15/12. Divide both counts by 3 to get 5/4. Python can divide Fraction objects '
               'directly or multiply by the reciprocal.'],
     'check': 'Multiply the group count by the size of one group. Five fourths times two thirds gives ten '
              'twelfths, which reduces to the original five sixths.',
     'plot': ('parts', [(5, 6, 'Available'), (4, 6, 'One group'), (1, 6, 'Left over')]),
     'caption': 'Measure the leftover against the middle strip’s four shaded cells. One leftover cell equals one '
                'quarter of a group.',
     'source': ('OpenStax, Prealgebra 2e, §4.2  Multiply and divide fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-2-multiply-and-divide-fractions'),
     'intro': 'You have five sixths of a unit. One group measures two thirds of a unit. Predict how many groups '
              'you can form if a partial group is allowed.',
     "function": page_f_10},
    "F.11": {'title': 'Reserve a share of a memory pool',
     'rule': [('R', 'reserved memory'),
              ('=', ''),
              ('\\frac{a}{b}', 'share'),
              ('\\times', ''),
              ('M', 'memory pool')],
     'say': 'Reserved memory R equals the share a over b times the usable memory M.',
     'numeric': [('R', 'cache size'),
                 ('=', ''),
                 ('\\frac{3}{8}', 'reserved share'),
                 ('\\times', ''),
                 ('64\\,\\mathrm{GiB}', 'usable pool'),
                 ('=', ''),
                 ('24\\,\\mathrm{GiB}', 'reserved memory')],
     'read': 'The cache reserves three eighths of sixty-four gibibytes, which is twenty-four gibibytes.',
     'steps': ['Take the 64 GiB of usable memory as the whole. The fraction specifies a share of this pool. It '
               'carries no units, so multiplying by the pool size leaves the result in GiB.',
               'Divide 64 by 8. Each of the eight equal portions contains 8 GiB. Multiplying 8 by 8 reconstructs '
               'the original capacity.',
               'Reserve three of these portions. Adding 8 three times gives 24 GiB for the cache. The Python '
               'variable reserved records this amount.',
               'Subtract 24 from 64 to get 40 GiB for other work. That exceeds 32 GiB by 8 GiB. This budget '
               'assumes the entire pool can be divided without any further reservations or allocation overhead.'],
     'check': 'The free share is five eighths. Five portions of 8 GiB give 40 GiB. The free and reserved amounts '
              'add back to 64 GiB.',
     'plot': ('bars', 'Memory (GiB)', ['Pool', 'Cache', 'Free'], [64, 24, 40]),
     'caption': 'The first bar measures the entire pool. The next two bars divide it between the cache and other '
                'work. Add just those two to recover the first.',
     'source': ('OpenStax, Prealgebra 2e, §4.2  Multiply and divide fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-2-multiply-and-divide-fractions'),
     'intro': 'A lab has 64 gibibytes (GiB) of usable memory. It reserves three eighths for a cache. Predict '
              'whether at least 32 GiB will remain available for other work.',
     "function": page_f_11},
    "F.12": {'title': 'Cut full lengths and keep the remainder',
     'rule': [('n', 'complete badges'),
              ('=', ''),
              ('\\left\\lfloor L/s\\right\\rfloor', 'whole groups'),
              (',\\quad', ''),
              ('r', 'length left'),
              ('=', ''),
              ('L-ns', 'after cutting')],
     'say': 'The number n is the floor of length L divided by size s. The remaining length r equals L minus n '
            'times s.',
     'numeric': [('n=\\left\\lfloor\\frac{7/8}{3/16}\\right\\rfloor', 'how many fit'),
                 ('=', ''),
                 ('4', 'full badges'),
                 (',\\quad', ''),
                 ('r=\\left(\\frac{7}{8}-4\\times\\frac{3}{16}\\right)\\,\\mathrm{m}', 'unused length'),
                 ('=', ''),
                 ('\\frac{1}{8}\\,\\mathrm{m}', 'ribbon left')],
     'read': 'Take the floor of seven eighths divided by three sixteenths to get four badges. Seven eighths '
             'minus four times three sixteenths leaves one eighth of a metre.',
     'steps': ['Use one metre as the unit. Seven eighths equals fourteen sixteenths. Each badge needs three of '
               'these smaller pieces. Count how many groups of three fit into fourteen.',
               'Four groups use twelve pieces. A fifth would require fifteen, one more than you have. The floor '
               'operation selects the greatest integer at or below the quotient. Here the quotient is four and '
               'two thirds.',
               'In Python, the double slash performs floor division. The two lengths use the same unit, so their '
               'quotient counts groups. Only complete groups produce badges.',
               'Subtract 12/16 metre from 14/16 metre. The remaining 2/16 metre reduces to 1/8 metre. Keep this '
               'length separate from the number of badges.'],
     'check': 'Four lengths of 3/16 metre plus 1/8 metre give 14/16 metre. The leftover is smaller than one '
              'required length.',
     'plot': ('parts', [(14, 16, 'On hand'), (12, 16, 'Used'), (2, 16, 'Spare')]),
     'caption': 'Each cell measures 1/16 metre. The Used strip contains four groups of three shaded cells. The '
                'Spare strip falls one cell short of another badge.',
     'source': ('OpenStax, Prealgebra 2e, §4.2  Multiply and divide fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-2-multiply-and-divide-fractions'),
     'intro': 'A maker has 7/8 metre of ribbon. Each badge needs 3/16 metre. Can the maker finish five badges? '
              'Assume each cut uses no extra ribbon.',
     "function": page_f_12},
    "F.13": {'title': 'Recover a tank’s full capacity',
     'rule': [('\\frac{a}{b}C', 'share of capacity'),
              ('=', ''),
              ('V', 'observed volume'),
              ('\\Longrightarrow', ''),
              ('C', 'full capacity'),
              ('=', ''),
              ('\\frac{b}{a}V', 'undo the share')],
     'say': 'If a over b times the capacity C equals the volume V, then C equals b over a times V, provided a '
            'and b are nonzero.',
     'numeric': [('\\frac{3}{5}C', 'water in tank'),
                 ('=', ''),
                 ('36\\,\\mathrm{L}', 'measurement'),
                 ('\\Longrightarrow', ''),
                 ('C=\\frac{5}{3}\\times36\\,\\mathrm{L}', 'recover capacity'),
                 ('=', ''),
                 ('60\\,\\mathrm{L}', 'full tank')],
     'read': 'Three fifths of capacity C equals thirty-six litres. C equals five thirds times thirty-six litres, '
             'or sixty litres.',
     'steps': ['Label the unknown full capacity C. The 36 litres occupy three of five equal portions by volume. '
               'The reading refers to the water already present.',
               'Divide the observed volume by 3. One portion contains 12 litres. All five portions together hold '
               '5 times 12 litres, or 60 litres.',
               'Now derive the same calculation from the equation. Multiply both sides by 5/3. The factor beside '
               'C becomes 15/15, which equals 1. The other side becomes 5/3 times 36 litres.',
               'The code divides by the known fraction to undo the original multiplication. This works because '
               'the share is positive. An empty tank reading alone would give no information about capacity.'],
     'check': 'Find three fifths of 60 litres. Each fifth holds 12 litres, so three fifths return 36 litres. The '
              'other two fifths hold 24 litres.',
     'plot': ('bars', 'Volume (litres)', ['One fifth', 'Water', 'Capacity'], [12, 36, 60]),
     'caption': 'The measured volume spans three copies of the smallest bar. The capacity spans five copies. The '
                'difference spans two copies.',
     'source': ('OpenStax, Prealgebra 2e, §4.7  Solve equations with fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-7-solve-equations-with-fractions'),
     'intro': 'A tank contains 36 litres of water. A gauge reports that this is three fifths of the tank’s '
              'capacity by volume. Should the full capacity be above or below 36 litres?',
     "function": page_f_13},
    "F.14": {'title': 'Combine two seed trays fairly',
     'rule': [('p', 'pooled fraction'), ('=', ''), ('\\frac{s_A+s_B}{n_A+n_B}', 'sprouts over seeds')],
     'say': 'The pooled fraction p equals sprouts in A plus sprouts in B, all divided by seeds in A plus seeds '
            'in B.',
     'numeric': [('p', 'combined share'),
                 ('=', ''),
                 ('\\frac{2+8}{4+10}', 'pool the counts'),
                 ('=', ''),
                 ('\\frac{10}{14}', 'ten sprouts'),
                 ('=', ''),
                 ('\\frac{5}{7}', 'fraction sprouted')],
     'read': 'The pooled fraction equals two plus eight, all over four plus ten. Ten fourteenths reduces to five '
             'sevenths.',
     'steps': ['Give every seed one vote. Use s for the count of sprouts and n for the number of seeds planted. '
               'The letters A and B identify the two disjoint groups.',
               'Combine the counts. Two plus eight gives ten sprouts. Four plus ten gives fourteen seeds. '
               'Dividing the first total by the second gives 10/14, or 5/7.',
               'Why can we add both counts here? We are building a new whole of fourteen seeds. Adding two '
               'fractions of one fixed whole would answer a different question.',
               'A simple average of 1/2 and 4/5 gives 13/20. That gives each tray equal weight even though tray '
               'B contains ten of the fourteen seeds. The pooled rate lies closer to B.'],
     'check': 'Four seeds failed to sprout. Their share is 4/14, or 2/7. The two outcomes account for 5/7 plus '
              '2/7, exactly one.',
     'plot': ('parts', [(2, 4, 'Tray A'), (8, 10, 'Tray B'), (10, 14, 'All seeds')]),
     'caption': 'Each strip has the same display width. One cell represents one seed within that group. Compare '
                'the shaded lengths to compare the rates.',
     'source': ('OpenStax, Prealgebra 2e, §4.1  Visualize fractions',
                'https://openstax.org/books/prealgebra-2e/pages/4-1-visualize-fractions'),
     'intro': 'Two of four seeds sprout in tray A. Eight of ten sprout in tray B. Would the fraction across all '
              'seeds lie closer to the rate in tray A or in tray B?',
     "function": page_f_14},
    "F.15": {'title': 'Track one source through attention',
     'rule': [('u_{j,c}', 'contribution'),
              ('=', ''),
              ('\\frac{m_j}{\\sum_{i=1}^{T}m_i}', 'source share'),
              ('\\times', ''),
              ('V_{j,c}', 'one feature')],
     'say': 'U sub j comma c equals mass j divided by the sum of masses i from one through T, all multiplied by '
            'V sub j comma c.',
     'numeric': [('u_{1,1}', 'source 1, feature 1'),
                 ('=', ''),
                 ('\\frac{2}{2+3+1}', 'first share'),
                 ('\\times', ''),
                 ('12', 'feature value'),
                 ('=', ''),
                 ('4', 'contribution')],
     'read': 'U sub one comma one equals two divided by the sum of two, three and one, times twelve. The first '
             'source contributes four.',
     'steps': ['Start after exponentiation in one attention row. Each mass m is a positive number from a visible '
               'score. Here T counts three visible sources. Hold feature c at 1.',
               'Add 2, 3 and 1 to get the total mass 6. The first source owns two of those six parts. Its weight '
               'reduces to 1/3, which is less than half.',
               'Multiply this weight by the first feature value 12. Split 12 into three equal parts and keep '
               'one. The contribution is 4 in the same units as the feature.',
               'Python index 0 selects source 1. The other sources have their own values. You would need their '
               'contributions before reporting the full output feature.'],
     'check': 'The source shares add to 2/6 plus 3/6 plus 1/6, exactly one. Doubling every mass leaves each '
              'share unchanged.',
     'plot': ('parts', [(2, 6, 'Source 1'), (3, 6, 'Source 2'), (1, 6, 'Source 3')]),
     'caption': 'The strips show shares of total mass. The first strip supplies the multiplier 2/6. The value 12 '
                'enters only after the share is known.',
     'source': ('Vaswani et al., Attention Is All You Need (2017), §3.2.1, Eq. (1)',
                'https://arxiv.org/pdf/1706.03762#page=4'),
     'intro': 'A toy decoder assigns three visible sources positive masses 2, 3 and 1. The first source supplies '
              '12 in one feature. Will it contribute more or less than half of 12?',
     "function": page_f_15},
    "02.A": {'title': 'What makes a rule a function?',
     'intro': 'A function promises exactly one result for every allowed input. It can keep that promise with a '
              'lookup table. Suppose the token IDs 0, 1 and 2 stand for three words. Each table entry stores the '
              'length of one word. Can two IDs have the same length?',
     'rule': [('f(i)', 'output at ID i'), ('=', ''), ('L[i]', 'table lookup')],
     'say': 'F of i equals the entry in table L at index i.',
     'numeric': [('f(2)', 'third ID'),
                 ('=', ''),
                 ('[4,6,4]_{2}', 'index from zero'),
                 ('=', ''),
                 ('4', 'word length')],
     'read': 'F of two equals the entry at index two in the list four, six, four. That entry is four.',
     'steps': ['The domain is the set of inputs we accept. Here it contains exactly the three IDs. The codomain '
               'is the set we choose to hold the outputs. Choose the nonnegative integers, since lengths count '
               'letters.',
               'Place the lengths in ID order. Like a C array, this table counts from zero. Move past entries 0 '
               'and 1 to reach entry 2. That slot contains 4, so the function returns 4.',
               'Check each ID in turn. Each has a single height on the graph. The range, or set of outputs '
               'reached, contains just 4 and 6. A repeated 4 still counts as one member of this set.',
               'If one ID had two assigned lengths, the lookup would be ambiguous. Two IDs can safely share a '
               'length.'],
     'check': 'ID 3 has no entry. A negative Python index can reach a list item, so test both ends of the ID '
              'range before reading the table.',
     'plot': ('dots', 'Token ID', 'Letters', [0, 1, 2], [4, 6, 4]),
     'caption': 'Read upward from ID 2 to height 4. A horizontal line can meet this graph twice. A vertical line '
                'meets it at most once.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.1  Functions and function notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-1-functions-and-function-notation'),
     "function": page_02_a},
    "02.B": {'title': 'Substitute the entire input',
     'intro': 'In f(x), the letter x stands for a value you can supply. The parentheses show where the argument '
              'goes. Now suppose the rule contains the same x twice. Before calculating, decide whether the two '
              'copies must receive the same sign when the input is negative.',
     'rule': [('f(x)', 'output'), ('=', ''), ('x^2', 'square the input'), ('+', ''), ('2x', 'double the input')],
     'say': 'F of x equals x squared plus two times x.',
     'numeric': [('f(-3)', 'input'),
                 ('=', ''),
                 ('(-3)^2', 'square'),
                 ('+', ''),
                 ('2(-3)', 'double'),
                 ('=', ''),
                 ('3', 'sum')],
     'read': 'F of negative three equals negative three in parentheses squared, plus two times negative three. '
             'The result is three.',
     'steps': ['Write the input in parentheses everywhere the rule contains x. This preserves the sign of the '
               'value even when the next operation raises it to a power.',
               'Square the whole input. Negative three times negative three gives positive nine. In Python, the '
               'expression -3**2 would first square 3 and then negate the result. Parentheses make the intended '
               'order explicit.',
               'Use the same input in the second term. Twice negative three is negative six. Add that signed '
               'contribution to nine. Moving six places left from nine leaves three.',
               'Check the result by factoring. Both terms contain x, so their sum equals x times the quantity x '
               'plus two. At negative three the two factors are negative three and negative one.'],
     'check': 'Changing the input from negative three to positive three leaves the square fixed. Which term '
              'changes sign? Use that term to explain the difference in heights.',
     'plot': ('dots', 'Input x', 'f(x)', [-3, -2, -1, 0, 1], [3, 0, -1, 0, 3]),
     'caption': 'The leftmost dot is the computed pair (−3, 3). The inputs −2 and 0 both produce zero. The dots '
                'show only the five sampled inputs.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.1  Functions and function notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-1-functions-and-function-notation'),
     "function": page_02_b},
    "02.C": {'title': 'Decide which inputs are legal',
     'intro': 'A program splits 24 identical tasks among workers. Each worker must receive the same whole number '
              'of tasks, and each task must run on one worker. The division rule alone does not tell us which '
              'jobs we can schedule this way. Would five workers qualify?',
     'rule': [('q(n)', 'tasks per worker'),
              ('=', ''),
              ('\\frac{T}{n}', 'tasks over workers'),
              (',\\quad', ''),
              ('n\\mid T', 'divides exactly')],
     'say': 'Q of n equals T divided by n, where the positive integer n divides T exactly.',
     'numeric': [('q(6)', 'six workers'),
                 ('=', ''),
                 ('\\frac{24}{6}', 'share 24 tasks'),
                 ('=', ''),
                 ('4', 'tasks each'),
                 (',\\quad', ''),
                 ('6\\mid 24', 'no remainder')],
     'read': 'Q of six equals twenty-four divided by six, which gives four tasks each. Six divides twenty-four '
             'exactly.',
     'steps': ['Call the number of tasks T and the worker count n. Multiplying the count by the tasks per worker '
               'must recover T. Division undoes that multiplication when the count is positive.',
               'Zero workers would require division by zero. A fraction of a worker is outside this model. Keep '
               'positive integers, then check the additional constraint that no task can be split.',
               'Five workers could each take four tasks, but that would leave four tasks unassigned. Python '
               'gives this leftover count with the remainder operator %. A nonzero remainder disqualifies the '
               'input.',
               'Six workers each take four tasks. Six times four accounts for the full workload. Enumerating '
               'positive divisors through 24 finds every possible worker count.'],
     'check': 'Integer division alone would return 4 for both five and six workers. Only the remainder reveals '
              'which plan meets the equal-work constraint.',
     'plot': ('dots', 'Workers', 'Tasks per worker', [1, 2, 3, 4, 6, 8, 12, 24], [24, 12, 8, 6, 4, 3, 2, 1]),
     'caption': 'The gap at five workers is deliberate. Drawing a line between allowed counts would suggest '
                'schedules the rule excludes.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.2  Domain and range',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-2-domain-and-range'),
     "function": page_02_c},
    "02.D": {'title': 'Can you recover the input?',
     'intro': 'Suppose a sensor reports the square of a signed displacement. Given a reading of 16, can you tell '
              'whether the sensor moved left or right? Solving backward requires knowing which inputs the '
              'function admitted. A unique forward output alone cannot guarantee a unique backward answer.',
     'rule': [('f(x)', 'square'), ('=', ''), ('x^2', 'input squared'), ('=', ''), ('f(-x)', 'opposite input')],
     'say': 'F of x equals x squared, which also equals f of negative x.',
     'numeric': [('f(4)', 'right'),
                 ('=', ''),
                 ('4^2', 'square'),
                 ('=', ''),
                 ('16', 'reading'),
                 ('=', ''),
                 ('f(-4)', 'left')],
     'read': 'F of four equals four squared, which is sixteen. That is also f of negative four.',
     'steps': ['On the full real line, every input has one square. Reversing a displacement changes the signs of '
               'both factors. Those sign changes cancel in the product.',
               'At height 16 there are two points, one above negative four and one above positive four. A '
               'horizontal line through the reading therefore gives two candidate inputs. The reading alone '
               'cannot distinguish them.',
               'Restrict the domain to displacements at or to the right of zero. The negative candidate '
               'disappears. Among nonnegative numbers a larger input has a larger square, so a reading now has '
               'at most one input.',
               'Choose the nonnegative reals as the codomain too. Every allowed reading has a nonnegative square '
               'root. On these sets the square root reverses squaring.'],
     'check': 'The square root symbol returns the nonnegative root for a nonnegative real input. Solving a '
              'square equation can require both signs. At zero the two agree.',
     'plot': ('line',
              'Signed displacement',
              'Squared displacement',
              [-5.0,
               -4.9,
               -4.8,
               -4.7,
               -4.6,
               -4.5,
               -4.4,
               -4.3,
               -4.2,
               -4.1,
               -4.0,
               -3.9,
               -3.8,
               -3.7,
               -3.6,
               -3.5,
               -3.4,
               -3.3,
               -3.2,
               -3.1,
               -3.0,
               -2.9,
               -2.8,
               -2.7,
               -2.6,
               -2.5,
               -2.4,
               -2.3,
               -2.2,
               -2.1,
               -2.0,
               -1.9,
               -1.8,
               -1.7,
               -1.6,
               -1.5,
               -1.4,
               -1.3,
               -1.2,
               -1.1,
               -1.0,
               -0.9,
               -0.8,
               -0.7,
               -0.6,
               -0.5,
               -0.4,
               -0.3,
               -0.2,
               -0.1,
               0.0,
               0.1,
               0.2,
               0.3,
               0.4,
               0.5,
               0.6,
               0.7,
               0.8,
               0.9,
               1.0,
               1.1,
               1.2,
               1.3,
               1.4,
               1.5,
               1.6,
               1.7,
               1.8,
               1.9,
               2.0,
               2.1,
               2.2,
               2.3,
               2.4,
               2.5,
               2.6,
               2.7,
               2.8,
               2.9,
               3.0,
               3.1,
               3.2,
               3.3,
               3.4,
               3.5,
               3.6,
               3.7,
               3.8,
               3.9,
               4.0,
               4.1,
               4.2,
               4.3,
               4.4,
               4.5,
               4.6,
               4.7,
               4.8,
               4.9,
               5.0],
              [25.0,
               24.010000000000005,
               23.04,
               22.090000000000003,
               21.159999999999997,
               20.25,
               19.360000000000003,
               18.49,
               17.64,
               16.81,
               16.0,
               15.209999999999999,
               14.44,
               13.690000000000001,
               12.96,
               12.25,
               11.559999999999999,
               10.889999999999999,
               10.240000000000002,
               9.610000000000001,
               9.0,
               8.41,
               7.839999999999999,
               7.290000000000001,
               6.760000000000001,
               6.25,
               5.76,
               5.289999999999999,
               4.840000000000001,
               4.41,
               4.0,
               3.61,
               3.24,
               2.8899999999999997,
               2.5600000000000005,
               2.25,
               1.9599999999999997,
               1.6900000000000002,
               1.44,
               1.2100000000000002,
               1.0,
               0.81,
               0.6400000000000001,
               0.48999999999999994,
               0.36,
               0.25,
               0.16000000000000003,
               0.09,
               0.04000000000000001,
               0.010000000000000002,
               0.0,
               0.010000000000000002,
               0.04000000000000001,
               0.09,
               0.16000000000000003,
               0.25,
               0.36,
               0.48999999999999994,
               0.6400000000000001,
               0.81,
               1.0,
               1.2100000000000002,
               1.44,
               1.6900000000000002,
               1.9599999999999997,
               2.25,
               2.5600000000000005,
               2.8899999999999997,
               3.24,
               3.61,
               4.0,
               4.41,
               4.840000000000001,
               5.289999999999999,
               5.76,
               6.25,
               6.760000000000001,
               7.290000000000001,
               7.839999999999999,
               8.41,
               9.0,
               9.610000000000001,
               10.240000000000002,
               10.889999999999999,
               11.559999999999999,
               12.25,
               12.96,
               13.690000000000001,
               14.44,
               15.209999999999999,
               16.0,
               16.81,
               17.64,
               18.49,
               19.360000000000003,
               20.25,
               21.159999999999997,
               22.090000000000003,
               23.04,
               24.010000000000005,
               25.0]),
     'caption': 'Trace horizontally at height 16. Cover the left half of the curve and trace again. The '
                'restriction changes the number of possible inputs.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.7  Inverse functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-7-inverse-functions'),
     "function": page_02_d},
    "02.E": {'title': 'Pass one result into another rule',
     'intro': 'A data processing pipeline first subtracts a reference value from a measurement and then doubles '
              'the difference. Function composition names the rule that performs both operations in sequence. '
              'Predict whether doubling the measurement first and subtracting the same reference afterward would '
              'give the same result.',
     'rule': [('(g\\circ f)(x)', 'combined rule'), ('=', ''), ('g', 'outer rule'), ('(f(x))', 'inner result')],
     'say': 'G composed with f, evaluated at x, equals g of the quantity f of x.',
     'numeric': [('(g\\circ f)(7)', 'start at seven'),
                 ('=', ''),
                 ('2', 'outer scale'),
                 ('(7-3)', 'inner difference'),
                 ('=', ''),
                 ('8', 'final output')],
     'read': 'G composed with f at seven equals two times the quantity seven minus three, which gives eight.',
     'steps': ['Let f subtract 3 and let g double its argument. Start with the letter closest to the original '
               'input in the nested expression. The output from f must be a legal input to g.',
               'Supply 7 to f. Subtracting the reference value of 3 leaves a deviation of 4. Pass that entire '
               'result to g. The outer rule doubles 4 and returns 8.',
               'Distribute the factor of two across the difference. The combined rule doubles the measurement '
               'and subtracts twice the reference. The reference contributes a total subtraction of 6.',
               'Reverse the order. The first operation doubles 7 to give 14. Subtracting only 3 now leaves 11. '
               'The three-unit gap follows from doubling the reference in just one ordering.'],
     'check': 'In Python, g(f(x)) evaluates f(x) before calling g. If f returns a vector and g accepts only a '
              'number, check the expected shape before composing them.',
     'plot': ('bars', 'Value', ['f(7)', 'g(f(7))', 'f(g(7))'], [4, 8, 11]),
     'caption': 'The first bar supplies the value doubled in the second bar. The third bar follows the opposite '
                'order. These are three calculations.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.4  Composition of functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-4-composition-of-functions'),
     "function": page_02_e},
    "02.F": {'title': 'Undo operations in reverse order',
     'intro': 'Imagine a reversible encoder for an instrument reading. It multiplies the reading by a nonzero '
              'scale and then adds an offset. The stored number is all you see. To reconstruct the reading, '
              'which operation should you undo first? The answer follows from how the expression is grouped.',
     'rule': [('f(x)=ax+b', 'forward rule'),
              ('\\quad', ''),
              ('f^{-1}(y)', 'inverse rule'),
              ('=', ''),
              ('\\frac{y-b}{a}', 'remove offset first')],
     'say': 'F of x equals a times x plus b. F inverse of y equals the quantity y minus b, divided by a.',
     'numeric': [('f(5)=3(5)+2', 'encode'),
                 ('=', ''),
                 ('17', 'stored value'),
                 ('\\quad', ''),
                 ('f^{-1}(17)=\\frac{17-2}{3}', 'decode'),
                 ('=', ''),
                 ('5', 'recovered')],
     'read': 'F of five is three times five plus two, or seventeen. F inverse of seventeen is seventeen minus '
             'two, all divided by three. That returns five.',
     'steps': ['Call the stored value y. The last operation that produced y was adding b. Subtract b from both '
               'sides of the equality. This preserves equality and leaves the scaled input on the other side.',
               'Divide both sides by a. The coefficient of x becomes one because a divided by itself is one for '
               'a nonzero scale. The rule now takes the stored value as its input.',
               'In this encoder, subtract 2 from 17 to recover 15. Divide 15 by 3 to recover 5. Check the answer '
               'by sending 5 through the forward calculation again.',
               'The superscript negative one attached to a function name denotes the inverse here. Taking the '
               'reciprocal of the output would produce a different operation.'],
     'check': 'At scale zero all inputs give the same stored value. Division by the scale fails precisely when '
              'the measurement loses all input information.',
     'plot': ('line', 'Stored value y', 'Recovered input', [2, 5, 8, 11, 14, 17, 20], [0, 1, 2, 3, 4, 5, 6]),
     'caption': 'On the inverse graph the stored value is horizontal. Start at 17 and read up to the point with '
                'recovered input 5.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.7  Inverse functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-7-inverse-functions'),
     "function": page_02_f},
    "03.A": {'title': 'Build a line from repeated additions',
     'intro': 'A data block starts with a 12-byte header. Each record adds 5 bytes. Before writing a formula, '
              'picture one header followed by a row of identical records. If the block holds twice as many '
              'records, should its total size also double? Decide which bytes are repeated.',
     'rule': [('B(n)', 'total bytes'), ('=', ''), ('mn', 'record bytes'), ('+', ''), ('b', 'fixed header')],
     'say': 'B of n equals m times n plus b.',
     'numeric': [('B(4)', 'four records'),
                 ('=', ''),
                 ('5(4)', 'five bytes each'),
                 ('+', ''),
                 ('12', 'one header'),
                 ('=', ''),
                 ('32', 'total bytes')],
     'read': 'B of four equals five times four plus twelve. That gives thirty-two bytes.',
     'steps': ['Use n to count records. At zero records the block still contains its header. This gives the '
               'output at zero, called the vertical intercept. Here the constant b is 12 bytes.',
               'One record changes the size by 5 bytes. Two records change it by 5 plus 5 bytes. Repeating the '
               'same addition n times gives 5 times n. The rate m has units of bytes per record.',
               'Multiply the rate by the record count. The count units cancel, leaving bytes. The two terms can '
               'now be added because both measure bytes. Four records contribute 20 bytes beside the 12-byte '
               'header.',
               'Doubling the count doubles only the record bytes. The one header explains why doubling the '
               'complete size would overcount.'],
     'check': 'A record count must be a nonnegative integer. The points lie on a straight line, but the model '
              'provides no meaning for a fraction of a record.',
     'plot': ('dots',
              'Records',
              'Block size (bytes)',
              [0, 1, 2, 3, 4, 5, 6, 7, 8],
              [12, 17, 22, 27, 32, 37, 42, 47, 52]),
     'caption': 'The first point sits 12 bytes above zero. The gap between adjacent heights is always 5 bytes, '
                'even though the total size increases.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
     "function": page_03_a},
    "03.B": {'title': 'Why the intercept cancels',
     'intro': 'A slope is a ratio of changes. It tells how much the output changes per unit of input. For the '
              'rule f(x) = mx + b, keep the two parameters m and b fixed. Predict whether the same input step '
              'produces different output changes at different starting positions.',
     'rule': [('f(x+h)', 'new height'), ('-', ''), ('f(x)', 'old height'), ('=', ''), ('mh', 'rate times step')],
     'say': 'F of the quantity x plus h, minus f of x, equals m times h.',
     'numeric': [('f(2+3)', 'new height 17'),
                 ('-', ''),
                 ('f(2)', 'old height 11'),
                 ('=', ''),
                 ('2(3)', 'rate times step'),
                 ('=', ''),
                 ('6', 'change')],
     'read': 'F of the quantity two plus three, minus f of two, equals two times three. The change is six.',
     'steps': ['Call the signed input step h. Multiply the new input x plus h by m. Distribute m to get mx plus '
               'mh, then add the intercept b.',
               'Subtract the entire original output. The old product mx cancels the matching new product. The '
               'old intercept b cancels the matching new intercept. The only term left is mh.',
               'If h is nonzero, divide that change by h. The ratio equals m at every starting position. This is '
               'why a straight line has one slope regardless of where you measure it.',
               'Choose m equal to 2 and b equal to 7. At input 2 the output is 11. Move right three units to '
               'input 5. The output becomes 17. The difference is 6.'],
     'check': 'At h equal to zero the output change is zero. Dividing that change by a zero input step cannot '
              'measure a slope. Choose two different inputs.',
     'plot': ('line', 'Input x', 'Output f(x)', [0, 1, 2, 3, 4, 5, 6], [7, 9, 11, 13, 15, 17, 19]),
     'caption': 'Read the heights at 2 and 5. Move across 3 and up 6. The slope is 2 per input unit. The height '
                'at zero plays no role in this ratio.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.3  Rates of change and behavior of graphs',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-3-rates-of-change-and-behavior-of-graphs'),
     "function": page_03_b},
    "03.C": {'title': 'Give a rate its sign and units',
     'intro': 'A full buffer holds 36 megabytes. A process removes 3 megabytes every second and no new data '
              'arrive. Let the vertical coordinate measure how much remains. Before computing a height, decide '
              'whether time moving forward should produce a positive or negative change on this axis.',
     'rule': [('B(t)', 'amount remaining'),
              ('=', ''),
              ('B_0', 'initial amount'),
              ('+', ''),
              ('rt', 'signed change')],
     'say': 'B of t equals B sub zero plus r times t.',
     'numeric': [('B(5)', 'after five seconds'),
                 ('=', ''),
                 ('36', 'initial MB'),
                 ('+', ''),
                 ('(-3)(5)', 'change in MB'),
                 ('=', ''),
                 ('21', 'remaining MB')],
     'read': 'B of five equals thirty-six plus negative three times five. Twenty-one megabytes remain.',
     'steps': ['Choose the sign from the output being tracked. The amount removed grows by 3 megabytes per '
               'second, while the amount remaining falls by 3. The signed rate r for remaining data is negative '
               'three.',
               'Multiply the rate by the elapsed time. The seconds cancel and the product gives negative 15 '
               'megabytes. Add this signed change to the initial amount of 36 megabytes to obtain 21.',
               'Check conservation. The 15 megabytes removed and 21 left in the buffer account for the entire '
               'initial amount. This gives a check with a different physical meaning.',
               'At 12 seconds the buffer reaches zero. Without new arrivals, the removal rate cannot continue. '
               'Restrict the line to the time before and including that instant.'],
     'check': 'A negative slope can describe positive heights. A line continued past an empty buffer predicts '
              'negative contents. That is a warning about the model’s domain.',
     'plot': ('line', 'Time (s)', 'Data remaining (MB)', [0, 3, 5, 6, 9, 12], [36, 27, 21, 18, 9, 0]),
     'caption': 'Trace from the vertical intercept of 36 MB to the horizontal intercept at 12 seconds. Each '
                'second loses the same 3 MB.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
     "function": page_03_c},
    "03.D": {'title': 'Find a crossing by solving backward',
     'intro': 'At a horizontal intercept the output is zero. Finding one means solving for an input, which '
              'reverses the usual direction of evaluation. Consider a rising line whose height at zero is '
              'negative. On which side of the vertical axis should it cross the horizontal axis?',
     'rule': [('0=mx+b', 'zero output'),
              ('\\quad\\Rightarrow\\quad', ''),
              ('x', 'input at crossing'),
              ('=', ''),
              ('-\\frac{b}{m}', 'nonzero slope')],
     'say': 'Zero equals m times x plus b. For nonzero m, this implies x equals negative b divided by m.',
     'numeric': [('0=4x-10', 'set height to zero'),
                 ('\\quad\\Rightarrow\\quad', ''),
                 ('x', 'crossing'),
                 ('=', ''),
                 ('\\frac{10}{4}', 'undo the scale'),
                 ('=', ''),
                 ('2.5', 'input')],
     'read': 'Zero equals four times x minus ten. Therefore x equals ten divided by four, or two point five.',
     'steps': ['Write the equation with zero in place of y. The input remains unknown. First subtract b from '
               'each side. This removes the fixed part and leaves the equation mx equals negative b.',
               'When m is nonzero, divide both sides by m. Each operation can be reversed, so the result is the '
               'only input that yields zero on the full line.',
               'In the example b is negative ten. Subtracting negative ten means adding ten. The product 4x must '
               'equal 10, so four equal shares of that amount give 2.5 each.',
               'Substitute 2.5 back into the original rule. Four times 2.5 gives 10 and subtracting 10 leaves '
               'zero. The complete point has coordinates (2.5, 0).'],
     'check': 'For a horizontal line, m is zero. A nonzero constant height gives no crossing. If that height is '
              'zero, every permitted input is a solution.',
     'plot': ('line', 'Input x', 'Height y', [0, 1, 2, 2.5, 3, 4], [-10, -6, -2, 0, 2, 6]),
     'caption': 'Look between inputs 2 and 3. The heights at these inputs have opposite signs. Halfway between '
                'them the line reaches zero.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
     "function": page_03_d},
    "03.E": {'title': 'Move a line or turn it',
     'intro': 'The parameters in y = mx + b control different features of the graph. A change in b moves every '
              'height by the same amount. A change in m leaves one input fixed and moves other heights by '
              'different amounts. Which input stays fixed when only the slope changes?',
     'rule': [('y_{\\rm new}-y_{\\rm old}', 'change in height'),
              ('=', ''),
              ('(m_2-m_1)', 'change in slope'),
              ('x', 'fixed input')],
     'say': 'The new height minus the old height equals the quantity m sub two minus m sub one, multiplied by x.',
     'numeric': [('y_{\\rm new}-y_{\\rm old}', 'height difference'),
                 ('=', ''),
                 ('(5-2)', 'slope increase'),
                 ('(-2)', 'input'),
                 ('=', ''),
                 ('-6', 'height change')],
     'read': 'The new height minus the old height equals five minus two in parentheses, times negative two. The '
             'height decreases by six.',
     'steps': ['Write the old and new heights for the same input. Subtract the old expression as a group. The '
               'shared intercept cancels. Both remaining terms contain x, so factor it out.',
               'The result is the slope change multiplied by x. At x equal to zero, this product vanishes. At '
               'positive and negative inputs of equal magnitude the products have opposite signs.',
               'Take the old slope as 2, the new slope as 5 and the shared intercept as 1. At negative two the '
               'original height is negative three. The new height is negative nine. Their difference is negative '
               'six.',
               'Now hold the slope fixed instead. The products cancel, leaving only the difference of the '
               'intercepts. Every input receives the same shift.'],
     'check': 'A larger slope can lower an output when the input is negative. Compare both rules at the same '
              'input before attributing any change to a parameter.',
     'plot': ('line', 'Input x', 'New height minus old', [-2, -1, 0, 1, 2], [-6, -3, 0, 3, 6]),
     'caption': 'This graph shows the difference between two lines. At zero they agree. To the left the steeper '
                'line is lower. To the right it is higher.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
     "function": page_03_e},
    "03.F": {'title': 'Why a bias changes the algebra',
     'intro': 'A model can multiply a feature by a weight and add a bias. This gives an affine function, the '
              'same algebra as a straight line. Linear algebra uses a stricter test for linearity. If you '
              'combine two inputs before evaluating the rule, will you get the sum of the separate outputs?',
     'rule': [('f(u)+f(v)', 'evaluate twice'),
              ('-', ''),
              ('f(u+v)', 'evaluate once'),
              ('=', ''),
              ('b', 'extra bias')],
     'say': 'F of u plus f of v, minus f of the sum u plus v, equals b.',
     'numeric': [('f(2)+f(4)', 'seven plus eleven'),
                 ('-', ''),
                 ('f(6)', 'fifteen'),
                 ('=', ''),
                 ('18-15', 'difference'),
                 ('=', ''),
                 ('3', 'bias')],
     'read': 'F of two plus f of four, minus f of six, equals eighteen minus fifteen. That leaves the bias of '
             'three.',
     'steps': ['Let f multiply its input by m and then add b. One call gives m times u plus b. Another gives m '
               'times v plus b. Their sum contains both products and two copies of the bias.',
               'One call on the sum gives m times the quantity u plus v, then adds b. Distributing m produces '
               'the same two products but only one copy of the bias. Subtraction leaves b.',
               'Set m equal to 2 and b equal to 3. The separate outputs are 7 and 11. The combined input is 6, '
               'giving 15. The difference is exactly 3.',
               'Set b to zero to recover multiplication alone. Distributing multiplication over addition and '
               'moving scalar factors outside the rule then establish linearity.'],
     'check': 'A nonzero output at input zero rules out a linear map. Passing that single test is insufficient '
              'in general. Squaring passes it but fails additivity.',
     'plot': ('bars', 'Value', ['Two calls', 'One call', 'Gap'], [18, 15, 3]),
     'caption': 'Each call adds 3. The gap records the one extra copy introduced by two calls. A layer with a '
                'fixed bias obeys the same accounting.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
     "function": page_03_f},
    "04.A": {'title': 'Count the factors in a power',
     'intro': 'A program makes three choices at each of four steps. Each choice remains available after every '
              'earlier choice. Predict how many paths reach the end. Four groups of three would count choices on '
              'a menu. A complete path requires one choice at every step.',
     'rule': [('P_{k+1}', 'next count'),
              ('=', ''),
              ('b', 'choices per step'),
              ('\\cdot', ''),
              ('P_k', 'current count')],
     'say': 'P sub k plus one equals b times P sub k. Here k counts the steps already completed.',
     'numeric': [('P_4', 'four steps'),
                 ('=', ''),
                 ('3\\cdot27', 'extend every path'),
                 ('=', ''),
                 ('3^4', 'four factors'),
                 ('=', ''),
                 ('81', 'complete paths')],
     'read': 'P sub four equals three times twenty-seven, which is three to the fourth power, or eighty-one '
             'paths.',
     'steps': ['Begin with one empty path. Its length is zero. Setting the initial count to zero would erase '
               'every later path because any multiple of zero is zero.',
               'Extend the empty path in three ways. Each of the three new paths can end in any of three '
               'choices. This gives three sets of three, or nine paths of length two.',
               'Use the same rule again. Nine paths become 27. The last step produces 81. The base 3 is the '
               'multiplier. The exponent 4 counts applications of that multiplier.',
               'The variable paths holds the current count. After k trips through the loop it contains the '
               'product of k copies of 3. Each printed pair gives one point on the graph.'],
     'check': 'If a choice disappears after one step, a fixed multiplier can overcount. The rule needs the same '
              'number of extensions from every path at that step.',
     'plot': ('dots', 'Steps completed', 'Number of paths', [0, 1, 2, 3, 4], [1, 3, 9, 27, 81]),
     'caption': 'The point at step zero represents one empty path. Read the heights at steps three and four to '
                'check the last multiplication.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.2  Exponents and scientific notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation'),
     "function": page_04_a},
    "04.B": {'title': 'Join two products with the same base',
     'intro': 'A computation doubles its initial value in two stages. The first stage doubles it three times. '
              'The next stage doubles that result twice. If the initial value is one, what single exponent would '
              'have the same effect? Decide what to count before doing the arithmetic.',
     'rule': [('b^m', 'first product'),
              ('\\cdot', ''),
              ('b^n', 'second product'),
              ('=', ''),
              ('b^{m+n}', 'all factors')],
     'say': 'B to the power m times b to the power n equals b to the power of the sum m plus n.',
     'numeric': [('2^3', 'three factors'),
                 ('\\cdot', ''),
                 ('2^2', 'two more factors'),
                 ('=', ''),
                 ('2^{3+2}', 'five factors'),
                 ('=', ''),
                 ('32', 'final value')],
     'read': 'Two cubed times two squared equals two raised to the sum three plus two, or thirty-two.',
     'steps': ['Start with positive integer exponents. Write one row of three twos and another of two twos. The '
               'multiplication sign between rows joins the two strings of factors.',
               'Multiplication is associative. This means you can move the grouping parentheses without changing '
               'the product. Count the twos in the joined string. There are five, so the new exponent is five.',
               'Check in groups. Three twos give 8. Two twos give 4. Multiplying 8 by 4 gives 32, the same '
               'result as doubling one five times.',
               'The argument works for any shared base b. The first string contributes m factors and the second '
               'contributes n. Their combined length is m plus n. Different bases would prevent this count of '
               'identical factors.'],
     'check': 'Addition between the two powers changes the problem. Eight plus four is twelve. An added term '
              'cannot be joined to a string of factors by moving parentheses.',
     'plot': ('bars', 'Value after doubling', ['Start', '3 steps', '5 steps'], [1, 8, 32]),
     'caption': 'From step three to step five, two more doublings multiply the height by four. The vertical '
                'difference is 24.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.2  Exponents and scientific notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation'),
     "function": page_04_b},
    "04.C": {'title': 'Run the multiplication backward',
     'intro': 'A table of powers of five contains 125, 25 and 5 as its exponents decrease from three to one. '
              'Predict the next three entries. Extending the table gives a reason for the zero and negative '
              'exponent rules. The base must be nonzero for the backward steps.',
     'rule': [('\\frac{b^m}{b^n}', 'same nonzero base'), ('=', ''), ('b^{m-n}', 'subtract counts')],
     'say': 'B to the power m divided by b to the power n equals b raised to the difference m minus n.',
     'numeric': [('\\frac{5^1}{5^3}', 'cancel one five'),
                 ('=', ''),
                 ('5^{1-3}', 'two steps below 0'),
                 ('=', ''),
                 ('5^{-2}', 'reciprocal power'),
                 ('=', ''),
                 ('\\frac{1}{25}', 'exact value')],
     'read': 'Five to the first divided by five cubed equals five to the power one minus three, or five to the '
             'negative second, which is one twenty-fifth.',
     'steps': ['Moving forward one column multiplies by five. Undo that operation by dividing by five. From '
               'exponent one to zero, divide 5 by 5 to get 1.',
               'This also follows from cancellation. A nonzero product divided by itself gives 1. The difference '
               'between the two equal exponents is zero. Thus a nonzero base to the power zero equals 1.',
               'Continue backward. Dividing 1 by 5 gives one fifth. Another division gives one twenty-fifth. '
               'Each negative step contributes a factor to the denominator.',
               "Now cancel the numerator's single five against one of the three denominator factors. Two fives "
               'remain below the bar. The Fraction type keeps their reciprocal exact in Python. This '
               'independently checks the exponent difference.'],
     'check': 'A negative exponent reverses the multiplication. It does not set the sign of the answer. A '
              'negative power of zero would require division by zero.',
     'plot': ('dots', 'Integer exponent', 'Power of five', [-2, -1, 0, 1], [0.04, 0.2, 1, 5]),
     'caption': 'Read the dots from right to left. Each height is one fifth of the previous height. Even the '
                'smallest plotted value is positive.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.2  Exponents and scientific notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation'),
     "function": page_04_c},
    "04.D": {'title': 'Raise a power to another power',
     'intro': 'A byte has eight bits. To see how grouping works on a smaller scale, form three blocks of two '
              'bits each. Every bit can be zero or one. How many strings of six bits are there? Count by '
              'complete blocks and then by individual bits.',
     'rule': [('\\left(b^m\\right)^n', 'n equal blocks'), ('=', ''), ('b^{mn}', 'all choices')],
     'say': 'The quantity b to the power m, raised to the power n, equals b raised to the product m times n.',
     'numeric': [('\\left(2^2\\right)^3', 'three blocks'),
                 ('=', ''),
                 ('4^3', 'four choices each'),
                 ('=', ''),
                 ('2^{2\\cdot3}', 'six bits'),
                 ('=', ''),
                 ('64', 'strings')],
     'read': 'Two squared, all cubed, equals four cubed. That equals two to the power two times three, or '
             'sixty-four.',
     'steps': ['List the two-bit blocks. They are 00, 01, 10 and 11. Each of three block positions can hold any '
               'one of the four blocks.',
               'Multiply the counts for those three positions. Four times four gives 16. A further factor of '
               'four gives 64. No separators are needed because each block has a known width.',
               'Expand each factor of four into two factors of two. Three groups of two factors give six '
               'factors. This count explains why nested powers multiply their exponents.',
               'For positive integer m and n, each of n blocks contains m identical factors. Parentheses in the '
               'Python expression force the inner power to be evaluated first. The result then serves as the '
               'outer base.'],
     'check': 'Changing the grouping changes the count. In Python, 2**2**3 means 2**(2**3), which is 256. Write '
              'the parentheses when you intend a power of a power.',
     'plot': ('bars', 'Number of strings', ['0 blocks', '1 block', '2 blocks', '3 blocks'], [1, 4, 16, 64]),
     'caption': 'Each added block quadruples the count. The height at three blocks equals the number of complete '
                'six-bit strings.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.2  Exponents and scientific notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation'),
     "function": page_04_d},
    "04.E": {'title': 'Decide where the minus sign belongs',
     'intro': 'The same digits and a minus sign can describe either a negative base or the negative of an entire '
              'power. Parentheses specify the operand, the value on which the operation acts. Before squaring, '
              'decide whether the minus sign occurs once or once in every factor.',
     'rule': [('(-a)^{2k}', 'negative base'),
              ('=', ''),
              ('a^{2k}', 'even power'),
              (',\\qquad', ''),
              ('-a^{2k}', 'outside minus'),
              ('=', ''),
              ('-(a^{2k})', 'negate last')],
     'say': 'Negative a in parentheses to the power two k equals a to the power two k. A minus sign outside the '
            'power negates the entire result.',
     'numeric': [('(-3)^2', 'two negatives'),
                 ('=', ''),
                 ('9', 'positive product'),
                 (',\\qquad', ''),
                 ('-3^2', 'negate the square'),
                 ('=', ''),
                 ('-9', 'negative result')],
     'read': 'Negative three in parentheses, squared, is nine. The negative of three squared is negative nine.',
     'steps': ['Take a positive magnitude a and a positive integer k. The exponent two times k is even. Its '
               'factors can be collected into k pairs.',
               'Each pair of negative factors has a positive product. With base negative three, the only pair is '
               'negative three times negative three. Its product is nine.',
               'Now remove the parentheses. The exponent belongs to the three. Compute the square first and '
               'negate nine once. The result lies the same distance from zero on the opposite side.',
               'An odd count leaves one negative factor unpaired. For a negative base cubed, the square supplies '
               'positive nine and the remaining factor is negative three. This explains why an odd exponent can '
               'hide a grouping mistake.'],
     'check': 'Test an even exponent when you check a parser or calculator. A test using only odd positive '
              'integer powers cannot distinguish these two groupings.',
     'plot': ('bars', 'Signed result', ['(-3)²', '−(3²)'], [9, -9]),
     'caption': 'The bars end at 9 and negative 9. A magnitude-only display would hide the effect of the '
                'parentheses.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.2  Exponents and scientific notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation'),
     "function": page_04_e},
    "04.F": {'title': 'Read the exponent on a measurement',
     'intro': 'A profiler reports a duration of 0.000064 seconds. Count how many factors of ten you need to move '
              'the first nonzero digit into the units place. Now decide which sign on the exponent restores the '
              'original small quantity. Keep seconds as the unit throughout.',
     'rule': [('x', 'measurement'), ('=', ''), ('c', 'coefficient'), ('\\times', ''), ('10^n', 'decimal scale')],
     'say': 'The measurement x equals a coefficient c times ten to the power n.',
     'numeric': [('0.000064', 'seconds'),
                 ('=', ''),
                 ('6.4', 'coefficient'),
                 ('\\times', ''),
                 ('10^{-5}', 'five places left'),
                 ('=', ''),
                 ('\\frac{6.4}{100000}', 'same duration')],
     'read': 'Zero point zero zero zero zero six four equals six point four times ten to the negative fifth, or '
             'six point four divided by one hundred thousand.',
     'steps': ['For a nonzero value in scientific notation, the magnitude of the coefficient is at least one and '
               'less than ten. The exponent is an integer. These conditions select a standard decimal placement.',
               'Move the decimal point right five places to form 6.4. This multiplies the original value by one '
               'hundred thousand. Divide the new coefficient by the same amount to keep the duration fixed.',
               'A negative fifth power of ten performs that division. Python writes the whole value as 6.4e-5. '
               'Here the letter e within a number introduces a power of ten.',
               'Shift one more place to check the scale. Holding the coefficient fixed and raising the exponent '
               'by one multiplies the duration by ten.'],
     'check': 'Counting only the zeros between the decimal point and the six misses one move. Track the point '
              'until it sits just after the first nonzero digit.',
     'plot': ('bars', 'Duration (seconds)', ['n = −6', 'n = −5', 'n = −4'], [6.4e-06, 6.4e-05, 0.00064]),
     'caption': 'The center bar is the measured duration. The other heights show how a one-place error shrinks '
                'or enlarges it by a factor of ten.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.2  Exponents and scientific notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation'),
     "function": page_04_f},
    "04.G": {'title': 'From a repeated factor to a function',
     'intro': 'A test sends 80 units of signal through identical stages. Each stage passes 75 percent of the '
              'signal that reaches it. Estimate whether more than half the original signal survives three '
              'stages. The amount passed at each stage depends on the previous output.',
     'rule': [('A(t)', 'amount after t'),
              ('=', ''),
              ('A_0', 'starting amount'),
              ('\\cdot', ''),
              ('r^t', 'retained fraction')],
     'say': 'A of t equals the starting amount A sub zero times the retention factor r raised to the power t.',
     'numeric': [('A(3)', 'after three stages'),
                 ('=', ''),
                 ('80', 'input units'),
                 ('\\left(\\frac{3}{4}\\right)^3', 'three transmissions'),
                 ('=', ''),
                 ('33.75', 'output units')],
     'read': 'A of three equals eighty times three quarters cubed. That gives thirty-three point seven five '
             'signal units.',
     'steps': ['Convert 75 percent to three quarters. This is a dimensionless ratio. Multiplying by it preserves '
               'the unit of the starting quantity.',
               'One stage passes 60 of the original 80 units. The second passes three quarters of 60, or 45. The '
               'third passes three quarters of 45, or 33.75.',
               'Each division by the previous output gives the same ratio. The successive losses are 20, 15 and '
               '11.25 units. A fixed subtraction would therefore describe a different experiment.',
               'Holding the base fixed and varying the exponent produces an exponential sequence. A positive '
               'base also admits a continuous exponential function. The apparatus in this example has only whole '
               'stages, so draw separate points.'],
     'check': 'For a positive start, a factor between zero and one causes decay. A factor of one preserves the '
              'input. Would the conclusion about half change after two stages?',
     'plot': ('dots', 'Completed stages', 'Signal (units)', [0, 1, 2, 3], [80, 60, 45, 33.75]),
     'caption': 'Half the initial signal is 40 units. The point at stage two is above this height. The point at '
                'stage three is below it.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.1  Exponential functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-1-exponential-functions'),
     "function": page_04_g},
    "05.A": {'title': 'Choose one square root',
     'intro': 'A square has area 36 square centimeters. A drawing program needs one side length. Both 6 and '
              'negative 6 give 36 when squared. Which one describes the side? The square root symbol includes a '
              'choice that makes its output unique.',
     'rule': [('\\sqrt{x^2}', 'undo a square'), ('=', ''), ('|x|', 'distance from zero')],
     'say': 'The principal square root of x squared equals the absolute value of x.',
     'numeric': [('\\sqrt{(-6)^2}', 'square first'),
                 ('=', ''),
                 ('\\sqrt{36}', 'principal root'),
                 ('=', ''),
                 ('|-6|', 'magnitude'),
                 ('=', ''),
                 ('6', 'nonnegative')],
     'read': 'The square root of negative six in parentheses squared equals the square root of thirty-six. This '
             'is the absolute value of negative six, or six.',
     'steps': ['Squaring a real input loses its sign. On the number line, two positions the same distance from '
               'zero have identical squares. Zero is the only position that coincides with its reflection.',
               'Restrict the original side length to nonnegative numbers. On this part of the line, larger '
               'inputs give larger squares. Each nonnegative area therefore has one principal side length.',
               'Start instead with the signed coordinate negative six. Its square is 36. The square root returns '
               'the nonnegative choice 6. This is exactly the distance of the original coordinate from zero.',
               'In the drawing, taking the square root of a square centimeter gives a centimeter. Restoring the '
               'units provides a separate check on the interpretation.'],
     'check': 'Solving a squared equation can require two answers. Evaluating a principal square root gives a '
              'single nonnegative number. Check which task is requested.',
     'plot': ('line', 'Input coordinate', 'Recovered magnitude', [-6, -3, 0, 3, 6], [6, 3, 0, 3, 6]),
     'caption': 'The two arms meet at zero. Start at either negative six or positive six. Both inputs lead to '
                'height six.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.3  Radicals and rational exponents',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-3-radicals-and-rational-exponents'),
     "function": page_05_a},
    "05.B": {'title': 'When can a root be negative?',
     'intro': 'A sensor cubes a signed measurement before storing it. The stored value is negative 64. Can you '
              'recover the sign of the original reading? The answer depends on whether the number of repeated '
              'factors is even or odd. Work in the real numbers on this page.',
     'rule': [('\\sqrt[n]{-u}', 'odd positive index'), ('=', ''), ('-\\sqrt[n]{u}', 'restore the sign')],
     'say': 'For a positive odd integer n and nonnegative u, the nth root of negative u equals the negative of '
            'the nth root of u.',
     'numeric': [('\\sqrt[3]{-64}', 'signed input'),
                 ('=', ''),
                 ('-\\sqrt[3]{64}', 'restore the sign'),
                 ('=', ''),
                 ('-4', 'recovered value')],
     'read': 'The cube root of negative sixty-four is the negative of the cube root of sixty-four, or negative '
             'four.',
     'steps': ['Each pair of negative factors contributes a positive product. An odd number leaves one negative '
               'factor without a partner. Cubing therefore preserves the sign of a nonzero input.',
               'Find the magnitude first. Four times four is 16 and 16 times four is 64. Restore the negative '
               'sign. The candidate is negative four.',
               'Test it directly. Two factors of negative four give positive 16. Multiplying once more by '
               'negative four produces the stored value, negative 64.',
               'The Python function applies a fractional power to a nonnegative magnitude. It then copies the '
               'sign from the original input with copysign. This avoids the complex result that a fractional '
               'power of a negative Python float can produce.'],
     'check': 'No real number raised to a positive even power gives a negative output. Restore the sign only for '
              'odd roots. Floating-point roots may be rounded.',
     'plot': ('dots', 'Stored cube', 'Recovered input', [-64, -8, 0, 8, 64], [-4, -2, 0, 2, 4]),
     'caption': 'The dots on the left fall below zero. The matching dots on the right have equal magnitudes and '
                'opposite signs.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.3  Radicals and rational exponents',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-3-radicals-and-rational-exponents'),
     "function": page_05_b},
    "05.C": {'title': 'Translate a fractional exponent',
     'intro': 'A fractional exponent gives two instructions. Its denominator selects a root. Its numerator '
              'selects a power. Which instruction would you do first to keep intermediate numbers small? Use a '
              'positive base so both orders are valid, then compare the sizes of their intermediate results.',
     'rule': [('x^{m/n}', 'rational exponent'),
              ('=', ''),
              ('(\\sqrt[n]{x})^m', 'root first'),
              ('=', ''),
              ('\\sqrt[n]{x^m}', 'power first')],
     'say': 'X raised to m over n equals the nth root of x raised to the power m. It also equals the nth root of '
            'the quantity x to the power m.',
     'numeric': [('27^{2/3}', 'two thirds'),
                 ('=', ''),
                 ('(\\sqrt[3]{27})^2', 'cube root first'),
                 ('=', ''),
                 ('3^2', 'then square'),
                 ('=', ''),
                 ('9', 'result')],
     'read': 'Twenty-seven raised to two thirds equals the square of the cube root of twenty-seven. Three '
             'squared gives nine.',
     'steps': ['Let n be a positive integer and m an integer. Call the positive nth root of x the number r. '
               'Multiplying n copies of r gives x.',
               'Raise r to m and then raise the result to n. The nested powers multiply their exponents. '
               'Reversing the order of those two integer powers produces the same result, x raised to m.',
               'The positive number whose nth power gives that result is unique. It must be r raised to m. This '
               'explains why the two orders agree.',
               'For 27, the root-first route reaches 3 before squaring. The power-first route reaches 729 before '
               'taking a cube root. Verify the shared answer by cubing 9 to recover 729.'],
     'check': 'Keep the fraction inside parentheses in Python. Without them, 27**2/3 squares 27 and divides by '
              '3. That computes 243.',
     'plot': ('bars', 'Value along the root-first route', ['Start', 'Cube root', 'Square'], [27, 3, 9]),
     'caption': 'Follow the operations from left to right. The cube root reduces 27 to 3. Squaring that '
                'intermediate value gives 9.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.3  Radicals and rational exponents',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-3-radicals-and-rational-exponents'),
     "function": page_05_c},
    "05.D": {'title': 'Extract a perfect square',
     'intro': 'An exact length can include a radical even after simplification. To shorten the expression, look '
              'for a square factor inside the root. Before reaching for a calculator, ask which perfect square '
              'greater than one divides 72. Try to leave the smallest possible integer under the radical.',
     'rule': [('\\sqrt{a^2b}', 'square factor'),
              ('=', ''),
              ('|a|', 'nonnegative factor'),
              ('\\cdot', ''),
              ('\\sqrt{b}', 'remaining root')],
     'say': 'For nonnegative b, the square root of a squared times b equals the absolute value of a times the '
            'square root of b.',
     'numeric': [('\\sqrt{72}', 'original length'),
                 ('=', ''),
                 ('\\sqrt{6^2\\cdot2}', 'factor 72'),
                 ('=', ''),
                 ('6\\sqrt{2}', 'exact form'),
                 ('\\approx', ''),
                 ('8.4853', 'rounded length')],
     'read': 'The square root of seventy-two equals the square root of six squared times two. This is six times '
             'the square root of two, approximately eight point four eight five three.',
     'steps': ['Divide 72 by two to get 36. Use 36 times 2 to factor 72. Thirty-six is a square because six '
               'times six gives 36. Two has no square divisor larger than one.',
               'To justify taking six outside, square the proposed result. Six times six restores 36. Two copies '
               'of the square root of two restore 2. Their product is 72.',
               'Both factors in the proposed result are nonnegative. This sign check and the square check '
               'together identify the principal root. For a general signed factor a, take its absolute value.',
               'Place the result on a number line. Eight squared gives 64 and nine squared gives 81. An answer '
               'between eight and nine passes the size check.'],
     'check': 'The factor rule uses multiplication. Splitting a sum under a square root usually fails because '
              'squaring a sum of two roots also produces a cross term.',
     'plot': ('bars', 'Squared length', ['8 squared', 'Target', '9 squared'], [64, 72, 81]),
     'caption': 'The middle bar falls between consecutive squares. This locates the root between 8 and 9 without '
                'decimal arithmetic.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §1.3  Radicals and rational exponents',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-3-radicals-and-rational-exponents'),
     "function": page_05_d},
    "05.E": {'title': 'Find a root by repeated halving',
     'intro': 'A root can exist even if no whole number works. To approximate the square root of five, start '
              'with two numbers whose squares surround five. At each step you can discard half the interval '
              'while keeping the true root inside. Which half survives the first test?',
     'rule': [('m', 'midpoint'),
              ('=', ''),
              ('\\frac{l+h}{2}', 'average of bounds'),
              (',\\qquad', ''),
              ('m^2', 'test square'),
              ('>', ''),
              ('x', 'target')],
     'say': 'The midpoint m equals the lower bound l plus the upper bound h, all divided by two. In the '
            'upper-bound case, m squared is greater than x.',
     'numeric': [('m', 'trial value'),
                 ('=', ''),
                 ('\\frac{2+3}{2}', 'bisect the interval'),
                 ('=', ''),
                 ('2.5', 'midpoint'),
                 (',\\qquad', ''),
                 ('2.5^2=6.25', 'above the target'),
                 ('>', ''),
                 ('5', '')],
     'read': 'The midpoint is two plus three, divided by two, or two point five. Its square is six point two '
             'five, greater than five.',
     'steps': ['Two squared gives 4. Three squared gives 9. The square function increases on nonnegative inputs, '
               'so the root of five lies between two and three.',
               'The first midpoint, 2.5, has a square above five. Every larger input also has a square above '
               'five. Keep 2 as the lower bound and replace 3 by 2.5.',
               'The next midpoint is 2.25. Its square is 5.0625, still high. The third midpoint is 2.125. Its '
               'square is 4.515625, so raise the lower bound this time.',
               'After four halvings the width is one sixteenth. Reporting the final midpoint limits the absolute '
               'error to half that width because the true answer lies inside the interval.'],
     'check': 'Check that the original bounds enclose the desired root. When the midpoint square equals the '
              'target, you have an exact answer and can stop immediately.',
     'plot': ('dots', 'Halvings completed', 'Interval width', [0, 1, 2, 3, 4], [1, 0.5, 0.25, 0.125, 0.0625]),
     'caption': 'The shrinking height measures uncertainty in the location of the root. It does not measure the '
                'root itself.',
     'source': ('Foster, Nonlinear Equation Root Finding, Bisection method',
                'https://johnfoster.pge.utexas.edu/numerical-methods-book/NonlinearRootFinding.html'),
     "function": page_05_e},
    "05.F": {'title': 'Test candidates after squaring',
     'intro': 'Squaring both sides of an equation preserves every existing solution, but it can introduce extra '
              'candidates. The problem is the sign lost during squaring. Before you expand anything, ask which '
              'values of the unknown can equal a principal square root.',
     'rule': [('\\sqrt{u}', 'principal root'),
              ('=', ''),
              ('v', 'candidate'),
              ('\\Longleftrightarrow', ''),
              ('u=v^2', 'squared equation'),
              (',\\quad', ''),
              ('v\\geq0', 'sign condition')],
     'say': 'The square root of u equals v if and only if u equals v squared and v is nonnegative.',
     'numeric': [('\\sqrt{x+6}', 'nonnegative side'),
                 ('=', ''),
                 ('x', 'candidate'),
                 ('\\Longleftrightarrow', ''),
                 ('x+6=x^2', 'squared equation'),
                 (',\\quad', ''),
                 ('x\\geq0', 'required sign')],
     'read': 'The square root of the quantity x plus six equals x if and only if x plus six equals x squared and '
             'x is nonnegative.',
     'steps': ['The left side exists for x at least negative six. Its result is nonnegative. Equality therefore '
               'adds the stronger restriction that x itself must be nonnegative.',
               'Square both sides and move everything to the right. The resulting polynomial is x squared minus '
               'x minus six. Find two integers with product negative six and sum negative one.',
               'Negative three and positive two meet both conditions. Factoring gives the product of x minus '
               'three and x plus two. At least one factor must vanish. The candidates are three and negative '
               'two.',
               'Substitute each candidate into the original equation. Three gives the square root of nine, which '
               'is three. Negative two gives the square root of four, which is positive two. Keep only three.'],
     'check': 'Testing the squared equation alone accepts both candidates. A valid check must use the original '
              'sign requirement or evaluate the original equation.',
     'plot': ('bars', 'Left side minus right side', ['x = −2', 'x = 3'], [4, 0]),
     'caption': 'A zero difference means equality. The bar at negative two measures the gap between positive two '
                'and negative two.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §2.6  Other types of equations',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-6-other-types-of-equations'),
     "function": page_05_f},
    "05.G": {'title': 'Why a square root appears in attention',
     'intro': 'In a dot product, every coordinate adds one term. Imagine independent products whose mean is zero '
              'and whose variance is one. Variance measures squared spread around the mean. Predict how the '
              'typical spread of the sum changes when the number of terms rises from four to sixteen.',
     'rule': [('\\sigma(S)', 'standard deviation'),
              ('=', ''),
              ('\\sqrt{\\mathrm{Var}(S)}', 'root of variance'),
              ('=', ''),
              ('\\sqrt{d_k}', 'root of key width')],
     'say': 'The standard deviation of the sum S equals the square root of its variance. Under the stated '
            'assumptions this equals the square root of d sub k.',
     'numeric': [('\\sigma(S)', 'raw spread'),
                 ('=', ''),
                 ('\\sqrt{16}', 'sixteen terms'),
                 ('=', ''),
                 ('4', 'raw scale'),
                 (',\\qquad', ''),
                 ('\\sigma(S/4)=1', 'scaled spread')],
     'read': 'The standard deviation of S equals the square root of sixteen, or four. The standard deviation of '
             'S divided by four is one.',
     'steps': ['Call the raw dot product S and the number of products d sub k. Independent terms have additive '
               'variances. In this model, adding sixteen variances of one gives 16.',
               'Standard deviation expresses spread in the same units as the score. Take the principal square '
               'root of the variance. At width four the spread is two. At width sixteen it is four.',
               'Dividing every score by four divides every deviation from the mean by four. Squared deviations '
               'therefore shrink by sixteen. The new variance is one and its square root is one.',
               'The attention rule performs this scaling before softmax. Revisit the variance calculation in '
               'topic 23 and the score formula in topic 26.'],
     'check': 'These are predicted spreads under assumptions. Learned features can be correlated. Scaling does '
              'not guarantee that every head has unit variance.',
     'plot': ('dots', 'Number of products', 'Raw standard deviation', [1, 4, 9, 16], [1, 2, 3, 4]),
     'caption': 'Quadrupling width from four to sixteen doubles raw standard deviation. A divisor equal to width '
                'would shrink the scores too much in this model.',
     'source': ('Vaswani et al., Attention Is All You Need (2017), §3.2.1, Eq. (1) and footnote 4',
                'https://arxiv.org/pdf/1706.03762#page=4'),
     "function": page_05_g},
    "06.A": {'title': 'Which number is missing?',
     'intro': 'A rack starts with one machine. Each round triples the count. After several full rounds you see '
              '81 machines. You know the multiplier and the final size. Ask how many rounds took place. This is '
              'the question a logarithm answers.',
     'rule': [('b^t', 'base and exponent'),
              ('=', ''),
              ('y', 'known output'),
              ('\\Longleftrightarrow', ''),
              ('\\log_b y', 'recover exponent'),
              ('=', ''),
              ('t', 'unknown')],
     'say': 'B raised to t equals y if and only if the logarithm of y to base b equals t.',
     'numeric': [('3^4', 'four rounds'),
                 ('=', ''),
                 ('81', 'machine count'),
                 ('\\Longleftrightarrow', ''),
                 ('\\log_3 81', 'ask for rounds'),
                 ('=', ''),
                 ('4', 'round count')],
     'read': 'Three to the fourth power equals eighty-one. Equivalently, the base-three logarithm of eighty-one '
             'equals four.',
     'steps': ['Begin the count at round zero. The starting value is one. Multiply by three once to reach three '
               'machines, twice to reach nine and a third time to reach 27.',
               'One more multiplication reaches 81. Count the arrows between the five recorded sizes. Four '
               'arrows mean four applications of the multiplier.',
               'Now read the formula backward. The small three below the log names the base. The large 81 '
               'supplies the argument, the value whose exponent you want. The answer four is the exponent.',
               'If the unknown were the base and you knew the four rounds, you would take a fourth root. The '
               'location of the missing number decides which inverse operation to use. A logarithm always '
               'returns an exponent.'],
     'check': 'A real log needs a positive argument and a positive base other than one. A base of one always '
              'gives one, so the output cannot identify a unique exponent.',
     'plot': ('dots', 'Machine count', 'Rounds', [1, 3, 9, 27, 81], [0, 1, 2, 3, 4]),
     'caption': 'The horizontal axis gives the known size. At 81, read upward to four rounds. Tripling the input '
                'adds one to the logarithm.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.3  Logarithmic functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-3-logarithmic-functions'),
     "function": page_06_a},
    "06.B": {'title': 'Sketch a logarithm from powers',
     'intro': 'To graph a base-two logarithm without a calculator, begin with powers of two that you know. For '
              'the exponential, you supply an exponent and obtain a size. For the logarithm, supply the size and '
              'recover the exponent. Predict where the graph crosses the horizontal axis.',
     'rule': [('y', 'height'),
              ('=', ''),
              ('\\log_b x', 'logarithm'),
              ('\\Longleftrightarrow', ''),
              ('(b^y,y)', 'point from a power'),
              ('=', ''),
              ('(x,y)', 'point on graph')],
     'say': 'Y equals log base b of x if and only if the pair b to the y and y equals the point x comma y.',
     'numeric': [('-2', 'height'),
                 ('=', ''),
                 ('\\log_2(1/4)', 'input one quarter'),
                 ('\\Longleftrightarrow', ''),
                 ('(2^{-2},-2)', 'power and exponent'),
                 ('=', ''),
                 ('(1/4,-2)', 'graph point')],
     'read': 'Negative two is the base-two log of one quarter. The pair two to the negative second and negative '
             'two is the point one quarter comma negative two.',
     'steps': ['Choose five heights from negative two to two. Raise two to each height. The powers are one '
               'quarter, one half, one, two and four. These become the horizontal coordinates.',
               'Mark the point at input one and height zero. Halving the input moves the height down one. '
               'Doubling the input moves it up one. Draw a smooth increasing curve through these anchors.',
               'Because powers of two stay positive, zero cannot be an input. Repeated halving gets arbitrarily '
               'close to zero while the height falls without bound. The vertical axis is an asymptote.',
               'For a base between zero and one, larger exponents give smaller positive powers. The '
               'corresponding logarithm decreases. It still crosses the horizontal axis at one.'],
     'check': 'A negative output is legal. A negative input has no real logarithm. For bases above one, every '
              'input between zero and one gives a negative output.',
     'plot': ('line',
              'Input x',
              'Log base 2 of x',
              [0.25,
               0.26106844560685344,
               0.2726269331663144,
               0.2846971586891729,
               0.29730177875068026,
               0.310464453018371,
               0.3242098886627524,
               0.33856388673422316,
               0.3535533905932738,
               0.36920653648487484,
               0.3855527063519852,
               0.40262258298731357,
               0.42044820762685725,
               0.43906304009332486,
               0.4585020216023356,
               0.47880164034928685,
               0.5,
               0.5221368912137069,
               0.5452538663326288,
               0.5693943173783458,
               0.5946035575013605,
               0.620928906036742,
               0.6484197773255048,
               0.6771277734684463,
               0.7071067811865476,
               0.7384130729697497,
               0.7711054127039704,
               0.8052451659746271,
               0.8408964152537145,
               0.8781260801866497,
               0.9170040432046712,
               0.9576032806985737,
               1.0,
               1.0442737824274138,
               1.0905077326652577,
               1.1387886347566916,
               1.189207115002721,
               1.241857812073484,
               1.2968395546510096,
               1.3542555469368927,
               1.4142135623730951,
               1.4768261459394993,
               1.5422108254079407,
               1.6104903319492543,
               1.681792830507429,
               1.7562521603732995,
               1.8340080864093424,
               1.9152065613971474,
               2.0,
               2.0885475648548275,
               2.1810154653305154,
               2.277577269513383,
               2.378414230005442,
               2.483715624146968,
               2.5936791093020193,
               2.7085110938737853,
               2.8284271247461903,
               2.9536522918789987,
               3.0844216508158815,
               3.2209806638985086,
               3.363585661014858,
               3.512504320746599,
               3.668016172818685,
               3.830413122794295,
               4.0],
              [-2.0,
               -1.9375,
               -1.875,
               -1.8125,
               -1.75,
               -1.6875,
               -1.625,
               -1.5625,
               -1.5,
               -1.4375,
               -1.375,
               -1.3125,
               -1.25,
               -1.1875,
               -1.125,
               -1.0625,
               -1.0,
               -0.9375,
               -0.875,
               -0.8125,
               -0.75,
               -0.6875,
               -0.625,
               -0.5625,
               -0.5,
               -0.4375,
               -0.375,
               -0.3125,
               -0.25,
               -0.1875,
               -0.125,
               -0.0625,
               0.0,
               0.0625,
               0.125,
               0.1875,
               0.25,
               0.3125,
               0.375,
               0.4375,
               0.5,
               0.5625,
               0.625,
               0.6875,
               0.75,
               0.8125,
               0.875,
               0.9375,
               1.0,
               1.0625,
               1.125,
               1.1875,
               1.25,
               1.3125,
               1.375,
               1.4375,
               1.5,
               1.5625,
               1.625,
               1.6875,
               1.75,
               1.8125,
               1.875,
               1.9375,
               2.0]),
     'caption': 'The curve flattens as x increases. Its first visible point is a sample at one quarter. The '
                'domain extends left to every positive x.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.4  Graphs of logarithmic functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-4-graphs-of-logarithmic-functions'),
     "function": page_06_b},
    "06.C": {'title': 'Why products turn into sums',
     'intro': 'A lookup table contains eight rows and four columns. You can select a row with three bits and a '
              'column with two bits. Predict how many bits identify a cell. The number of cells multiplies while '
              'the lengths of the address fields add.',
     'rule': [('\\log_b(uv)', 'log of product'),
              ('=', ''),
              ('\\log_b u', 'first exponent'),
              ('+', ''),
              ('\\log_b v', 'second exponent')],
     'say': 'The logarithm to base b of the product u times v equals the logarithm to base b of u plus the '
            'logarithm to base b of v.',
     'numeric': [('\\log_2(8\\cdot4)', 'whole table'),
                 ('=', ''),
                 ('\\log_2 8', 'row bits'),
                 ('+', ''),
                 ('\\log_2 4', 'column bits'),
                 ('=', ''),
                 ('3+2=5', 'total bits')],
     'read': 'Log base two of the product of eight and four equals log base two of eight plus log base two of '
             'four. Three plus two equals five bits.',
     'steps': ['Let the two positive factors be powers of the same valid base. Call their exponents m and n. By '
               'definition, the logarithm of the first factor is m and that of the second is n.',
               'Use the exponent law for a positive base and real exponents. Multiplying b to the m by b to the '
               'n gives b to the power m plus n. Taking log base b returns that sum.',
               'For this table, eight is two cubed and four is two squared. The product is two to the fifth '
               'power. Five bit positions give precisely 32 different patterns.',
               'Check the interpretation by counting cells directly. Each of eight rows contains four cells. '
               'Joining the row and column fields gives one distinct address for each cell.'],
     'check': 'A sum inside the log follows a different rule. Eight plus four is 12, which lies between 8 and '
              '16. Its base-two log lies between 3 and 4.',
     'plot': ('bars', 'Address length (bits)', ['Row', 'Column', 'Cell'], [3, 2, 5]),
     'caption': 'The first two heights add to the third. The exact whole-bit counts here depend on both '
                'dimensions being powers of two.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.5  Logarithmic properties',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-5-logarithmic-properties'),
     "function": page_06_c},
    "06.D": {'title': 'Measure a change as a ratio',
     'intro': 'A test takes 96 milliseconds before a change and 12 milliseconds after it. The ratio of the new '
              'duration to the old duration tells you what fraction remains. Predict the sign of its base-two '
              'logarithm. Then interpret the magnitude as a count of halvings.',
     'rule': [('\\log_b\\left(\\frac{u}{v}\\right)', 'log of ratio'),
              ('=', ''),
              ('\\log_b u', 'numerator log'),
              ('-', ''),
              ('\\log_b v', 'denominator log')],
     'say': 'Log base b of u divided by v equals log base b of u minus log base b of v.',
     'numeric': [('\\log_2\\left(\\frac{12}{96}\\right)', 'new over old'),
                 ('=', ''),
                 ('\\log_2 12-\\log_2 96', 'subtract the logs'),
                 ('=', ''),
                 ('\\log_2(1/8)', 'remaining fraction'),
                 ('=', ''),
                 ('-3', 'three halvings')],
     'read': 'The base-two log of twelve over ninety-six equals the base-two log of twelve minus the base-two '
             'log of ninety-six. The base-two log of one eighth is negative three.',
     'steps': ['Use the same units in both measurements. Dividing milliseconds by milliseconds leaves a '
               'dimensionless ratio. Simplify the fraction by dividing both numbers by twelve.',
               'Express the numerator and denominator as powers of the chosen base. Dividing powers subtracts '
               'their exponents. Taking the logarithm recovers that difference. Both original values must be '
               'positive.',
               'Here the simplified ratio is one eighth. Starting from one, halve three times to reach one '
               'eighth. Its exponent is negative three because halving undoes doubling.',
               'Check in the original units. The durations go from 96 to 48 to 24 to 12 milliseconds. '
               'Consecutive durations have a ratio of one half. If you reverse the ratio, the measured log '
               'change flips sign.'],
     'check': 'Name the direction of the ratio. Old time divided by new time is the speedup factor for the same '
              'task. Here it equals eight, with a base-two log of three.',
     'plot': ('bars', 'Log base 2 of time ratio', ['96 ms', '48 ms', '24 ms', '12 ms'], [0, -1, -2, -3]),
     'caption': 'The reference duration has log change zero. Each halving takes one more step down. All '
                'durations are positive.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.5  Logarithmic properties',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-5-logarithmic-properties'),
     "function": page_06_d},
    "06.E": {'title': 'Move an exponent outside a logarithm',
     'intro': 'A storage scheme offers four choices in each of five independent slots. One way to count address '
              'bits is to form the total number of combinations first. Another is to count the bits per slot and '
              'multiply. Why do the two approaches agree?',
     'rule': [('\\log_b(u^r)', 'power inside log'),
              ('=', ''),
              ('r', 'exponent'),
              ('\\cdot', ''),
              ('\\log_b u', 'log of base value')],
     'say': 'Log base b of u to the power r equals r times log base b of u.',
     'numeric': [('\\log_2(4^5)', 'all combinations'),
                 ('=', ''),
                 ('5\\log_2 4', 'five slots'),
                 ('=', ''),
                 ('5\\cdot2', 'two bits each'),
                 ('=', ''),
                 ('10', 'bits')],
     'read': 'Log base two of four to the fifth equals five times log base two of four. Five times two gives ten '
             'bits.',
     'steps': ['First take a positive integer exponent. A fifth power contains five copies of the same positive '
               'number. Apply the logarithm product rule repeatedly to turn those five factors into five equal '
               'terms.',
               'Each term is log base two of four. Two bits give four patterns, so each term is two. Adding five '
               'copies of two gives ten.',
               'For any real exponent r, write the positive number u as b to the power t. Then u raised to r '
               'equals b raised to the product of t and r. Taking the log recovers that product.',
               'Check backward. Ten bits select 1,024 patterns because each bit doubles the count. Five slots '
               'with four choices each also select 1,024 patterns.'],
     'check': 'Check grouping. Squaring a logarithm squares the exponent you found. Taking the logarithm of a '
              'square doubles that exponent. Try an input of eight in base two.',
     'plot': ('dots', 'Number of slots', 'Address length (bits)', [1, 2, 3, 4, 5], [2, 4, 6, 8, 10]),
     'caption': 'The plotted bit count grows by two per slot even though the number of possible strings '
                'quadruples at each step.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.5  Logarithmic properties',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-5-logarithmic-properties'),
     "function": page_06_e},
    "06.F": {'title': 'Change the base without changing the answer',
     'intro': 'A calculator offers a natural logarithm, but you need a logarithm to base three. Which operation '
              'converts one scale to the other? Use the equation that defines the unknown exponent. The natural '
              'logarithm uses the constant e, approximately 2.71828, as its base.',
     'rule': [('\\log_b y', 'unknown exponent'), ('=', ''), ('\\frac{\\ln y}{\\ln b}', 'ratio of logs')],
     'say': 'Log base b of y equals the natural logarithm of y divided by the natural logarithm of b.',
     'numeric': [('\\log_3 20', 'power needed'),
                 ('=', ''),
                 ('\\frac{\\ln20}{\\ln3}', 'change of base'),
                 ('\\approx', ''),
                 ('2.7268', 'exponent')],
     'read': 'Log base three of twenty equals natural log twenty over natural log three. The result is about two '
             'point seven two six eight.',
     'steps': ['Call the unknown exponent t. The defining equation says three raised to t equals 20. Nine is '
               'below 20 and 27 is above it. Since powers of three increase, the answer lies between two and '
               'three.',
               'Take the natural logarithm of both sides. The power rule turns the left side into t times the '
               'natural log of three. The right side becomes the natural log of 20.',
               'Divide both sides by the natural log of three. This is legal because three differs from one. The '
               'numerator is about 2.99573 and the denominator is about 1.09861. Keep full precision until the '
               'final display.',
               'Substitute the unrounded quotient back into the exponential. The returned value should be close '
               'to 20. In Python, log with one argument uses base e. The optional second argument selects '
               'another base.'],
     'check': 'Reversing the ratio gives the reciprocal exponent. Test your answer against the bracket from two '
              'to three before you accept a calculator result.',
     'plot': ('dots', 'Exponent', 'Power of three', [2, 2.7268330278608417, 3], [9, 20, 27]),
     'caption': 'The point with height 20 lies between the powers at two and three. Its horizontal coordinate is '
                'the logarithm you sought.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.5  Logarithmic properties',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-5-logarithmic-properties'),
     "function": page_06_f},
    "06.G": {'title': 'Calculate the first whole period',
     'intro': 'A simulated workload begins at 200 jobs and grows by a factor of 1.25 per period. At what first '
              'whole period does its modeled size reach or exceed 500 jobs? The continuous model allows a '
              'fractional time. The observation schedule permits only integer times.',
     'rule': [('A_0r^t', 'modeled quantity'),
              ('=', ''),
              ('B', 'threshold'),
              ('\\Longrightarrow', ''),
              ('t', 'crossing time'),
              ('=', ''),
              ('\\frac{\\ln(B/A_0)}{\\ln r}', 'isolate exponent')],
     'say': 'If A sub zero times r raised to t equals B, then t equals the natural log of B over A sub zero, '
            'divided by the natural log of r.',
     'numeric': [('200(1.25)^t', 'growing quantity'),
                 ('=', ''),
                 ('500', 'target'),
                 ('\\Longrightarrow', ''),
                 ('t=\\frac{\\ln(500/200)}{\\ln1.25}', 'crossing time'),
                 ('\\approx', ''),
                 ('4.1063', 'periods')],
     'read': 'Two hundred times 1.25 to the power t equals 500. The natural log of 500 over 200 divided by the '
             'natural log of 1.25 gives about four point one zero six three periods.',
     'steps': ['Divide by the starting value. The requested workload is two and a half times the initial one. '
               'This ratio is positive and dimensionless, so its real logarithm is defined.',
               'Take natural logs and bring down the exponent. Divide by the positive natural log of 1.25. The '
               'real solution lies just past period four.',
               'A factor greater than one makes the positive workload increase. The first whole period at or '
               'above the threshold is the smallest integer at least as large as the crossing time. This is the '
               'ceiling.',
               'Test the two neighbors. Period four gives about 488.28 modeled jobs. Period five gives about '
               '610.35. The threshold lies between them, so the first qualifying observation is period five.'],
     'check': 'The nearest integer is four, below the threshold. Check nearby periods explicitly when '
              'floating-point rounding puts a crossing close to an integer.',
     'plot': ('dots',
              'Whole periods elapsed',
              'Modeled jobs',
              [0, 1, 2, 3, 4, 5],
              [200.0, 250.0, 312.5, 390.625, 488.28125, 610.3515625]),
     'caption': 'Locate height 500 between the final two dots. The model uses a continuous quantity even though '
                'the schedule is discrete.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §6.6  Exponential and logarithmic equations',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-6-exponential-and-logarithmic-equations'),
     "function": page_06_g},
    "06.H": {'title': 'Use a logarithm to measure surprise',
     'intro': 'A model gives the correct next token probability one quarter. How much extra loss would it incur '
              'if that probability fell by half? We use the negative natural logarithm as the cost of a known '
              'target. Its unit is a nat, named for the natural logarithm.',
     'rule': [('\\ell(p)', 'loss in nats'), ('=', ''), ('-', 'reverse sign'), ('\\ln p', 'log of probability')],
     'say': 'The loss ell of p equals the negative of the natural logarithm of the probability p assigned to the '
            'observed token.',
     'numeric': [('\\ell(1/4)', 'target probability'),
                 ('=', ''),
                 ('-\\ln(1/4)', 'negative log'),
                 ('=', ''),
                 ('\\ln 4', 'same cost'),
                 ('\\approx', ''),
                 ('1.3863', 'nats')],
     'read': 'The loss at one quarter equals negative natural log of one quarter. This equals the natural log of '
             'four, or about one point three eight six three nats.',
     'steps': ['A probability no larger than one has a nonpositive natural logarithm whenever the probability is '
               'positive. Negating that logarithm gives a nonnegative cost. Certainty about the observed token '
               'costs zero.',
               'Use the quotient rule. The log of one quarter equals the log of one minus the log of four. The '
               'first term is zero. Negating the difference leaves the natural log of four.',
               'Halve the probability. The new cost is the natural log of eight. Subtract the old cost. The '
               'difference is the natural log of two, about 0.6931 nats.',
               'For a sequence, conditional probabilities multiply. Their negative logs add. Topic 28 uses the '
               'mean of these costs to compare predictions across positions.'],
     'check': 'The real log of zero is undefined. The loss grows without bound as a positive probability '
              'approaches zero. Stable implementations compute from logits.',
     'plot': ('line',
              'Probability of the observed token',
              'Loss (nats)',
              [0.125,
               0.1328125,
               0.140625,
               0.1484375,
               0.15625,
               0.1640625,
               0.171875,
               0.1796875,
               0.1875,
               0.1953125,
               0.203125,
               0.2109375,
               0.21875,
               0.2265625,
               0.234375,
               0.2421875,
               0.25,
               0.2578125,
               0.265625,
               0.2734375,
               0.28125,
               0.2890625,
               0.296875,
               0.3046875,
               0.3125,
               0.3203125,
               0.328125,
               0.3359375,
               0.34375,
               0.3515625,
               0.359375,
               0.3671875,
               0.375,
               0.3828125,
               0.390625,
               0.3984375,
               0.40625,
               0.4140625,
               0.421875,
               0.4296875,
               0.4375,
               0.4453125,
               0.453125,
               0.4609375,
               0.46875,
               0.4765625,
               0.484375,
               0.4921875,
               0.5,
               0.5078125,
               0.515625,
               0.5234375,
               0.53125,
               0.5390625,
               0.546875,
               0.5546875,
               0.5625,
               0.5703125,
               0.578125,
               0.5859375,
               0.59375,
               0.6015625,
               0.609375,
               0.6171875,
               0.625,
               0.6328125,
               0.640625,
               0.6484375,
               0.65625,
               0.6640625,
               0.671875,
               0.6796875,
               0.6875,
               0.6953125,
               0.703125,
               0.7109375,
               0.71875,
               0.7265625,
               0.734375,
               0.7421875,
               0.75,
               0.7578125,
               0.765625,
               0.7734375,
               0.78125,
               0.7890625,
               0.796875,
               0.8046875,
               0.8125,
               0.8203125,
               0.828125,
               0.8359375,
               0.84375,
               0.8515625,
               0.859375,
               0.8671875,
               0.875,
               0.8828125,
               0.890625,
               0.8984375,
               0.90625,
               0.9140625,
               0.921875,
               0.9296875,
               0.9375,
               0.9453125,
               0.953125,
               0.9609375,
               0.96875,
               0.9765625,
               0.984375,
               0.9921875,
               1.0],
              [2.0794415416798357,
               2.018816919863401,
               1.9616585060234524,
               1.9075912847531766,
               1.8562979903656263,
               1.807507826196194,
               1.7609878105613013,
               1.7165360479904674,
               1.6739764335716716,
               1.6331544390514163,
               1.5939337258981352,
               1.556193397915288,
               1.5198257537444133,
               1.4847344339331432,
               1.4508328822574619,
               1.4180430594344708,
               1.3862943611198906,
               1.3555227024531369,
               1.3256697393034558,
               1.2966822024302034,
               1.2685113254635072,
               1.2411123512753928,
               1.2144441041932315,
               1.1884686177899708,
               1.1631508098056809,
               1.1384581972153094,
               1.114360645636249,
               1.0908301482260547,
               1.067840630001356,
               1.0453677741492975,
               1.0233888674305223,
               1.0018826622095587,
               0.9808292530117262,
               0.9602099658089905,
               0.9400072584914712,
               0.9202046311952914,
               0.9007865453381898,
               0.8817383503674954,
               0.8630462173553428,
               0.8446970786871463,
               0.8266785731844679,
               0.808978996085067,
               0.7915872533731978,
               0.7744928200138977,
               0.7576857016975165,
               0.7411563997463059,
               0.7248958788745256,
               0.7088955375280844,
               0.6931471805599453,
               0.6776429940239801,
               0.6623755218931916,
               0.6473376445286511,
               0.6325225587435105,
               0.6179237593223578,
               0.6035350218702582,
               0.5893503868783018,
               0.5753641449035618,
               0.561570822771226,
               0.5479651707154474,
               0.5345421503833068,
               0.5212969236332861,
               0.5082248420659333,
               0.4953214372300254,
               0.48258241145259567,
               0.4700036292457356,
               0.4575811092471784,
               0.44531101665536404,
               0.43318965612301924,
               0.42121346507630353,
               0.4093790074293007,
               0.39768296766610944,
               0.38612214526503347,
               0.3746934494414107,
               0.3633938941874773,
               0.3522205935893521,
               0.34117075740276714,
               0.33024168687057687,
               0.3194307707663612,
               0.3087354816496133,
               0.29815337231907635,
               0.2876820724517809,
               0.27731928541623435,
               0.26706278524904525,
               0.2569104137850272,
               0.24686007793152578,
               0.2369097470783577,
               0.22705745063534608,
               0.2173012756899814,
               0.2076393647782445,
               0.1980699137620938,
               0.18859116980755003,
               0.179201429457711,
               0.16989903679539747,
               0.16068238169047347,
               0.15154989812720093,
               0.14250006260728304,
               0.13353139262452263,
               0.1246424452072766,
               0.1158318155251217,
               0.1070981355563671,
               0.09844007281325252,
               0.08985632912186105,
               0.0813456394539524,
               0.07290677080808779,
               0.06453852113757118,
               0.05623971832287608,
               0.048009219186360606,
               0.039845908547199674,
               0.0317486983145803,
               0.023716526617316044,
               0.015748356968139168,
               0.007843177461025893,
               -0.0]),
     'caption': 'At probability one the curve meets zero. Walk left from one quarter to one eighth. The increase '
                'in height is about 0.6931.',
     'source': ('Goodfellow, Bengio and Courville, Deep Learning, §3.13  Information theory',
                'https://www.deeplearningbook.org/contents/prob.html'),
     "function": page_06_h},
    "43.A": {'title': 'Give a location two addresses',
     'intro': 'On a map, choose a fixed starting point and call it the origin. Let positive x point east and '
              'positive y point north. A point lies four meters west and two meters north. Before drawing the '
              'point, predict which of the two coordinates needs a minus sign.',
     'rule': [('P', 'location'), ('=', ''), ('(x,y)', 'ordered pair')],
     'say': 'Point P has horizontal coordinate x and vertical coordinate y, in that order.',
     'numeric': [('P', 'destination'), ('=', ''), ('(-4,2)', 'east, north in m')],
     'read': 'Point P has coordinates negative four, two. That means four meters west and two meters north.',
     'steps': ['First draw two perpendicular number lines. Let them cross at zero on both scales. Choose the '
               'same distance for one meter on each axis. Mark the positive directions before placing a point.',
               'Start at the origin. East is positive, so west requires a negative first coordinate. Move left '
               'four meters. The point directly below the destination has coordinates (−4, 0).',
               'Keep that horizontal position. Move two meters upward because north is positive. Read back the '
               'point by following a vertical guide to the horizontal axis and a horizontal guide to the '
               'vertical axis.',
               'Changing the order of your two moves still reaches the same destination. Swapping the entries of '
               'the ordered pair changes which axis receives each number.'],
     'check': 'A point with first coordinate zero lies on the vertical axis. It has no horizontal displacement. '
              'A point on an axis belongs to none of the four open quadrants.',
     'plot': ('dots', 'East (m)', 'North (m)', [0, -4, -4], [0, 0, 2]),
     'caption': 'Locate the origin, the corner on the horizontal axis and the destination above that corner. '
                'Read positions from the tick labels.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §2.1  The rectangular coordinate systems and graphs',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-1-the-rectangular-coordinate-systems-and-graphs'),
     "function": page_43_a},
    "43.B": {'title': 'Count the gaps between ticks',
     'intro': 'Two labels on a linear axis read 20 and 50 seconds. Five equal tick marks lie strictly between '
              'them. One observation lies at the fourth of those interior marks. How many intervals separate the '
              'labels? Count the spaces first. A tick is a boundary between intervals.',
     'rule': [('\\delta', 'step per interval'),
              ('=', ''),
              ('\\frac{b-a}{N}', 'span over gaps'),
              (',\\quad', ''),
              ('x_k', 'tick value'),
              ('=', ''),
              ('a+k\\delta', 'start plus steps')],
     'say': 'Delta equals b minus a, all divided by N. The value x sub k equals a plus k times delta.',
     'numeric': [('\\delta=\\frac{50-20}{6}', 'seconds per gap'),
                 ('=', ''),
                 ('5', 'one gap'),
                 (',\\quad', ''),
                 ('x_4=20+4(5)', 'four gaps'),
                 ('=', ''),
                 ('40', 'seconds')],
     'read': 'Delta equals fifty minus twenty, all divided by six, or five. X sub four equals twenty plus four '
             'times five, or forty seconds.',
     'steps': ['Call the lower label a and the upper label b. Include the two labeled marks when counting '
               'boundaries. Five interior marks plus two endpoints give seven marks. Seven marks enclose six '
               'intervals.',
               'Subtract 20 from 50 to get the total span of 30 seconds. A linear axis assigns equal changes in '
               'value to equal lengths. Divide the span by six to obtain 5 seconds per interval.',
               'Number the left labeled mark zero. To reach mark four, travel across four intervals. That adds '
               '20 seconds to the starting label of 20 seconds, giving a timestamp of 40 seconds.',
               'Check the full construction by stepping across all six gaps. The last value should reproduce the '
               'right label exactly.'],
     'check': 'This rule assumes a linear axis. Equal distances on a logarithmic axis represent equal ratios. '
              'Check the labels before interpolating.',
     'plot': ('dots',
              'Intervals from start',
              'Tick value (s)',
              [0, 1, 2, 3, 4, 5, 6],
              [20, 25, 30, 35, 40, 45, 50]),
     'caption': 'Each dot pairs a count of completed intervals with its time label. At count zero the time '
                'already reads 20 seconds.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §2.1  The rectangular coordinate systems and graphs',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-1-the-rectangular-coordinate-systems-and-graphs'),
     "function": page_43_b},
    "43.C": {'title': 'Separate screen angle from data slope',
     'intro': 'Two plots of the same measurements can look different when you resize a window. Imagine a rising '
              'line on a screen. One horizontal data unit occupies 20 pixels. One vertical data unit occupies 5 '
              'pixels. Would a slope of two look steeper than a diagonal across a square?',
     'rule': [('m_{\\rm screen}', 'pixel rise per run'),
              ('=', ''),
              ('\\frac{s_y}{s_x}', 'scale ratio'),
              ('m', 'data slope')],
     'say': 'The screen slope equals vertical scale s sub y divided by horizontal scale s sub x, times the data '
            'slope m.',
     'numeric': [('m_{\\rm screen}', 'pixel slope'),
                 ('=', ''),
                 ('\\frac{5}{20}', 'scale ratio'),
                 ('\\times', ''),
                 ('2', 'data slope'),
                 ('=', ''),
                 ('0.5', 'displayed slope')],
     'read': 'The screen slope equals five divided by twenty, times two. That gives one half.',
     'steps': ['Measure screen height upward. For each data unit of horizontal motion the rule rises by two '
               'vertical data units. The data slope is the ratio of these changes, independent of the drawing.',
               'Convert the horizontal change to pixels. One unit spans 20 pixels. Convert the vertical change '
               'separately. Two units span 10 pixels. The displayed rise divided by the displayed run is 10 '
               'divided by 20.',
               'The ratio of pixel scales multiplies the original slope because the vertical scale multiplies '
               'the numerator and the horizontal scale multiplies the denominator.',
               'If both coordinates measure the same physical unit, an equal aspect setting in Matplotlib gives '
               'one unit the same displayed length along either axis. This preserves angles in the plane.'],
     'check': 'A scale change can make a line look flatter while every data value stays fixed. For unlike units '
              'such as seconds and bytes, report the rate with its units.',
     'plot': ('bars', 'Displayed length (pixels)', ['Run', 'Rise'], [20, 10]),
     'caption': 'Compare the two lengths with the same vertical scale. The rise uses half as many pixels as the '
                'run, despite twice as many data units.',
     'source': ('Matplotlib, Axes.set_aspect  Axis scaling',
                'https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.set_aspect.html'),
     "function": page_43_c},
    "43.D": {'title': 'Draw labeled measurements in Python',
     'intro': 'A monitor records the queue size after each scheduled check. The checks occur at unequal times. '
              'If you plot the sample number instead of elapsed time, which gaps will the reader misjudge? Start '
              'with the measured pairs. Give each coordinate its physical meaning before deciding how to draw '
              'it.',
     'rule': [('P_i', 'one observation'), ('=', ''), ('(t_i,q_i)', 'time, queue size')],
     'say': 'Point P sub i pairs the time t sub i with the queue size q sub i at that time.',
     'numeric': [('P_3', 'third observation'),
                 ('=', ''),
                 ('(t_3,q_3)', 'matching entries'),
                 ('=', ''),
                 ('(8,3)', 'seconds, jobs')],
     'read': 'P sub three pairs t sub three with q sub three. The recorded time is eight seconds and the queue '
             'holds three jobs.',
     'steps': ['Enter the times in the order the monitor sampled them. Keep the queue counts in the same order. '
               'For the third observation use index 2 in both Python lists because the first list slot is index '
               'zero.',
               'The plotting call creates a figure, which holds the drawing, and an Axes object, which holds the '
               'coordinate system. Pass times first and counts second to its scatter method. The method draws '
               'one marker per pair.',
               'Write the quantity and unit on each axis. The middle time gap spans five seconds, so it must '
               'occupy more horizontal space than the first gap of two seconds.',
               'Leave the intervals between observations blank. Jobs can enter and leave between checks. The '
               'recorded values do not determine when those changes occurred.'],
     'check': 'Matching list lengths are necessary here. They cannot detect one list sorted independently of the '
              'other. Check a known pair against the original record.',
     'plot': ('dots', 'Elapsed time (s)', 'Queue size (jobs)', [1, 3, 8, 9], [7, 5, 3, 6]),
     'caption': 'The lowest marker records three jobs at eight seconds. The wide space immediately to its left '
                'records a longer wait between checks.',
     'source': ('Matplotlib, Axes.scatter  Plot observations',
                'https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html'),
     "function": page_43_d},
    "44.A": {'title': 'Build the table one row at a time',
     'intro': 'A function graph contains every allowed input paired with its output. A table records selected '
              'pairs. To see what the table might miss, start with a parabola whose lowest point lies away from '
              'the origin. Where should you place the sample inputs so you can see both sides of the turn?',
     'rule': [('y_i', 'height in row i'),
              ('=', ''),
              ('f(x_i)', 'evaluate input'),
              ('=', ''),
              ('(x_i-a)^2', 'square distance')],
     'say': 'Y sub i equals f of x sub i, which equals the square of the quantity x sub i minus a.',
     'numeric': [('y_2', 'second row'),
                 ('=', ''),
                 ('f(1)', 'second input'),
                 ('=', ''),
                 ('(1-2)^2', 'square the gap'),
                 ('=', ''),
                 ('1', 'height')],
     'read': 'Y sub two equals f of one. One minus two in parentheses, squared, gives one.',
     'steps': ['The parameter a identifies the input where the square vanishes. Set a to 2. Choose inputs 0 '
               'through 4. This places two input values below 2 and two above it.',
               'In each row subtract 2 from the input before squaring. The second input is 1, so the signed '
               'difference is negative one. Squaring that difference gives a height of 1.',
               'Keep this height beside the input that produced it. The subscript 2 counts the row. It does not '
               'mean that the input itself is 2. The second pair is stored at Python index 1.',
               'Compare rows equally far from the center. Their differences have opposite signs and identical '
               'squares. This symmetry gives a check that uses a second row.'],
     'check': 'If the table starts at input 2, all later values rise. That observation applies to the sampled '
              'side. It cannot describe the missing half of the parabola.',
     'plot': ('dots', 'Input x', 'Squared distance', [0, 1, 2, 3, 4], [4, 1, 0, 1, 4]),
     'caption': 'Read the second dot as (1, 1). Its partner across the turning point is (3, 1). The lowest '
                'sampled point is (2, 0).',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.1  Functions and function notation',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-1-functions-and-function-notation'),
     "function": page_44_a},
    "44.B": {'title': 'Choose samples you can verify',
     'intro': 'For a square-root graph, equally spaced inputs often produce awkward heights. Reverse the '
              'planning step. Pick simple output values and work backward to inputs you can calculate exactly. '
              'Will the horizontal gaps between the resulting marks grow or shrink as you move to the right?',
     'rule': [('x_i', 'chosen input'),
              ('=', ''),
              ('i^2', 'perfect square'),
              (',\\quad', ''),
              ('\\sqrt{x_i}', 'principal root'),
              ('=', ''),
              ('i', 'nonnegative index')],
     'say': 'X sub i equals i squared. The square root of x sub i is i, for i greater than or equal to zero.',
     'numeric': [('x_3', 'index three'),
                 ('=', ''),
                 ('3^2=9', 'input'),
                 (',\\quad', ''),
                 ('\\sqrt{9}', 'height'),
                 ('=', ''),
                 ('3', 'output')],
     'read': 'X sub three equals three squared, or nine. The square root of nine equals three.',
     'steps': ['Here the index begins at zero. Choose nonnegative whole-number heights through 4. Square each '
               'proposed height to find the corresponding input. Squaring then taking the principal root '
               'recovers each chosen nonnegative height.',
               'For height 3 the input must be 9. Record the ordered pair with 9 first and 3 second. This keeps '
               'the function input on the horizontal axis even though you chose the height first.',
               'The inputs are 0, 1, 4, 9 and 16. Consecutive gaps are 1, 3, 5 and 7 because the difference of '
               'consecutive squares is twice the smaller index plus one.',
               'Each step gains one vertical unit over a longer horizontal distance. The average rise per input '
               'unit therefore decreases.'],
     'check': 'The square root of a negative number has no real value. The square root of a squared negative '
              'number is its positive magnitude. Keep the grouping explicit.',
     'plot': ('dots', 'Input x', 'Square root', [0, 1, 4, 9, 16], [0, 1, 2, 3, 4]),
     'caption': 'The last two marks differ by one in height and seven in input. Plotting them one horizontal '
                'unit apart would distort the graph.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.2  Domain and range',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-2-domain-and-range'),
     "function": page_44_b},
    "44.C": {'title': 'What a line between samples assumes',
     'intro': 'Measure the square of an input only at zero and four. Both measurements agree exactly with a '
              'straight segment joining them. Does that agreement determine the height at two? Predict the '
              'midpoint height two ways, once from the segment and once by applying the original rule.',
     'rule': [('\\widehat y', 'segment midpoint'),
              ('=', ''),
              ('\\frac{f(a)+f(b)}{2}', 'mean height'),
              (',\\quad', ''),
              ('y', 'actual midpoint'),
              ('=', ''),
              ('f\\left(\\frac{a+b}{2}\\right)', 'height at mean')],
     'say': 'Y hat equals the average of f of a and f of b. The true height y equals f evaluated at the average '
            'of a and b.',
     'numeric': [('\\widehat y=\\frac{0+16}{2}', 'mean of heights'),
                 ('=', ''),
                 ('8', 'estimate'),
                 (',\\quad', ''),
                 ('y=f(2)=2^2', 'square midpoint'),
                 ('=', ''),
                 ('4', 'actual')],
     'read': 'Y hat is zero plus sixteen, all divided by two, or eight. The true height is f of two, which is '
             'two squared, or four.',
     'steps': ['A straight segment gives equal output changes for equal horizontal steps. Traveling halfway '
               'across it therefore takes you halfway through the change in height. This is linear '
               'interpolation.',
               'For the rule that squares its input, the observed endpoint heights are zero and sixteen. The '
               'proposed segment predicts their average at the midpoint. Add them and divide by two to obtain '
               'eight.',
               'Evaluate the actual rule separately. The midpoint input is two. Squaring gives four. The '
               'estimate exceeds the true height by four even though it matches both observations.',
               'An additional sample at the midpoint reveals the discrepancy. Taking more samples can improve a '
               'drawing, but the formula or another assumption must justify what happens between them.'],
     'check': 'An exact match at one extra input still leaves untested locations. A line is exact between the '
              'endpoints if you already know the rule is affine there.',
     'plot': ('bars', 'Height at input 2', ['Segment', 'Square rule'], [8, 4]),
     'caption': 'Both bars use the same input. Their gap comes entirely from changing the rule between two '
                'measured points.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.3  Rates of change and behavior of graphs',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-3-rates-of-change-and-behavior-of-graphs'),
     "function": page_44_c},
    "44.D": {'title': 'Plot a continuous rule from one list',
     'intro': 'Suppose you know the entire rule for a curve and want to draw it over a closed interval. How do '
              'you include both endpoints without accumulating repeated rounding errors? Decide how many '
              'intervals you want first. Compute each input from its index and evaluate the same rule used on '
              'paper.',
     'rule': [('x_i', 'sample input'),
              ('=', ''),
              ('a', 'left endpoint'),
              ('+', ''),
              ('\\frac{i}{N}', 'fraction across'),
              ('(b-a)', 'interval width')],
     'say': 'X sub i equals a plus the fraction i over N times the quantity b minus a. The index runs from zero '
            'through N.',
     'numeric': [('x_3', 'fourth input'),
                 ('=', ''),
                 ('-2', 'start'),
                 ('+', ''),
                 ('\\frac{3}{8}(2-(-2))', 'three of eight'),
                 ('=', ''),
                 ('-0.5', 'sample')],
     'read': 'X sub three equals negative two plus three eighths of the difference between two and negative two. '
             'The fourth input is negative one half.',
     'steps': ['Use eight equal intervals across four input units. Divide the width by eight. Each interval '
               'spans half a unit. Start with index zero and end with index eight, giving nine sample points.',
               'For index three, add three half-unit steps to negative two. This gives negative one half. '
               'Squaring it gives a height of one quarter. The two lists below keep this pair at the same index.',
               'Matplotlib places a marker at each pair and draws straight segments in the order supplied. Keep '
               'the inputs increasing to trace this curve from left to right.',
               'Double the interval count while keeping both endpoints fixed. More short segments can follow the '
               'bend more closely. They still represent an approximation between markers.'],
     'check': 'Use a positive integer N. Computing each input from its index avoids accumulating earlier step '
              'errors. Individual values can still round.',
     'plot': ('line',
              'Input x',
              'x squared',
              [-2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0],
              [4.0, 2.25, 1.0, 0.25, 0.0, 0.25, 1.0, 2.25, 4.0]),
     'caption': 'Find the short rising and falling segments nearest zero. The samples are exact here. Their '
                'straight joins approximate the curved parts.',
     'source': ('Matplotlib, Axes.plot  Plot y against x',
                'https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html'),
     "function": page_44_d},
    "45.A": {'title': 'Subtract in the same direction',
     'intro': 'A cart moves along a straight track. Its signed position is 14 meters at 2 seconds and 5 meters '
              'at 8 seconds. Start by predicting the sign of its average velocity. Would writing down the later '
              'observation first change the physical direction of the motion?',
     'rule': [('m', 'average velocity'), ('=', ''), ('\\frac{p_2-p_1}{t_2-t_1}', 'change over time')],
     'say': 'M equals position two minus position one, divided by time two minus time one.',
     'numeric': [('m', 'average velocity'),
                 ('=', ''),
                 ('\\frac{5-14}{8-2}', 'same order'),
                 ('=', ''),
                 ('\\frac{-9}{6}', 'meters over seconds'),
                 ('=', ''),
                 ('-1.5', 'meters per second')],
     'read': 'M equals five minus fourteen, divided by eight minus two. Negative nine divided by six is negative '
             'one point five meters per second.',
     'steps': ['Choose the direction from the first observation to the second. The position changes by negative '
               'nine meters. That sign means the final coordinate is smaller, even though both positions are '
               'positive.',
               'Time changes by six seconds. Divide the position change by the elapsed time to express the '
               'average change per second. The answer has units of meters per second.',
               'Reverse both differences. Position now changes by positive nine in the calculation and the time '
               'difference becomes negative six. Both signs reverse, so the quotient stays the same.',
               'A straight line through the observations represents constant velocity. The two readings '
               'determine an average. The cart could have sped up or paused without changing that average.'],
     'check': 'Reversing just one subtraction changes the sign. Write both coordinate pairs in the same order '
              'before subtracting. Check the sign against the graph.',
     'plot': ('line', 'Elapsed time (s)', 'Position (m)', [2, 8], [14, 5]),
     'caption': 'The straight segment loses nine meters over six seconds. Only the two endpoints were measured. '
                'The connecting segment shows a model.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §3.3  Rates of change and behavior of graphs',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/3-3-rates-of-change-and-behavior-of-graphs'),
     "function": page_45_a},
    "45.B": {'title': 'Anchor the line at a measured point',
     'intro': 'A file transfer has already copied 22 megabytes at 3 seconds and 46 megabytes at 7 seconds. You '
              'want a prediction at 5 seconds. Can you write the line directly from one known position and the '
              'rate, even when neither observation lies at time zero?',
     'rule': [('y', 'new amount'),
              ('=', ''),
              ('y_1', 'known amount'),
              ('+', ''),
              ('m', 'rate'),
              ('(x-x_1)', 'time since anchor')],
     'say': 'Y equals y sub one plus m times the quantity x minus x sub one.',
     'numeric': [('y', 'amount at 5 s'),
                 ('=', ''),
                 ('22', 'known MB'),
                 ('+', ''),
                 ('6(5-3)', 'additional MB'),
                 ('=', ''),
                 ('34', 'predicted MB')],
     'read': 'Y equals twenty-two plus six times the quantity five minus three. The prediction is thirty-four '
             'megabytes.',
     'steps': ['Compute the rate. The transfer adds 46 minus 22, or 24 megabytes, in a time interval of 7 minus '
               '3, or 4 seconds. This gives 6 megabytes per second.',
               'Assume a constant rate over that interval. Measured from the first observation, any change in '
               'time gives an amount change equal to the rate times that change in time. Add the starting amount '
               'to recover the total.',
               'Five seconds is two seconds after the anchor. The transfer adds 12 megabytes during that '
               'interval. Add 12 to 22 to obtain 34.',
               'Check from the second point. Move backward two seconds from 7. Subtract 12 from 46. The same '
               'answer confirms the arithmetic under the straight-line assumption.'],
     'check': 'Predicting inside the measured interval is interpolation. Extending beyond it is extrapolation. A '
              'pause before the first reading could invalidate the extension.',
     'plot': ('line', 'Time (s)', 'Copied data (MB)', [3, 5, 7], [22, 34, 46]),
     'caption': 'The input 5 lies halfway between 3 and 7. On this straight line the predicted amount is also '
                'halfway between the two measured amounts.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
     "function": page_45_b},
    "45.C": {'title': 'Recognize the vertical case first',
     'intro': 'Two marks have the same horizontal coordinate and different heights. Can the straight line '
              'through them represent a single output for each input? Check the two coordinates before computing '
              'a slope. The geometry still gives a precise equation even when the slope formula would divide by '
              'zero.',
     'rule': [('x_1=x_2', 'shared input'),
              (',\\quad', ''),
              ('y_1\\ne y_2', 'distinct heights'),
              ('\\quad\\Rightarrow\\quad', ''),
              ('x=x_1', 'vertical line')],
     'say': 'If x sub one equals x sub two and y sub one differs from y sub two, their line has equation x '
            'equals x sub one.',
     'numeric': [('x_1=x_2=3', 'same horizontal'),
                 (',\\quad', ''),
                 ('-2\\ne 4', 'different heights'),
                 ('\\quad\\Rightarrow\\quad', ''),
                 ('x=3', 'line equation')],
     'read': 'Both horizontal coordinates equal three. Negative two differs from four. The line through these '
             'points has equation x equals three.',
     'steps': ['The two given points are (3, −2) and (3, 4). Draw them above and below the same horizontal '
               'address. A vertical segment joins them without any horizontal motion.',
               'The rise is six while the run is zero. A finite slope m would have to satisfy six equals m times '
               'zero. Every finite m gives zero on the right. No such slope exists.',
               'The complete vertical line contains all real heights at input 3. It fails the definition of a '
               'function from x to y because the same input has many outputs.',
               'If both coordinate pairs were identical, the marks would supply only one distinct point. '
               'Infinitely many lines pass through it. Test this case before reporting a vertical line.'],
     'check': 'A horizontal line has zero rise and nonzero run between distinct points. Its slope is zero. A '
              'vertical line has zero run and an undefined slope.',
     'plot': ('line', 'Horizontal coordinate x', 'Height y', [3, 3], [-2, 4]),
     'caption': 'Every point on the displayed segment has first coordinate 3. Extend the segment vertically in '
                'both directions to obtain the full line.',
     'source': ('OpenStax, Algebra and Trigonometry 2e, §4.1  Linear functions',
                'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
     "function": page_45_c},
}


# Term bounds as fractions of the typeset equation width.
PINS = {'F.A': [[[1, 0.0034, 0.0981, 'amount'],
          [1, 0.8517, 0.9443, 'size of a part'],
          [0, 0.4314, 0.5663, 'count']],
         [[1, 0.003, 0.0392, 'eight sixths'],
          [1, 0.4734, 0.6365, 'two more parts'],
          [0, 0.1752, 0.3379, 'first whole'],
          [0, 0.7819, 0.9829, 'same amount']]],
 'F.B': [[[1, 0.0013, 0.2513, 'common factor'],
          [1, 0.8067, 0.9778, 'divide by k'],
          [0, 0.394, 0.662, 'factor the sum']],
         [[1, 0.0029, 0.1561, 'original sum'],
          [1, 0.6638, 0.8165, 'same scale'],
          [0, 0.286, 0.531, 'factor out two'],
          [0, 0.9462, 0.9816, 'reduced share']]],
 'F.C': [[[1, 0.0135, 0.1229, 'average change'], [0, 0.4017, 0.9367, 'net change per step']],
         [[1, 0.0059, 0.0538, 'files per step'],
          [1, 0.5996, 0.6999, 'loss over four'],
          [0, 0.1885, 0.4454, 'end minus start'],
          [0, 0.8541, 0.9794, 'average rate']]],
 'F.D': [[[1, -0.0138, 0.0866, 'percent change'],
          [1, 0.7198, 0.9673, 'change over start'],
          [0, 0.2915, 0.5418, 'per hundred']],
         [[1, -0.0056, 0.0355, 'percent change'],
          [1, 0.5146, 0.7961, 'loss of a quarter'],
          [0, 0.1195, 0.4227, 'initial size 80'],
          [0, 0.8775, 0.9947, 'percent']]],
 'F.E': [[[1, 0.0018, 0.1409, 'known share'],
          [1, 0.6371, 0.7095, 'whole'],
          [0, 0.2936, 0.354, 'part'],
          [0, 0.8595, 0.9952, 'undo the scaling']],
         [[1, 0.0021, 0.0895, 'three fifths'],
          [1, 0.4591, 0.5051, 'full size'],
          [0, 0.185, 0.2754, 'megabytes'],
          [0, 0.6015, 0.9964, 'megabytes']]],
 'F.01': [[[1, -0.0316, 0.0912, 'selected share'],
           [1, 0.5802, 0.6479, 'size of one part'],
           [0, 0.2729, 0.3715, 'parts selected'],
           [0, 0.8908, 0.96, 'fraction of whole']],
          [[1, -0.0316, 0.0912, 'shaded share'],
           [1, 0.5845, 0.6437, 'one cell'],
           [0, 0.2779, 0.3619, 'shaded cells'],
           [0, 0.8948, 0.9552, 'three cells']]],
 'F.02': [[[1, 0.004, 0.115, 'initial share'], [0, 0.5039, 0.9562, 'refine each part']],
          [[1, 0.0046, 0.065, 'three fifths'],
           [1, 0.8372, 0.9592, 'nine fifteenths'],
           [0, 0.3096, 0.58, 'three per fifth']]],
 'F.03': [[[1, 0.004, 0.115, 'initial share'], [0, 0.5039, 0.9403, 'group by factor g']],
          [[1, 0.0156, 0.1358, 'original counts'],
           [1, 0.9042, 0.9664, 'reduced share'],
           [0, 0.3718, 0.6786, 'six per group']]],
 'F.04': [[[1, 0.0034, 0.0981, 'total quantity'],
           [1, 0.8646, 0.9593, 'leftover share'],
           [0, 0.4337, 0.5688, 'whole units']],
          [[1, 0.021, 0.1679, 'eleven quarters'],
           [1, 0.8752, 0.9619, 'remaining quarters'],
           [0, 0.4872, 0.6066, 'full units']]],
 'F.05': [[[1, 0.0017, 0.2694, 'original comparison'],
           [1, 0.5636, 0.9907, 'compare counts'],
           [0, 0.3148, 0.5316, 'same truth value']],
          [[1, 0.0016, 0.1322, 'which is larger?'],
           [1, 0.7846, 0.994, 'true'],
           [0, 0.2828, 0.6366, 'common scale']]],
 'F.06': [[[1, 0.0027, 0.0758, 'first share'],
           [1, 0.6614, 0.961, 'combined share'],
           [0, 0.3332, 0.4047, 'second share']],
          [[1, 0.0021, 0.053, 'three cells'],
           [1, 0.4964, 0.7229, 'add the counts'],
           [0, 0.2477, 0.3025, 'two more cells'],
           [0, 0.9137, 0.9645, 'total shaded']]],
 'F.07': [[[1, 0.0023, 0.0654, 'first fraction'],
           [1, 0.5706, 0.9663, 'same unit'],
           [0, 0.2864, 0.3565, 'second fraction']],
          [[1, 0.0009, 0.1771, 'unequal units'],
           [1, 0.7363, 0.8026, 'before reducing'],
           [0, 0.2962, 0.6178, 'count equal parts'],
           [0, 0.921, 0.9814, 'sum']]],
 'F.08': [[[1, 0.0023, 0.0654, 'initial position'],
           [1, 0.5706, 0.9663, 'final position'],
           [0, 0.2864, 0.3565, 'amount removed']],
          [[1, 0.0027, 0.1564, 'subtract'],
           [1, 0.648, 0.7657, 'signed count'],
           [0, 0.2611, 0.547, 'common scale'],
           [0, 0.8703, 0.9851, 'position']]],
 'F.09': [[[1, 0.0032, 0.0902, 'share to keep'],
           [1, 0.7743, 0.9654, 'share of whole'],
           [0, 0.3826, 0.4793, 'initial region']],
          [[1, 0.0038, 0.0579, 'rows to keep'],
           [1, 0.4956, 0.7175, 'selected cells'],
           [0, 0.2458, 0.2952, 'chosen columns'],
           [0, 0.9178, 0.972, 'area']]],
 'F.10': [[[1, 0.0025, 0.071, 'amount'],
           [1, 0.5934, 0.9682, 'use the reciprocal'],
           [0, 0.285, 0.3611, 'group size']],
          [[1, 0.0028, 0.2093, 'how many groups?'],
           [1, 0.718, 0.7944, 'before reducing'],
           [0, 0.352, 0.5681, 'invert the divisor'],
           [0, 0.9355, 0.9764, 'groups']]],
 'F.11': [[[1, -0.0034, 0.1528, 'reserved memory'],
           [1, 0.7718, 1.0029, 'memory pool'],
           [0, 0.4147, 0.4983, 'share']],
          [[1, -0.0014, 0.0616, 'cache size'],
           [1, 0.3162, 0.5971, 'usable pool'],
           [0, 0.1692, 0.1987, 'reserved share'],
           [0, 0.7097, 0.991, 'reserved memory']]],
 'F.12': [[[1, 0.0016, 0.0555, 'complete badges'],
           [1, 0.561, 0.6039, 'length left'],
           [0, 0.1943, 0.4036, 'whole groups'],
           [0, 0.7142, 0.9953, 'after cutting']],
          [[1, 0.0009, 0.2294, 'how many fit'],
           [1, 0.4092, 0.8482, 'unused length'],
           [0, 0.3042, 0.3336, 'full badges'],
           [0, 0.9128, 0.9977, 'ribbon left']]],
 'F.13': [[[1, 0.0016, 0.1585, 'share of capacity'],
           [1, 0.6336, 0.7183, 'full capacity'],
           [0, 0.2983, 0.3816, 'observed volume'],
           [0, 0.8494, 1.0061, 'undo the share']],
          [[1, 0.0017, 0.0882, 'water in tank'],
           [1, 0.4376, 0.7933, 'recover capacity'],
           [0, 0.1634, 0.2904, 'measurement'],
           [0, 0.8705, 0.9982, 'full tank']]],
 'F.14': [[[1, -0.0205, 0.1293, 'pooled fraction'], [0, 0.4077, 0.9524, 'sprouts over seeds']],
          [[1, -0.0114, 0.0715, 'combined share'],
           [1, 0.6647, 0.7569, 'ten sprouts'],
           [0, 0.2253, 0.4844, 'pool the counts'],
           [0, 0.9272, 0.9727, 'fraction sprouted']]],
 'F.15': [[[1, 0.0066, 0.1997, 'contribution'],
           [1, 0.7811, 0.9864, 'one feature'],
           [0, 0.3659, 0.5972, 'source share']],
          [[1, 0.005, 0.1664, 'source 1, feature 1'],
           [1, 0.7186, 0.8209, 'feature value'],
           [0, 0.2977, 0.5724, 'first share'],
           [0, 0.9405, 0.9952, 'contribution']]],
 '02.A': [[[1, -0.0397, 0.318, 'output at ID i'], [0, 0.5913, 0.9747, 'table lookup']],
          [[1, -0.0201, 0.1916, 'third ID'],
           [1, 0.9272, 0.9905, 'word length'],
           [0, 0.3432, 0.7841, 'index from zero']]],
 '02.B': [[[1, -0.0282, 0.2582, 'output'],
           [1, 0.8199, 0.9966, 'double the input'],
           [0, 0.4489, 0.616, 'square the input']],
          [[1, -0.0144, 0.2043, 'input'],
           [1, 0.624, 0.8473, 'double'],
           [0, 0.3091, 0.5201, 'square'],
           [0, 0.9512, 0.9895, 'sum']]],
 '02.C': [[[1, 0.0042, 0.2747, 'tasks per worker'],
           [1, 0.7262, 1.0098, 'divides exactly'],
           [0, 0.4491, 0.5225, 'tasks over workers']],
          [[1, 0.0031, 0.1988, 'six workers'],
           [1, 0.5461, 0.6029, 'tasks each'],
           [0, 0.3266, 0.4079, 'share 24 tasks'],
           [0, 0.7468, 0.992, 'no remainder']]],
 '02.D': [[[1, -0.0231, 0.2114, 'square'],
           [1, 0.6439, 0.9863, 'opposite input'],
           [0, 0.3676, 0.5045, 'input squared']],
          [[1, -0.0174, 0.1655, 'right'],
           [1, 0.5221, 0.6232, 'reading'],
           [0, 0.2876, 0.3869, 'square'],
           [0, 0.7252, 0.9892, 'left']]],
 '02.E': [[[1, 0.0074, 0.4663, 'combined rule'],
           [1, 0.6988, 0.9889, 'inner result'],
           [0, 0.6184, 0.6871, 'outer rule']],
          [[1, 0.0056, 0.362, 'start at seven'],
           [1, 0.5393, 0.8268, 'inner difference'],
           [0, 0.4803, 0.5309, 'outer scale'],
           [0, 0.9483, 0.9921, 'final output']]],
 '02.F': [[[1, -0.0142, 0.4593, 'forward rule'],
           [1, 0.8534, 0.9829, 'remove offset first'],
           [0, 0.5175, 0.7565, 'inverse rule']],
          [[1, -0.0095, 0.357, 'encode'],
           [1, 0.523, 0.8951, 'decode'],
           [0, 0.4285, 0.4827, 'stored value'],
           [0, 0.9689, 0.9951, 'recovered']]],
 '03.A': [[[1, -0.0014, 0.3177, 'total bytes'],
           [1, 0.9119, 0.9945, 'fixed header'],
           [0, 0.5069, 0.7242, 'record bytes']],
          [[1, -0.0009, 0.2061, 'four records'],
           [1, 0.6549, 0.7579, 'one header'],
           [0, 0.3312, 0.5204, 'five bytes each'],
           [0, 0.8816, 0.9929, 'total bytes']]],
 '03.B': [[[1, -0.0197, 0.378, 'new height'],
           [1, 0.8334, 0.993, 'rate times step'],
           [0, 0.4951, 0.695, 'old height']],
          [[1, -0.0155, 0.3039, 'new height 17'],
           [1, 0.6706, 0.8391, 'rate times step'],
           [0, 0.3963, 0.5598, 'old height 11'],
           [0, 0.9503, 0.9962, 'change']]],
 '03.C': [[[1, -0.0015, 0.2903, 'amount remaining'],
           [1, 0.8756, 0.9986, 'signed change'],
           [0, 0.4848, 0.6687, 'initial amount']],
          [[1, -0.0008, 0.1776, 'after five seconds'],
           [1, 0.4897, 0.7893, 'change in MB'],
           [0, 0.2863, 0.3811, 'initial MB'],
           [0, 0.8968, 0.9857, 'remaining MB']]],
 '03.D': [[[1, 0.0026, 0.428, 'zero output'],
           [1, 0.8642, 0.981, 'nonzero slope'],
           [0, 0.7063, 0.7559, 'input at crossing']],
          [[1, 0.0022, 0.3781, 'set height to zero'],
           [1, 0.74, 0.7927, 'undo the scale'],
           [0, 0.6081, 0.6491, 'crossing'],
           [0, 0.8914, 0.9917, 'input']]],
 '03.E': [[[1, -0.0026, 0.4235, 'change in height'],
           [1, 0.9443, 0.995, 'fixed input'],
           [0, 0.5385, 0.9423, 'change in slope']],
          [[1, -0.0021, 0.3399, 'height difference'],
           [1, 0.6587, 0.8094, 'input'],
           [0, 0.4321, 0.6505, 'slope increase'],
           [0, 0.9023, 0.9956, 'height change']]],
 '03.F': [[[1, -0.0161, 0.411, 'evaluate twice'],
           [1, 0.9441, 0.9933, 'extra bias'],
           [0, 0.5063, 0.8302, 'evaluate once']],
          [[1, -0.0125, 0.3248, 'seven plus eleven'],
           [1, 0.6268, 0.865, 'difference'],
           [0, 0.399, 0.5306, 'fifteen'],
           [0, 0.9567, 0.99, 'bias']]],
 '04.A': [[[1, 0.0, 0.3729, 'next count'],
           [1, 0.8012, 0.9861, 'current count'],
           [0, 0.593, 0.6821, 'choices per step']],
          [[1, 0.0, 0.1189, 'four steps'],
           [1, 0.6375, 0.7393, 'four factors'],
           [0, 0.254, 0.5036, 'extend every path'],
           [0, 0.8764, 0.9819, 'complete paths']]],
 '04.B': [[[1, 0.0039, 0.1858, 'first product'],
           [1, 0.6287, 0.983, 'all factors'],
           [0, 0.2958, 0.4507, 'second product']],
          [[1, 0.0039, 0.1126, 'three factors'],
           [1, 0.4652, 0.7193, 'five factors'],
           [0, 0.2072, 0.32, 'two more factors'],
           [0, 0.8662, 0.9943, 'final value']]],
 '04.C': [[[1, 0.004, 0.186, 'same nonzero base'], [0, 0.4664, 0.9744, 'subtract counts']],
          [[1, 0.0028, 0.073, 'cancel one five'],
           [1, 0.5964, 0.7619, 'reciprocal power'],
           [0, 0.2251, 0.4572, 'two steps below 0'],
           [0, 0.8962, 0.9773, 'exact value']]],
 '04.D': [[[1, 0.0105, 0.458, 'n equal blocks'], [0, 0.681, 0.9813, 'all choices']],
          [[1, 0.0059, 0.2232, 'three blocks'],
           [1, 0.573, 0.7548, 'six bits'],
           [0, 0.3496, 0.4448, 'four choices each'],
           [0, 0.8834, 0.9944, 'strings']]],
 '04.E': [[[1, 0.004, 0.2032, 'negative base'],
           [1, 0.5487, 0.7089, 'outside minus'],
           [0, 0.2851, 0.3825, 'even power'],
           [0, 0.7944, 0.9952, 'negate last']],
          [[1, 0.0052, 0.2282, 'two negatives'],
           [1, 0.5989, 0.7666, 'negate the square'],
           [0, 0.3384, 0.3831, 'positive product'],
           [0, 0.88, 0.9925, 'negative result']]],
 '04.F': [[[1, -0.0064, 0.1051, 'measurement'],
           [1, 0.6827, 0.9737, 'decimal scale'],
           [0, 0.3406, 0.4336, 'coefficient']],
          [[1, 0.0021, 0.3104, 'seconds'],
           [1, 0.5845, 0.7255, 'five places left'],
           [0, 0.3963, 0.4957, 'coefficient'],
           [0, 0.8204, 0.9877, 'same duration']]],
 '04.G': [[[1, -0.0106, 0.3145, 'amount after t'],
           [1, 0.8654, 0.993, 'retained fraction'],
           [0, 0.5163, 0.7244, 'starting amount']],
          [[1, -0.0057, 0.1956, 'after three stages'],
           [1, 0.4401, 0.6229, 'three transmissions'],
           [0, 0.3172, 0.421, 'input units'],
           [0, 0.7475, 0.9899, 'output units']]],
 '05.A': [[[1, 0.0286, 0.4858, 'undo a square'], [0, 0.8001, 0.9828, 'distance from zero']],
          [[1, 0.0102, 0.2973, 'square first'],
           [1, 0.6971, 0.8562, 'magnitude'],
           [0, 0.4132, 0.5872, 'principal root'],
           [0, 0.9537, 0.9933, 'nonnegative']]],
 '05.B': [[[1, -0.0202, 0.3762, 'odd positive index'], [0, 0.6001, 0.9645, 'restore the sign']],
          [[1, -0.0127, 0.2951, 'signed input'],
           [1, 0.8637, 0.9936, 'recovered value'],
           [0, 0.4355, 0.7233, 'restore the sign']]],
 '05.C': [[[1, -0.0033, 0.1875, 'rational exponent'],
           [1, 0.7407, 0.9773, 'power first'],
           [0, 0.3199, 0.6282, 'root first']],
          [[1, 0.003, 0.1996, 'two thirds'],
           [1, 0.7462, 0.8329, 'then square'],
           [0, 0.3185, 0.6315, 'cube root first'],
           [0, 0.9466, 0.9927, 'result']]],
 '05.D': [[[1, 0.0164, 0.3652, 'square factor'],
           [1, 0.7641, 0.9722, 'remaining root'],
           [0, 0.5408, 0.654, 'nonnegative factor']],
          [[1, 0.0085, 0.1537, 'original length'],
           [1, 0.5545, 0.7058, 'exact form'],
           [0, 0.2472, 0.467, 'factor 72'],
           [0, 0.7951, 0.994, 'rounded length']]],
 '05.E': [[[1, 0.0016, 0.0939, 'midpoint'],
           [1, 0.653, 0.8007, 'test square'],
           [0, 0.23, 0.3875, 'average of bounds'],
           [0, 0.9346, 0.9979, 'target']],
          [[1, 0.0009, 0.0535, 'trial value'],
           [1, 0.3197, 0.4078, 'midpoint'],
           [0, 0.1306, 0.2307, 'bisect the interval'],
           [0, 0.5546, 0.881, 'above the target']]],
 '05.F': [[[1, 0.0107, 0.1469, 'principal root'],
           [1, 0.4808, 0.6994, 'squared equation'],
           [0, 0.2569, 0.2959, 'candidate'],
           [0, 0.8143, 0.9944, 'sign condition']],
          [[1, 0.0084, 0.2216, 'nonnegative side'],
           [1, 0.4792, 0.763, 'squared equation'],
           [0, 0.3051, 0.3409, 'candidate'],
           [0, 0.8496, 0.9945, 'required sign']]],
 '05.G': [[[1, 0.0029, 0.1704, 'standard deviation'],
           [1, 0.7965, 0.9821, 'root of key width'],
           [0, 0.2894, 0.6642, 'root of variance']],
          [[1, 0.0023, 0.1343, 'raw spread'],
           [1, 0.4815, 0.5199, 'raw scale'],
           [0, 0.2282, 0.3864, 'sixteen terms'],
           [0, 0.6768, 0.9908, 'scaled spread']]],
 '06.A': [[[1, 0.0031, 0.1071, 'base and exponent'],
           [1, 0.5429, 0.8321, 'recover exponent'],
           [0, 0.2354, 0.2942, 'known output'],
           [0, 0.9668, 1.0005, 'unknown']],
          [[1, 0.0045, 0.0939, 'four rounds'],
           [1, 0.5268, 0.8231, 'ask for rounds'],
           [0, 0.2143, 0.307, 'machine count'],
           [0, 0.9437, 0.9948, 'round count']]],
 '06.B': [[[1, -0.0022, 0.0389, 'height'],
           [1, 0.5098, 0.7268, 'point from a power'],
           [0, 0.1314, 0.3354, 'logarithm'],
           [0, 0.8245, 0.9937, 'point on graph']],
          [[1, 0.0038, 0.0704, 'height'],
           [1, 0.4741, 0.7061, 'power and exponent'],
           [0, 0.1321, 0.3555, 'input one quarter'],
           [0, 0.7709, 0.9962, 'graph point']]],
 '06.C': [[[1, 0.0021, 0.3389, 'log of product'],
           [1, 0.7733, 0.9957, 'second exponent'],
           [0, 0.4435, 0.6708, 'first exponent']],
          [[1, 0.0014, 0.266, 'whole table'],
           [1, 0.5532, 0.7034, 'column bits'],
           [0, 0.3351, 0.4833, 'row bits'],
           [0, 0.7725, 0.9947, 'total bits']]],
 '06.D': [[[1, 0.0022, 0.3039, 'log of ratio'],
           [1, 0.7628, 0.9945, 'denominator log'],
           [0, 0.4192, 0.656, 'numerator log']],
          [[1, 0.0012, 0.1913, 'new over old'],
           [1, 0.6723, 0.8759, 'remaining fraction'],
           [0, 0.2544, 0.6154, 'subtract the logs'],
           [0, 0.9356, 0.9938, 'three halvings']]],
 '06.E': [[[1, 0.0028, 0.435, 'power inside log'],
           [1, 0.6988, 0.9964, 'log of base value'],
           [0, 0.5751, 0.6233, 'exponent']],
          [[1, 0.0018, 0.2853, 'all combinations'],
           [1, 0.6983, 0.8281, 'two bits each'],
           [0, 0.3751, 0.6102, 'five slots'],
           [0, 0.9229, 0.9968, 'bits']]],
 '06.F': [[[1, 0.0048, 0.5135, 'unknown exponent'], [0, 0.7446, 0.9622, 'ratio of logs']],
          [[1, 0.0023, 0.3092, 'power needed'],
           [1, 0.693, 0.9892, 'exponent'],
           [0, 0.4217, 0.5664, 'change of base']]],
 '06.G': [[[1, -0.0057, 0.1868, 'modeled quantity'],
           [1, 0.5821, 0.611, 'crossing time'],
           [0, 0.2989, 0.3659, 'threshold'],
           [0, 0.7199, 0.9773, 'isolate exponent']],
          [[1, 0.0017, 0.2442, 'growing quantity'],
           [1, 0.5041, 0.7688, 'crossing time'],
           [0, 0.3053, 0.3905, 'target'],
           [0, 0.8363, 0.9937, 'periods']]],
 '06.H': [[[1, 0.01, 0.3512, 'loss in nats'],
           [1, 0.707, 0.9852, 'log of probability'],
           [0, 0.5743, 0.6891, 'reverse sign']],
          [[1, 0.0037, 0.1906, 'target probability'],
           [1, 0.6076, 0.7116, 'same cost'],
           [0, 0.2738, 0.5276, 'negative log'],
           [0, 0.797, 0.9947, 'nats']]],
 '43.A': [[[1, 0.0, 0.1703, 'location'], [0, 0.4605, 0.9825, 'ordered pair']],
          [[1, 0.0, 0.139, 'destination'], [0, 0.3758, 0.985, 'east, north in m']]],
 '43.B': [[[1, 0.0029, 0.0558, 'step per interval'],
           [1, 0.4885, 0.5848, 'tick value'],
           [0, 0.1758, 0.3393, 'span over gaps'],
           [0, 0.7088, 0.9951, 'start plus steps']],
          [[1, 0.0018, 0.2557, 'seconds per gap'],
           [1, 0.4528, 0.8494, 'four gaps'],
           [0, 0.3391, 0.3687, 'one gap'],
           [0, 0.9247, 0.995, 'seconds']]],
 '43.C': [[[1, 0.0024, 0.5095, 'pixel rise per run'],
           [1, 0.8541, 0.9954, 'data slope'],
           [0, 0.7222, 0.82, 'scale ratio']],
          [[1, 0.0015, 0.3101, 'pixel slope'],
           [1, 0.6596, 0.7152, 'data slope'],
           [0, 0.4409, 0.5236, 'scale ratio'],
           [0, 0.8423, 0.9866, 'displayed slope']]],
 '43.D': [[[1, 0.0, 0.1918, 'one observation'], [0, 0.4514, 0.9864, 'time, queue size']],
          [[1, 0.0, 0.1199, 'third observation'],
           [1, 0.7358, 0.9927, 'seconds, jobs'],
           [0, 0.2652, 0.5961, 'matching entries']]],
 '44.A': [[[1, -0.0032, 0.0839, 'height in row i'],
           [1, 0.5743, 0.9909, 'square distance'],
           [0, 0.2013, 0.4317, 'evaluate input']],
          [[1, -0.0028, 0.0886, 'second row'],
           [1, 0.4863, 0.8205, 'square the gap'],
           [0, 0.1892, 0.3648, 'second input'],
           [0, 0.9504, 0.9827, 'height']]],
 '44.B': [[[1, -0.0041, 0.0939, 'chosen input'],
           [1, 0.5467, 0.7811, 'principal root'],
           [0, 0.2546, 0.3548, 'perfect square'],
           [0, 0.9605, 0.9925, 'nonnegative index']],
          [[1, -0.0032, 0.0883, 'index three'],
           [1, 0.638, 0.8032, 'height'],
           [0, 0.2179, 0.4891, 'input'],
           [0, 0.9416, 0.9876, 'output']]],
 '44.C': [[[1, -0.0025, 0.0535, 'segment midpoint'],
           [1, 0.5568, 0.6036, 'actual midpoint'],
           [0, 0.1376, 0.4266, 'mean height'],
           [0, 0.6917, 0.9797, 'height at mean']],
          [[1, -0.002, 0.2592, 'mean of heights'],
           [1, 0.4832, 0.8725, 'square midpoint'],
           [0, 0.3562, 0.3883, 'estimate'],
           [0, 0.9588, 0.9971, 'actual']]],
 '44.D': [[[1, -0.0043, 0.0983, 'sample input'],
           [1, 0.4871, 0.5687, 'fraction across'],
           [0, 0.2615, 0.3332, 'left endpoint'],
           [0, 0.5896, 0.9873, 'interval width']],
          [[1, -0.0024, 0.0661, 'fourth input'],
           [1, 0.3526, 0.7393, 'three of eight'],
           [0, 0.1651, 0.2619, 'start'],
           [0, 0.8346, 0.994, 'sample']]],
 '45.A': [[[1, 0.0031, 0.1852, 'average velocity'], [0, 0.4325, 0.9355, 'change over time']],
          [[1, 0.0014, 0.0838, 'average velocity'],
           [1, 0.544, 0.6339, 'meters over seconds'],
           [0, 0.2045, 0.4062, 'same order'],
           [0, 0.7758, 0.9912, 'meters per second']]],
 '45.B': [[[1, -0.0035, 0.0617, 'new amount'],
           [1, 0.4698, 0.5701, 'rate'],
           [0, 0.202, 0.3104, 'known amount'],
           [0, 0.58, 0.9896, 'time since anchor']],
          [[1, -0.0028, 0.0498, 'amount at 5 s'],
           [1, 0.4003, 0.7586, 'additional MB'],
           [0, 0.1691, 0.28, 'known MB'],
           [0, 0.8826, 0.9918, 'predicted MB']]],
 '45.C': [[[1, -0.0024, 0.2284, 'shared input'],
           [1, 0.7972, 0.9882, 'vertical line'],
           [0, 0.3297, 0.5602, 'distinct heights']],
          [[1, -0.0021, 0.3168, 'same horizontal'],
           [1, 0.8452, 0.9918, 'line equation'],
           [0, 0.4255, 0.6377, 'different heights']]]}

"""Transformer from Scratch | Mathematics in Python
Companion to the illustrated reference. Python 3.10+ with the standard library.

Run python transformer_math.py to list the cards.
Run python transformer_math.py 14 to read and try card 14.
In IPython, import transformer_math as tm and use tm.scale(2, [2, 1]).
Importing this file runs no demonstrations. Read the card assumptions before
changing inputs. The examples assume finite real data unless noted.
"""

from cmath import polar, rect
from math import comb, cos, exp, fsum, inf, isclose, isfinite, log, pi, sin, sqrt


# %% 01  Set-builder notation
# S=\{x\in\mathbb{R}\mid x>2\}
# We say “Capital S is the set of all real numbers x such that x is greater than
# two.”
# A computer can filter the finite sample below. The mathematical set also
# contains every real number between 2 and 2.5.
# https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html
def above_two(sample):
    return {x for x in sample if x > 2}


def demo_1():
    print(sorted(above_two([1, 2, 2.5, 3, 3])))


# %% 02  Function notation
# f:X\to Y,\qquad x\mapsto f(x)
# We say “The function f maps capital X to capital Y. Each input x maps to f of
# x.”
# The range contains the outputs actually reached. For real inputs and a real
# codomain, squaring never reaches a negative number.
# https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html
def square(x):
    return x * x


def demo_2():
    print(square(-3), square(3))


# %% 03  Slope and intercept
# y=mx+b
# We say “Y equals m times x plus b.”
# In linear algebra this map is affine. A linear map must send zero to zero,
# which requires b = 0 here.
# https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions
def affine(x, m, b):
    return m * x + b


def demo_3():
    print([affine(x, 2, 1) for x in range(3)])


# %% 04  Powers and exponents
# x^n=x\cdot x\cdots x
# We say “X to the power n equals the product of n copies of x.”
# Use ** for powers in Python. The operator ^ is bitwise exclusive OR for
# integers. This loop assumes a nonnegative integer n.
# https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation
def power(x, n):
    result = 1
    for _ in range(n):
        result *= x
    return result


def demo_4():
    print(power(2, 4))


# %% 05  Radical notation
# \sqrt[n]{x}=x^{1/n}
# We say “The nth root of x equals x raised to the power one over n.”
# This version accepts x ≥ 0 and positive integer n. Zero has root zero.
# Negative inputs also have real odd roots, which this code omits.
# https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-3-radicals-and-rational-exponents
def root(x, n):
    if x < 0 or not isinstance(n, int) or n < 1:
        raise ValueError("use x >= 0 and an integer n >= 1")
    return x ** (1 / n)


def demo_5():
    print(root(27, 3))


# %% 06  Exponential and logarithm
# e^x=y\quad\Longleftrightarrow\quad \ln y=x
# We say “The number e raised to x equals y if and only if the natural log of y
# equals x.”
# The real logarithm requires a positive input. Very large exponents can
# overflow in Python. Card 24 shows how to shift scores first.
# https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-3-logarithmic-functions
def round_trip(x):
    y = exp(x)
    return y, log(y)


def demo_6():
    print(round_trip(-2.0))


# %% 07  Sigma notation
# \sum_{i=1}^{n}x_i
# We say “Sum x sub i as i goes from one through n.”
# Here x sub i corresponds to xs[i - 1]. Looping over values directly avoids an
# index conversion. The empty sum is zero.
# https://discrete.openmathbooks.org/dmoi3/sec_seq_intro.html
def total(xs):
    acc = 0
    for x in xs:
        acc += x
    return acc


def demo_7():
    print(total([3, 1, 4]))


# %% 08  Product notation
# \prod_{i=1}^{n}x_i
# We say “Multiply x sub i for i from one through n.”
# The empty product is one. For a sequence of tokens, multiplying conditional
# probabilities gives a joint probability. Many small factors can underflow.
# https://discrete.openmathbooks.org/dmoi3/sec_seq_intro.html
def product(xs):
    acc = 1
    for x in xs:
        acc *= x
    return acc


def demo_8():
    print(product([2, 3, 4]))


# %% 09  Binomial theorem
# (a+b)^n=\sum_{k=0}^{n}\binom{n}{k}a^{n-k}b^k
# We say “A plus b, all to the nth power, equals the sum from k equals zero
# through n of n choose k times a to the power n minus k times b to the k.”
# Here n is a nonnegative integer. Python excludes the stop value of range, so
# use n + 1 to include the term for k = n.
# https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-6-binomial-theorem
def binomial(a, b, n):
    return sum(comb(n, k) * a**(n-k) * b**k
               for k in range(n + 1))


def demo_9():
    print(binomial(2, 1, 3))


# %% 10  Modular arithmetic
# a\equiv b\ (\mathrm{mod}\ n)
# We say “A is congruent to b modulo n.”
# Use integer inputs and n > 0. In Python the remainder is then in [0, n). C can
# give a negative remainder for a negative dividend.
# https://discrete.openmathbooks.org/dmoi3/sec_addtops-numbth.html
def congruent(a, b, n):
    if n <= 0:
        raise ValueError("the modulus must be positive")
    return a % n == b % n


def demo_10():
    print(congruent(17, 5, 12))


# %% 11  Scalars
# s\in\mathbb{R}
# We say “S is a real number.”
# The real numbers have no fixed precision. A Python float has finite precision.
# A list with one entry still has a coordinate axis.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def change(before, after):
    return after - before


def demo_11():
    print(change(6.5, 4.0))


# %% 12  Vectors
# \mathbf{v}=(v_1,v_2,\ldots,v_D)\in\mathbb{R}^D
# We say “Vector v has coordinates v one through v sub D and belongs to real
# D-dimensional space.”
# A list represents our vector. In Python, adding two lists concatenates them.
# Mathematical vector addition pairs entries of equal-length vectors.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def add(u, v):
    if len(u) != len(v):
        raise ValueError("different widths")
    return [a + b for a, b in zip(u, v)]


def demo_12():
    print(add([1, 1], [2, 1]))


# %% 13  Tensor axes
# X\in\mathbb{R}^{B\times T\times D}
# We say “X is a real tensor of shape B by T by D.”
# Assume a rectangular array. These three arguments are one-based. A token ID is
# already a zero-based label in this project. Do not shift that ID.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def feature(X, b, t, c):
    if min(b, t, c) < 1:
        raise IndexError("indices start at one")
    return X[b - 1][t - 1][c - 1]


def demo_13():
    batch = [[[5, 7], [8, 9]], [[1, 2], [3, 4]]]
    print(feature(batch, 2, 1, 2))


# %% 14  Scalar times a vector
# \mathbf{u}=s\mathbf{v},\qquad u_c=s\,v_c
# We say “Vector u equals s times vector v. Coordinate c of u equals s times
# coordinate c of v.”
# A scalar can stretch, shrink, reverse or erase a vector. Multiplying a Python
# list by an integer repeats its entries.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def scale(s, v):
    return [s * x for x in v]


def demo_14():
    print(scale(2, [2, 1]))


# %% 15  Weighted sums
# y_c=\sum_{j=1}^{T}a_j\,v_{j,c}
# We say “Y sub c equals the sum, for j from one through T, of a sub j times v
# sub j comma c.”
# The helper takes a one-based coordinate c. A general weighted sum permits any
# real weights. A softmax row has nonnegative weights that sum to one.
# https://arxiv.org/pdf/1706.03762#page=4
def mix_entry(weights, rows, c):
    if c < 1:
        raise IndexError("coordinates start at one")
    acc = 0.0
    for w, row in zip(weights, rows, strict=True):
        acc += w * row[c - 1]
    return acc


def demo_15():
    print(mix_entry([0.25, 0.75], [[8, 2], [4, 6]], 1))


# %% 16  Dot product
# \mathbf{a}\cdot\mathbf{b}=\sum_{c=1}^D a_cb_c=\Vert\mathbf{a}\Vert\,\Vert\mathbf{b}\Vert\cos\theta
# We say “A dot b equals the sum of matching coordinate products. It also equals
# the length of a times the length of b times the cosine of theta.”
# Both vectors must have the same width. The angle requires two nonzero vectors.
# The coordinate formula still works for a zero vector.
# https://openstax.org/books/calculus-volume-3/pages/2-3-the-dot-product
def dot(a, b):
    acc = 0.0
    for x, y in zip(a, b, strict=True):
        acc += x * y
    return acc


def demo_16():
    print(dot([2, 1], [1, 2]))


# %% 17  Euclidean norm
# \Vert\mathbf{v}\Vert_2=\sqrt{\sum_{c=1}^{D}v_c^2}
# We say “The two-norm of v equals the square root of the sum of its squared
# coordinates.”
# A norm is nonnegative. Only the zero vector has length zero. Dividing a zero
# vector by its length is undefined.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def length(v):
    return sqrt(sum(x * x for x in v))


def demo_17():
    print(length([3, 4]))


# %% 18  Matrix notation
# A=[a_{ij}]_{m\times n}
# We say “A is the m by n matrix with entries a sub i j.”
# Here the mathematical indices start at 1. Subtract one once per index. Check
# the bounds because a negative Python index selects from the end.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def entry(A, i, j):
    if not (1 <= i <= len(A) and 1 <= j <= len(A[i-1])):
        raise IndexError("outside the matrix")
    return A[i - 1][j - 1]


def demo_18():
    print(entry([[2, 5, 8], [3, 6, 9]], 2, 1))


# %% 19  Transpose
# (K^\top)_{ci}=K_{ic}
# We say “K transpose at row c, column i equals K at row i, column c.”
# This code assumes a nonempty rectangle with positive width. The star unpacks
# the rows as separate inputs to zip. Strict pairing catches ragged rows.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def transpose(K):
    return [list(col) for col in zip(*K, strict=True)]


def demo_19():
    print(transpose([[2, 5, 8], [3, 6, 9]]))


# %% 20  Matrix multiplication
# C_{ij}=\sum_{r=1}^{p}A_{ir}B_{rj}
# We say “C sub i j equals the sum over r from one through p of A sub i r times
# B sub r j.”
# Use nonempty rectangular matrices. The first check matches the inner
# dimensions. Each call to sum starts a fresh accumulator.
# https://www.deeplearningbook.org/contents/linear_algebra.html
def matmul(A, B):
    if any(len(row) != len(B) for row in A):
        raise ValueError("inner dimensions differ")
    cols = list(zip(*B, strict=True))
    return [[sum(x*y for x, y in zip(row, col))
             for col in cols] for row in A]


def demo_20():
    print(matmul([[2, 1], [0, 3]], [[1, 4], [2, 5]]))


# %% 21  Discrete probability
# p_i=P(X=i),\qquad \sum_{i=1}^C p_i=1
# We say “P sub i is the probability that X equals i. The probabilities of all C
# classes sum to one.”
# Each probability must lie in [0, 1]. We allow a small rounding error in the
# sum. Class i here is a one-based position in a list of probabilities.
# https://www.deeplearningbook.org/contents/prob.html
def distribution(p):
    return (all(0 <= x <= 1 for x in p)
            and isclose(fsum(p), 1.0, rel_tol=0, abs_tol=1e-12))


def demo_21():
    print(distribution([0.2, 0.5, 0.3]))


# %% 22  Expected value
# \mu=\mathbb{E}[X]=\sum_{i=1}^{n}p_ix_i
# We say “Mu equals the expected value of X. Sum p sub i times x sub i over all
# outcomes.”
# Assume finite numeric outcomes and a valid probability distribution. The mean
# has the same units as each outcome. Class labels alone have no meaningful
# average.
# https://www.deeplearningbook.org/contents/prob.html
def mean(xs, p):
    return sum(w * x for x, w in zip(xs, p, strict=True))


def demo_22():
    print(mean([0, 8], [0.75, 0.25]))


# %% 23  Variance
# \mathrm{Var}(X)=\sum_{i=1}^{n}p_i(x_i-\mu)^2
# We say “The variance of X is the sum of p sub i times the square of the
# difference between x sub i and mu.”
# This is the population variance for a known discrete distribution. It has
# squared units. Its square root is the standard deviation.
# https://www.deeplearningbook.org/contents/prob.html
def variance(xs, p):
    pairs = list(zip(xs, p, strict=True))
    mu = sum(w * x for x, w in pairs)
    return sum(w * (x - mu)**2 for x, w in pairs)


def demo_23():
    print(variance([0, 8], [0.75, 0.25]))


# %% 24  Stable softmax
# p_i=\frac{e^{z_i-m}}{\sum_{j=1}^C e^{z_j-m}},\qquad m=\max_j z_j
# We say “P sub i equals e raised to the quantity z sub i minus m, divided by
# the sum of those exponentials over all classes. Here m is the largest score.”
# Use a nonempty row with at least one finite score. Other scores may be finite
# or negative infinity. Tiny exponentials can round to zero.
# https://www.deeplearningbook.org/contents/numerical.html
def softmax(z):
    m = max(z)
    if not isfinite(m):
        raise ValueError("need a finite maximum")
    terms = [exp(x - m) for x in z]
    denom = sum(terms)
    return [t / denom for t in terms]


def demo_24():
    print(softmax([1000, 1001, 1000]))


# %% 25  Causal masking
# \tilde{s}_{ij}=s_{ij}+M_{ij}
# We say “S tilde sub i j equals s sub i j plus M sub i j.”
# The code directly replaces hidden scores. It uses one-based positions on a
# square score table with finite entries. A fully hidden row cannot define a
# softmax distribution.
# https://arxiv.org/pdf/1706.03762#page=5
def mask(scores):
    return [[s if j <= i else -inf
             for j, s in enumerate(row, 1)]
            for i, row in enumerate(scores, 1)]


def demo_25():
    print(mask([[3, 1], [2, 4]]))


# %% 26  Scaled attention scores
# s_{ij}=\frac{\mathbf{q}_i\cdot\mathbf{k}_j}{\sqrt{d_k}}
# We say “S sub i j equals query i dot key j divided by the square root of d sub
# k.”
# Equal positive input widths are required. The variance argument is
# conditional. Learned coordinates can be correlated or have different
# variances.
# https://arxiv.org/pdf/1706.03762#page=4
def score(q, k):
    if not q or len(q) != len(k):
        raise ValueError("need matching positive widths")
    return sum(x*y for x, y in zip(q, k)) / sqrt(len(q))


def demo_26():
    print(score([1, 2], [3, 1]))


# %% 27  Scaled dot-product attention
# Y=\mathrm{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
# We say “Y equals the row-wise softmax of Q times K transpose divided by the
# square root of d sub k, all multiplied by V.”
# This is one unmasked head from Eq. (1). For causal self-attention, apply card
# 25 to scores before softmax. For T positions, Q and K have shape T × d_k. V
# and Y have shape T × d_v.
# https://arxiv.org/pdf/1706.03762#page=4
def attention(Q, K, V):
    scores = [[score(q, k) for k in K] for q in Q]
    weights = [softmax(row) for row in scores]
    return matmul(weights, V)


def demo_27():
    queries = [[1, 0], [0, 1]]
    keys = [[1, 0], [0, 1]]
    print(attention(queries, keys, [[6, 1], [1, 6]]))


# %% 28  Cross-entropy
# H(p,q)=-\sum_{i=1}^{C}p_i\ln q_i
# We say “H of p and q equals the negative sum of p sub i times the natural log
# of q sub i.”
# This special case uses finite scores and a zero-based target ID. Loss is in
# nats because we use the natural log. Avoid taking the log of a rounded zero
# probability.
# https://www.deeplearningbook.org/contents/prob.html
def token_loss(z, target_id):
    if not 0 <= target_id < len(z):
        raise IndexError("unknown token")
    m = max(z)
    return log(sum(exp(x - m) for x in z)) - (z[target_id] - m)


def demo_28():
    print(token_loss([2, 4, 1], 1))


# %% 29  Limits
# \lim_{x\to a} f(x)=L
# We say “The limit of f of x as x approaches a is L.”
# A finite table can suggest a limit. It cannot establish the claim for all
# sufficiently close inputs. Subtracting nearly equal floats can hide the
# pattern.
# https://openstax.org/books/calculus-volume-1/pages/2-2-the-limit-of-a-function
def ratio(x):
    return (x*x - 1) / (x - 1)


def demo_29():
    for h in (0.1, 0.01, 0.001):
        print(ratio(1 - h), ratio(1 + h))


# %% 30  Derivative
# f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}
# We say “F prime of x is the limit as h goes to zero of the change in f divided
# by h.”
# The code estimates a slope with one forward step. The definition requires a
# limit. Very small h can increase floating-point error.
# https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative
def forward_difference(f, x, h):
    if h == 0:
        raise ValueError("step must be nonzero")
    return (f(x + h) - f(x)) / h


def demo_30():
    print(forward_difference(lambda x: x*x, 2, 0.01))


# %% 31  Partial derivative
# \frac{\partial f}{\partial x}(x,y)=\lim_{h\to0}\frac{f(x+h,y)-f(x,y)}{h}
# We say “The partial derivative of f with respect to x at x comma y is the
# limit of the change in f divided by h as h approaches zero, with y fixed.”
# The code uses two nearby points, one on each side, to estimate the partial
# derivative. Their separation is 2h. Use a positive step.
# https://openstax.org/books/calculus-volume-3/pages/4-3-partial-derivatives
def partial_x(f, x, y, h):
    return (f(x + h, y) - f(x - h, y)) / (2*h)


def demo_31():
    print(partial_x(lambda x, y: x*x + 3*y, 2, 5, 0.01))


# %% 32  Gradient
# \nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}\right)
# We say “Del f, or the gradient of f, is the vector of partial derivatives of f
# with respect to x and y, in that order.”
# For a differentiable function with Euclidean distance, a nonzero gradient
# points toward the fastest local increase. A zero gradient gives no preferred
# first-order direction.
# https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient
def bowl_gradient(x, y):
    return (2*x, 2*y)


def demo_32():
    print(bowl_gradient(2, 1))


# %% 33  Chain rule
# \frac{d}{dx}f(g(x))=f'(g(x))\,g'(x)
# We say “The derivative of f of g of x equals f prime evaluated at g of x times
# g prime of x.”
# This one-path rule assumes g is differentiable at x and f at g(x). In
# backpropagation, add the contributions from separate paths to the same input.
# https://openstax.org/books/calculus-volume-1/pages/3-6-the-chain-rule
def composed_slope(x):
    inner = 3*x
    inner_slope = 3
    outer_slope = 2*inner
    return outer_slope * inner_slope


def demo_33():
    print(composed_slope(2))


# %% 34  Gradient descent
# \mathbf{w}_{t+1}=\mathbf{w}_t-\eta\,\nabla L(\mathbf{w}_t)
# We say “The new weight vector w sub t plus one equals w sub t minus eta times
# the gradient of L evaluated at w sub t.”
# Use bowl_gradient from card 32. A large positive learning rate can overshoot
# the minimum. Both updates must use the same original point.
# https://www.deeplearningbook.org/contents/numerical.html
def descent(x, y, eta):
    gx, gy = bowl_gradient(x, y)
    return x - eta*gx, y - eta*gy


def demo_34():
    print(descent(2, 1, 0.25))


# %% 35  Indefinite integral
# \int f(x)\,dx=F(x)+C
# We say “The indefinite integral of f of x with respect to x equals capital F
# of x plus C.”
# The code evaluates a known family of antiderivatives for f(x) = 2x. It does
# not find symbolic antiderivatives of arbitrary functions.
# https://openstax.org/books/calculus-volume-1/pages/4-10-antiderivatives
def antiderivative(x, C):
    return x*x + C


def demo_35():
    print(antiderivative(2, 0), antiderivative(2, 3))


# %% 36  Definite integral
# \int_a^b f(x)\,dx
# We say “The integral from a to b of f of x with respect to x.”
# The trapezoid formula below is exact for affine functions in real arithmetic.
# For general curves, one trapezoid gives only an estimate.
# https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral
def integrate_line(m, bias, a, b):
    left = m*a + bias
    right = m*b + bias
    return (b - a) * (left + right) / 2


def demo_36():
    print(integrate_line(1, 0, -1, 1))


# %% 37  Riemann sums
# \int_a^b f(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^n f(x_i)\,\Delta x
# We say “The integral from a to b of f of x with respect to x is the limit, as
# n goes to infinity, of the sum of f of x sub i times delta x.”
# Assume a < b, an integrable function in the Riemann sense and an integer n >
# 0. A finite sum approximates the integral. The equality uses the limit.
# https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral
def right_sum(f, a, b, n):
    if n < 1:
        raise ValueError("need a positive count")
    dx = (b - a) / n
    return sum(f(a + i*dx) * dx for i in range(1, n + 1))


def demo_37():
    print(right_sum(lambda x: x*x, 0, 1, 4))


# %% 38  Fundamental theorem of calculus
# \int_a^b f(x)\,dx=F(b)-F(a)
# We say “The integral from a to b of f of x with respect to x equals capital F
# of b minus capital F of a.”
# This is the evaluation part of the theorem. The helper assumes that you have
# supplied a valid antiderivative F. It cannot verify that assumption.
# https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus
def accumulated_change(F, a, b):
    return F(b) - F(a)


def demo_38():
    print(accumulated_change(lambda x: x*x, 1, 3))


# %% 39  Geometric series
# a+ar+ar^2+\cdots=\frac{a}{1-r}
# We say “A plus a times r plus a times r squared and so on equals a divided by
# one minus r, for absolute r less than one.”
# For a nonzero first term, convergence requires |r| < 1. For a = 0 every
# partial sum is zero, even when the displayed fraction is undefined.
# https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series
def geometric(a, r, n):
    if abs(r) >= 1:
        raise ValueError("this comparison assumes abs(r) < 1")
    partial = sum(a * r**i for i in range(n))
    return partial, a / (1 - r)


def demo_39():
    print(geometric(1, 0.5, 6))


# %% 40  Taylor series
# f(x)=\sum_{n=0}^{\infty}\frac{f^{(n)}(a)}{n!}(x-a)^n
# We say “F of x equals the sum from n equals zero to infinity of the nth
# derivative of f at a divided by n factorial, times the quantity x minus a
# raised to n.”
# Equality requires the Taylor remainder to tend to zero at x. Smoothness alone
# is insufficient. The code returns a finite polynomial through degree N ≥ 0.
# https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series
def exp_taylor(x, N):
    term = total = 1.0
    for n in range(1, N + 1):
        term *= x / n
        total += term
    return total


def demo_40():
    print(exp_taylor(1, 5))


# %% 41  Complex numbers
# z=a+bi=r(\cos\theta+i\sin\theta)
# We say “Z equals a plus b times i, or r times the quantity cosine theta plus i
# times sine theta.”
# Angles here are in radians. The argument of zero is undefined, although
# software can return a conventional value. Rounding can affect reconstruction.
# https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-5-polar-form-of-complex-numbers
def polar_trip(z):
    r, theta = polar(z)
    return r, theta, rect(r, theta)


def demo_41():
    print(polar_trip(3 + 4j))


# %% 42  Fourier series
# S_N(x)=\frac{a_0}{2}+\sum_{n=1}^N(a_n\cos(nx)+b_n\sin(nx))
# We say “S sub capital N of x equals a sub zero over two plus the sum, for n
# from one through capital N, of a sub n times cosine of n x plus b sub n times
# sine of n x.”
# This is a finite sum with supplied coefficients. For a piecewise smooth
# periodic function, the full series converges at a jump to the average of the
# two one-sided limits.
# https://dlmf.nist.gov/1.8
def fourier(x, a0, pairs):
    y = a0 / 2
    for n, (a, b) in enumerate(pairs, 1):
        y += a*cos(n*x) + b*sin(n*x)
    return y


def demo_42():
    print(fourier(pi/4, 0, [(0, 1), (0, 0.5)]))


IMPLEMENTATIONS = {
    1: above_two,
    2: square,
    3: affine,
    4: power,
    5: root,
    6: round_trip,
    7: total,
    8: product,
    9: binomial,
    10: congruent,
    11: change,
    12: add,
    13: feature,
    14: scale,
    15: mix_entry,
    16: dot,
    17: length,
    18: entry,
    19: transpose,
    20: matmul,
    21: distribution,
    22: mean,
    23: variance,
    24: softmax,
    25: mask,
    26: score,
    27: attention,
    28: token_loss,
    29: ratio,
    30: forward_difference,
    31: partial_x,
    32: bowl_gradient,
    33: composed_slope,
    34: descent,
    35: antiderivative,
    36: integrate_line,
    37: right_sum,
    38: accumulated_change,
    39: geometric,
    40: exp_taylor,
    41: polar_trip,
    42: fourier,
}

CARDS = {
    1: ('Set-builder notation', demo_1,
        'Capital S is the set of all real numbers x such that x is greater than two.',
        'Would including the endpoint 2 change the filtered set?',
        'A computer can filter the finite sample below. The mathematical set also contains every real number between 2 and 2.5.',
        'https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html'),
    2: ('Function notation', demo_2,
        'The function f maps capital X to capital Y. Each input x maps to f of x.',
        'Can two inputs share an output and still define a function?',
        'The range contains the outputs actually reached. For real inputs and a real codomain, squaring never reaches a negative number.',
        'https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html'),
    3: ('Slope and intercept', demo_3,
        'Y equals m times x plus b.',
        'If only b increases, what happens to the slope?',
        'In linear algebra this map is affine. A linear map must send zero to zero, which requires b = 0 here.',
        'https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-1-linear-functions'),
    4: ('Powers and exponents', demo_4,
        'X to the power n equals the product of n copies of x.',
        'What should the running product contain before the first step?',
        'Use ** for powers in Python. The operator ^ is bitwise exclusive OR for integers. This loop assumes a nonnegative integer n.',
        'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-2-exponents-and-scientific-notation'),
    5: ('Radical notation', demo_5,
        'The nth root of x equals x raised to the power one over n.',
        'Which nonnegative number squares to 49?',
        'This version accepts x ≥ 0 and positive integer n. Zero has root zero. Negative inputs also have real odd roots, which this code omits.',
        'https://openstax.org/books/algebra-and-trigonometry-2e/pages/1-3-radicals-and-rational-exponents'),
    6: ('Exponential and logarithm', demo_6,
        'The number e raised to x equals y if and only if the natural log of y equals x.',
        'What sign do you expect for the log of a number between 0 and 1?',
        'The real logarithm requires a positive input. Very large exponents can overflow in Python. Card 24 shows how to shift scores first.',
        'https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-3-logarithmic-functions'),
    7: ('Sigma notation', demo_7,
        'Sum x sub i as i goes from one through n.',
        'If you append zero, does the total change?',
        'Here x sub i corresponds to xs[i - 1]. Looping over values directly avoids an index conversion. The empty sum is zero.',
        'https://discrete.openmathbooks.org/dmoi3/sec_seq_intro.html'),
    8: ('Product notation', demo_8,
        'Multiply x sub i for i from one through n.',
        'What happens if one factor is zero?',
        'The empty product is one. For a sequence of tokens, multiplying conditional probabilities gives a joint probability. Many small factors can underflow.',
        'https://discrete.openmathbooks.org/dmoi3/sec_seq_intro.html'),
    9: ('Binomial theorem', demo_9,
        'A plus b, all to the nth power, equals the sum from k equals zero through n of n choose k times a to the power n minus k times b to the k.',
        'For n = 3, how many ways can exactly one factor supply b?',
        'Here n is a nonnegative integer. Python excludes the stop value of range, so use n + 1 to include the term for k = n.',
        'https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-6-binomial-theorem'),
    10: ('Modular arithmetic', demo_10,
        'A is congruent to b modulo n.',
        'What slot does −1 reach on this clock?',
        'Use integer inputs and n > 0. In Python the remainder is then in [0, n). C can give a negative remainder for a negative dividend.',
        'https://discrete.openmathbooks.org/dmoi3/sec_addtops-numbth.html'),
    11: ('Scalars', demo_11,
        'S is a real number.',
        'Can a real scalar be negative?',
        'The real numbers have no fixed precision. A Python float has finite precision. A list with one entry still has a coordinate axis.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    12: ('Vectors', demo_12,
        'Vector v has coordinates v one through v sub D and belongs to real D-dimensional space.',
        'What changes if you exchange the two coordinates?',
        'A list represents our vector. In Python, adding two lists concatenates them. Mathematical vector addition pairs entries of equal-length vectors.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    13: ('Tensor axes', demo_13,
        'X is a real tensor of shape B by T by D.',
        'Which axis disappears when you select one sequence?',
        'Assume a rectangular array. These three arguments are one-based. A token ID is already a zero-based label in this project. Do not shift that ID.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    14: ('Scalar times a vector', demo_14,
        'Vector u equals s times vector v. Coordinate c of u equals s times coordinate c of v.',
        'If s becomes negative, which way will the arrow point?',
        'A scalar can stretch, shrink, reverse or erase a vector. Multiplying a Python list by an integer repeats its entries.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    15: ('Weighted sums', demo_15,
        'Y sub c equals the sum, for j from one through T, of a sub j times v sub j comma c.',
        'If two rows are identical, what does shifting weight between them do?',
        'The helper takes a one-based coordinate c. A general weighted sum permits any real weights. A softmax row has nonnegative weights that sum to one.',
        'https://arxiv.org/pdf/1706.03762#page=4'),
    16: ('Dot product', demo_16,
        'A dot b equals the sum of matching coordinate products. It also equals the length of a times the length of b times the cosine of theta.',
        'If you double one vector, what happens to the dot product?',
        'Both vectors must have the same width. The angle requires two nonzero vectors. The coordinate formula still works for a zero vector.',
        'https://openstax.org/books/calculus-volume-3/pages/2-3-the-dot-product'),
    17: ('Euclidean norm', demo_17,
        'The two-norm of v equals the square root of the sum of its squared coordinates.',
        'What happens to the length if you reverse every sign?',
        'A norm is nonnegative. Only the zero vector has length zero. Dividing a zero vector by its length is undefined.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    18: ('Matrix notation', demo_18,
        'A is the m by n matrix with entries a sub i j.',
        'Which index changes as you move down one column?',
        'Here the mathematical indices start at 1. Subtract one once per index. Check the bounds because a negative Python index selects from the end.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    19: ('Transpose', demo_19,
        'K transpose at row c, column i equals K at row i, column c.',
        'What shape will you get after two transposes?',
        'This code assumes a nonempty rectangle with positive width. The star unpacks the rows as separate inputs to zip. Strict pairing catches ragged rows.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    20: ('Matrix multiplication', demo_20,
        'C sub i j equals the sum over r from one through p of A sub i r times B sub r j.',
        'How many products contribute to each cell if p is 3?',
        'Use nonempty rectangular matrices. The first check matches the inner dimensions. Each call to sum starts a fresh accumulator.',
        'https://www.deeplearningbook.org/contents/linear_algebra.html'),
    21: ('Discrete probability', demo_21,
        'P sub i is the probability that X equals i. The probabilities of all C classes sum to one.',
        'Could a list that sums to one contain an invalid probability?',
        'Each probability must lie in [0, 1]. We allow a small rounding error in the sum. Class i here is a one-based position in a list of probabilities.',
        'https://www.deeplearningbook.org/contents/prob.html'),
    22: ('Expected value', demo_22,
        'Mu equals the expected value of X. Sum p sub i times x sub i over all outcomes.',
        'Must the mean be one of the possible outcomes?',
        'Assume finite numeric outcomes and a valid probability distribution. The mean has the same units as each outcome. Class labels alone have no meaningful average.',
        'https://www.deeplearningbook.org/contents/prob.html'),
    23: ('Variance', demo_23,
        'The variance of X is the sum of p sub i times the square of the difference between x sub i and mu.',
        'If you add 5 to every outcome, what happens to the variance?',
        'This is the population variance for a known discrete distribution. It has squared units. Its square root is the standard deviation.',
        'https://www.deeplearningbook.org/contents/prob.html'),
    24: ('Stable softmax', demo_24,
        'P sub i equals e raised to the quantity z sub i minus m, divided by the sum of those exponentials over all classes. Here m is the largest score.',
        'What happens if you add 100 to every score?',
        'Use a nonempty row with at least one finite score. Other scores may be finite or negative infinity. Tiny exponentials can round to zero.',
        'https://www.deeplearningbook.org/contents/numerical.html'),
    25: ('Causal masking', demo_25,
        'S tilde sub i j equals s sub i j plus M sub i j.',
        'At the first position, how many scores survive?',
        'The code directly replaces hidden scores. It uses one-based positions on a square score table with finite entries. A fully hidden row cannot define a softmax distribution.',
        'https://arxiv.org/pdf/1706.03762#page=5'),
    26: ('Scaled attention scores', demo_26,
        'S sub i j equals query i dot key j divided by the square root of d sub k.',
        'If the width quadruples, what happens to the divisor?',
        'Equal positive input widths are required. The variance argument is conditional. Learned coordinates can be correlated or have different variances.',
        'https://arxiv.org/pdf/1706.03762#page=4'),
    27: ('Scaled dot-product attention', demo_27,
        'Y equals the row-wise softmax of Q times K transpose divided by the square root of d sub k, all multiplied by V.',
        'If only the value width doubles, which output dimension changes?',
        'This is one unmasked head from Eq. (1). For causal self-attention, apply card 25 to scores before softmax. For T positions, Q and K have shape T × d_k. V and Y have shape T × d_v.',
        'https://arxiv.org/pdf/1706.03762#page=4'),
    28: ('Cross-entropy', demo_28,
        'H of p and q equals the negative sum of p sub i times the natural log of q sub i.',
        'If the target gets a higher score and the others stay fixed, which way does the loss move?',
        'This special case uses finite scores and a zero-based target ID. Loss is in nats because we use the natural log. Avoid taking the log of a rounded zero probability.',
        'https://www.deeplearningbook.org/contents/prob.html'),
    29: ('Limits', demo_29,
        'The limit of f of x as x approaches a is L.',
        'Can the limit exist even if the original function has a hole?',
        'A finite table can suggest a limit. It cannot establish the claim for all sufficiently close inputs. Subtracting nearly equal floats can hide the pattern.',
        'https://openstax.org/books/calculus-volume-1/pages/2-2-the-limit-of-a-function'),
    30: ('Derivative', demo_30,
        'F prime of x is the limit as h goes to zero of the change in f divided by h.',
        'For the square function, how will a smaller positive step affect the estimate?',
        'The code estimates a slope with one forward step. The definition requires a limit. Very small h can increase floating-point error.',
        'https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative'),
    31: ('Partial derivative', demo_31,
        'The partial derivative of f with respect to x at x comma y is the limit of the change in f divided by h as h approaches zero, with y fixed.',
        'If you change the fixed value of y in this example, does the x slope change?',
        'The code uses two nearby points, one on each side, to estimate the partial derivative. Their separation is 2h. Use a positive step.',
        'https://openstax.org/books/calculus-volume-3/pages/4-3-partial-derivatives'),
    32: ('Gradient', demo_32,
        'Del f, or the gradient of f, is the vector of partial derivatives of f with respect to x and y, in that order.',
        'At the origin, what direction would the gradient indicate?',
        'For a differentiable function with Euclidean distance, a nonzero gradient points toward the fastest local increase. A zero gradient gives no preferred first-order direction.',
        'https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient'),
    33: ('Chain rule', demo_33,
        'The derivative of f of g of x equals f prime evaluated at g of x times g prime of x.',
        'Where should you evaluate the slope of the square function?',
        'This one-path rule assumes g is differentiable at x and f at g(x). In backpropagation, add the contributions from separate paths to the same input.',
        'https://openstax.org/books/calculus-volume-1/pages/3-6-the-chain-rule'),
    34: ('Gradient descent', demo_34,
        'The new weight vector w sub t plus one equals w sub t minus eta times the gradient of L evaluated at w sub t.',
        'What happens to this step if eta is zero?',
        'Use bowl_gradient from card 32. A large positive learning rate can overshoot the minimum. Both updates must use the same original point.',
        'https://www.deeplearningbook.org/contents/numerical.html'),
    35: ('Indefinite integral', demo_35,
        'The indefinite integral of f of x with respect to x equals capital F of x plus C.',
        'Can two different values of C give different slopes at x = 1?',
        'The code evaluates a known family of antiderivatives for f(x) = 2x. It does not find symbolic antiderivatives of arbitrary functions.',
        'https://openstax.org/books/calculus-volume-1/pages/4-10-antiderivatives'),
    36: ('Definite integral', demo_36,
        'The integral from a to b of f of x with respect to x.',
        'What is the signed area for f(x) = x from −1 to 1?',
        'The trapezoid formula below is exact for affine functions in real arithmetic. For general curves, one trapezoid gives only an estimate.',
        'https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral'),
    37: ('Riemann sums', demo_37,
        'The integral from a to b of f of x with respect to x is the limit, as n goes to infinity, of the sum of f of x sub i times delta x.',
        'For an increasing curve, will these right endpoints give too much or too little area?',
        'Assume a < b, an integrable function in the Riemann sense and an integer n > 0. A finite sum approximates the integral. The equality uses the limit.',
        'https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral'),
    38: ('Fundamental theorem of calculus', demo_38,
        'The integral from a to b of f of x with respect to x equals capital F of b minus capital F of a.',
        'If you add the same constant to both endpoint values, what changes?',
        'This is the evaluation part of the theorem. The helper assumes that you have supplied a valid antiderivative F. It cannot verify that assumption.',
        'https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus'),
    39: ('Geometric series', demo_39,
        'A plus a times r plus a times r squared and so on equals a divided by one minus r, for absolute r less than one.',
        'For a = 1 and r = ½, does the next partial sum move up or down?',
        'For a nonzero first term, convergence requires |r| < 1. For a = 0 every partial sum is zero, even when the displayed fraction is undefined.',
        'https://openstax.org/books/calculus-volume-2/pages/5-2-infinite-series'),
    40: ('Taylor series', demo_40,
        'F of x equals the sum from n equals zero to infinity of the nth derivative of f at a divided by n factorial, times the quantity x minus a raised to n.',
        'If x is zero, how many terms are needed for the exponential?',
        'Equality requires the Taylor remainder to tend to zero at x. Smoothness alone is insufficient. The code returns a finite polynomial through degree N ≥ 0.',
        'https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series'),
    41: ('Complex numbers', demo_41,
        'Z equals a plus b times i, or r times the quantity cosine theta plus i times sine theta.',
        'If you multiply a nonzero complex number by i, what happens to its length?',
        'Angles here are in radians. The argument of zero is undefined, although software can return a conventional value. Rounding can affect reconstruction.',
        'https://openstax.org/books/algebra-and-trigonometry-2e/pages/10-5-polar-form-of-complex-numbers'),
    42: ('Fourier series', demo_42,
        'S sub capital N of x equals a sub zero over two plus the sum, for n from one through capital N, of a sub n times cosine of n x plus b sub n times sine of n x.',
        'Which coefficient changes the mean without changing the waves?',
        'This is a finite sum with supplied coefficients. For a piecewise smooth periodic function, the full series converges at a jump to the average of the two one-sided limits.',
        'https://dlmf.nist.gov/1.8'),
}


def main():
    import argparse
    import inspect

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("card", nargs="?", type=int, choices=CARDS)
    args = parser.parse_args()
    if args.card is None:
        for number, (name, *_) in CARDS.items():
            print(f"{number:02}  {name}")
        return
    name, demo, reading, question, scope, source = CARDS[args.card]
    print(f"{args.card:02}  {name}")
    print(f'We say “{reading}”')
    print("Predict a change") 
    print(question)
    print(scope)
    print("Implementation")
    print(inspect.getsource(IMPLEMENTATIONS[args.card]))
    print("Example")
    print(inspect.getsource(demo))
    print("Result")
    demo()
    print("Source", source)


if __name__ == "__main__":
    main()


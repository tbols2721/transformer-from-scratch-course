# 8 · Change one weight, then train the model

[Previous](07-predict.md) · [Notation](../NOTATION.md)

**One stop at a time.** Predict the result and try the task first. Then open the worked example for that stop. Trace a labeled term to the graph and the Python code. [How to run one example](examples/README.md)

## Stop A · Which way should one number move?

Freeze the other numbers. If raising one weight slightly makes the loss increase, which way would you try moving it? A partial derivative means the slope with respect to that one weight while the others stay fixed.

Estimate the slope with $\frac{\partial L}{\partial w}\approx\frac{L(w+h)-L(w-h)}{2h}$. Then update the weight with $w_{\mathrm{new}}=w_{\mathrm{old}}-\eta\frac{\partial L}{\partial w}$.

Use a practice loss $L(w)=(w-3)^2$, $w=1$, $h=0.01$ and step size $\eta=0.1$. Compute the two losses, the slope and the updated weight. Verify the loss again. A large step can overshoot.

<details>
<summary>After your attempt · Worked example · Compare two nearby losses</summary>

Use the separate practice loss $L(w)=(w+1)^2$. Start at $w=2$ with $h=0.5$ and learning rate $\eta=0.25$. Predict the sign of the slope.

**General notation**

$$
\begin{gathered}
\underbrace{g}_{\text{slope estimate}}= \frac{\overbrace{L(w+h)-L(w-h)}^{\text{loss difference}}}{\underbrace{2h}_{\text{distance}}}\\[8pt]
\overbrace{w_{\mathrm{new}}}^{\text{updated weight}}=w-\eta g
\end{gathered}
$$

**We say** “G equals the loss at the point w plus h, minus the loss at the point w minus h, all divided by two h. The new weight equals w minus eta times g.”

**This example**

$$
\begin{gathered}
\underbrace{g}_{\text{slope}}= \frac{\overbrace{12.25-6.25}^{\text{two losses}}}{2(0.5)}=6\\[8pt]
\underbrace{w_{\mathrm{new}}}_{\text{new weight}}= \overbrace{2-0.25(6)}^{\text{subtract the step}}=0.5
\end{gathered}
$$

**We say** “G equals twelve point two five minus six point two five, divided by twice zero point five. That gives six. The new weight is two minus a quarter of six, or one half.”

**Trace the calculation**

1. The probe weights are 1.5 and 2.5. Add 1 to each and square to get 6.25 and 12.25. Divide their difference by the full gap of 1.
2. With positive slope 6, subtract a step of 1.5. The loss falls from 9 to 2.25. A central difference is exact here in real arithmetic because the quadratic terms in the numerator cancel.
3. For a general smooth function this estimates the derivative. A very small gap can amplify rounding error. The curve samples several weights, with the two update endpoints marked.

**Read the graph**

![A central difference guides one update. Trace from weight 2 to weight 0.5 on the curve.](figures/08-a.svg)

Trace from weight 2 to weight 0.5 on the curve. The probe gap estimates a slope. The learning rate determines a separate step.

**Python implementation**

```python
def slope_step():
    def loss(w):
        return (w + 1)**2

    w, h, eta = 2, 0.5, 0.25
    g = (loss(w + h) - loss(w - h)) / (2 * h)
    new = w - eta * g
    curve = [(k / 10, loss(k / 10)) for k in range(-25, 31)]
    return curve, (w, loss(w)), (new, loss(new)), g


print(slope_step())
```

From the repository root, `python lessons/examples/learn.py A` prints the result. Add `--plot` to draw the graph. [Example source](examples/learn.py) · [Plotting guide](examples/README.md)

**Predict one change.** The updated point is `(new, loss(new))`. What would happen to the loss at a learning rate of 1?

</details>

## Stop B · Trace a real derivative

For one prediction, write the loss as $\ell=\ln\sum_j e^{z_j}-z_u$. The first term contributes the softmax probability $p_j$ to the derivative. The second contributes minus one only for the target.

The derivative is $\frac{\partial\ell}{\partial z_j}=p_j-\mathbf{1}[j=u]$.

The indicator is one when its condition holds and zero otherwise. With three equal logits and target green, predict the signs. If $z_j=\sum_c r_c W_{cj}$, the chain rule multiplies the logit derivative by the normalized feature $r_c$ to give the derivative for $W_{cj}$. Averaging over positions also averages these contributions.

Choose one entry of the output matrix. Compare a hand calculation, a central difference and PyTorch autograd on identical inputs and weights. Use double precision, avoid a ReLU corner and try several values of $h$. Restore the original weight after every perturbation.

<details>
<summary>After your attempt · Worked example · Pass the error through one multiplication</summary>

Two logits are $[\ln 3,0]$. The target is ID 1. A shared input feature has value 2. Which output column should receive a negative derivative?

**General notation**

$$
\begin{gathered}
\underbrace{\frac{\partial\ell}{\partial z_j}}_{\text{logit slope}}= \overbrace{p_j-\mathbf1[j=u]}^{\text{probability minus target}}\\[8pt]
\underbrace{\frac{\partial\ell}{\partial W_{c,j}}}_{\text{weight slope}}= \overbrace{r_c}^{\text{input}} \frac{\partial\ell}{\partial z_j}
\end{gathered}
$$

**We say** “The loss derivative with respect to logit j equals p sub j minus the indicator that j is the target. The derivative for weight c comma j equals input r sub c times that logit derivative.”

**This example**

$$
\begin{gathered}
\underbrace{\frac{\partial\ell}{\partial z_1}}_{\text{target slope}}= \overbrace{0.25-1}^{\text{target ID one}}=-0.75\\[8pt]
\underbrace{\frac{\partial\ell}{\partial W_{1,1}}}_{\text{feature one, ID one}}= \overbrace{2(-0.75)}^{\text{chain rule}}=-1.5
\end{gathered}
$$

**We say** “The derivative for logit one is one quarter minus one, or negative three quarters. The derivative for feature one and ID one is twice negative three quarters, or negative one and a half.”

**Trace the calculation**

1. Exponentiate to get 3 and 1. Divide by 4. The derivative of the log of that sum gives each probability by the chain rule. Subtracting the target logit contributes negative 1 only at ID 1.
2. The two logit slopes are 0.75 and negative 0.75. Their sum vanishes because a common logit shift preserves the loss.
3. Each output weight enters its logit multiplied by the input feature. Multiply both slopes by 2. Feature numbering starts at one and vocabulary IDs start at zero.

**Read the graph**

![The input scales the gradient passed to a weight. The larger bars are twice the shorter ones.](figures/08-b.svg)

The larger bars are twice the shorter ones. A negative weight derivative makes gradient descent increase that weight when the learning rate is positive.

**Python implementation**

```python
def chain_trace():
    from math import exp, log
    logits, target, feature = [log(3), 0], 1, 2
    mass = [exp(z) for z in logits]
    dz = [m / sum(mass) - int(j == target) for j, m in enumerate(mass)]
    return dz, [feature * g for g in dz]


print(chain_trace())
```

From the repository root, `python lessons/examples/learn.py B` prints the result. Add `--plot` to draw the graph. [Example source](examples/learn.py) · [Plotting guide](examples/README.md)

**Predict one change.** The last teal bar is `feature * dz[1]`. With the logits held fixed, what would a negative feature do to its sign?

</details>

## Stop C · Write the training loop

Port each operation to PyTorch tensors in your own words. Use ordinary tensor operations for the head and block. Use framework attention only for a later comparison. Keep the fixed two-dimensional examples as checks. For the trainable build, start weight matrices with small independent random values, biases at zero and normalization scales at one.

First try a single example from Lesson 7. At each update, clear old gradients, compute logits, calculate loss, backpropagate and take one small step. Record the loss before and after. Inspect the first non-finite result. A tiny memorization test checks that the pieces can learn together.

<details>
<summary>After your attempt · Worked example · Watch a small training loop</summary>

Hold the second logit at zero. Train only the first logit $w$, always targeting ID 0. Start from zero with learning rate 1. Which way should the first update move the logit?

**General notation**

$$
\begin{gathered}
\underbrace{p_0}_{\text{target chance}}= \frac{1}{1+e^{-w}}\\[8pt]
\overbrace{w_{\mathrm{new}}}^{\text{one update}}=w-\underbrace{\eta(p_0-1)}_{\text{step}}
\end{gathered}
$$

**We say** “P sub zero equals one over one plus e to negative w. The new weight equals w minus eta times the quantity p sub zero minus one.”

**This example**

$$
\begin{gathered}
\underbrace{p_0}_{\text{before}}= \overbrace{\tfrac1{1+1}}^{\text{equal masses}}=0.5\\[8pt]
\underbrace{w_{\mathrm{new}}}_{\text{after one update}}= \overbrace{0-1(0.5-1)}^{\text{subtract the gradient}}=0.5
\end{gathered}
$$

**We say** “P sub zero starts at one half. The new weight equals zero minus one times the difference one half minus one. That yields one half.”

**Trace the calculation**

1. With logits $[w,0]$, divide both masses by $e^w$. This gives the probability above. Its negative log is the loss recorded by the loop.
2. At the start the slope is negative one half. After one step, recompute the probability. The cost drops from about 0.6931 to 0.4741 nats.
3. Each iteration computes a fresh derivative. The first point is before training. Six updates produce seven observations. This toy uses an analytic derivative and a small range of logits.

**Read the graph**

![Recompute the loss after every update. The curve flattens as the target probability approaches one.](figures/08-c.svg)

The curve flattens as the target probability approaches one. One repeated target can test update direction but says little about unseen examples.

**Python implementation**

```python
def train_scalar():
    from math import exp, log
    w, eta = 0.0, 1.0
    trace = []
    for step in range(7):
        p = 1 / (1 + exp(-w))
        trace.append((step, -log(p)))
        if step < 6:
            w -= eta * (p - 1)
    return trace


print(train_scalar())
```

From the repository root, `python lessons/examples/learn.py C` prints the result. Add `--plot` to draw the graph. [Example source](examples/learn.py) · [Plotting guide](examples/README.md)

**Predict one change.** The second point is `trace[1]`. What shape would the curve have with `eta = 0`?

</details>

## Stop D · Challenge a shortcut

Train on all four starting offsets of the repeating cycle. Use an input length of three with its shifted targets. Compare predictions for **red blue red** and **red green red**. The last token and position agree. Which earlier token resolves the ambiguity?

With balanced offsets a lone red has two equally frequent successors. A model cannot resolve that ambiguity from the first token alone. Inspect loss by position. Compare with a baseline that only sees the last token. A low score on repeated windows demonstrates fitting this pattern. It cannot establish generalization to new language.

Try one ablation. Remove cross-position mixing by forcing each query to use only itself. Keep the remaining setup fixed. Predict which examples suffer, then explain what you observed.

<details>
<summary>After your attempt · Worked example · Design a comparison with a control</summary>

Use two invented contexts, oak–ash and elm–ash. Each occurs once. Their next words differ. A fixed baseline gives each correct target probability 0.5. A second rule assigns them 0.8 and 0.9. Which rule should have the lower mean loss?

**General notation**

$$
\underbrace{\Delta}_{\text{loss reduction}}= \overbrace{L_{\mathrm{base}}}^{\text{last word only}}-\underbrace{L_{\mathrm{context}}}_{\text{earlier word available}}
$$

**We say** “Delta equals the mean loss of the baseline minus the mean loss of the rule with context.”

**This example**

$$
\underbrace{\Delta}_{\text{nats per target}}= \overbrace{(-\ln0.5)}^{\text{baseline}} - \underbrace{\frac{-\ln0.8-\ln0.9}{2}}_{\text{context mean}} \approx0.5289
$$

**We say** “Delta equals negative log of one half minus the average of negative log zero point eight and negative log zero point nine. The reduction is about zero point five two eight nine nats per target.”

**Trace the calculation**

1. Take the negative natural log of the probability assigned to the correct target in each case. Average across the same two cases for each rule.
2. The baseline mean is about 0.6931. The second mean is about 0.1643. Subtract before rounding. A positive difference favors the second rule on these cases.
3. These probabilities are supplied for arithmetic practice. They are not measurements from training. In a new run, compare identical windows, seeds and update budgets before interpreting a change.

**Read the graph**

![A controlled comparison uses the same targets. Within each pair, both rules score the same target or set of targets.](figures/08-d.svg)

Within each pair, both rules score the same target or set of targets. Compare each individual gap with the gap in the means.

**Python implementation**

```python
def context_cost():
    from math import log
    rows = []
    for probabilities in ([0.5, 0.5], [0.8, 0.9]):
        costs = [-log(p) for p in probabilities]
        rows.append(costs + [sum(costs) / len(costs)])
    return rows


print(context_cost())
```

From the repository root, `python lessons/examples/learn.py D` prints the result. Add `--plot` to draw the graph. [Example source](examples/learn.py) · [Plotting guide](examples/README.md)

**Predict one change.** The rightmost pair compares `rows[0][2]` and `rows[1][2]`. What happens to the gap if both context probabilities fall to 0.5?

</details>

**Sources for the worked examples**

[Cross-entropy loss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) · [Gradient descent](https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD.html)

[Next · Return to the paper](09-paper.md) · [Autograd](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) · [Calculus, chapter 5](https://mml-book.github.io/)

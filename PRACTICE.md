# Your implementation and checks

[First exercise](lessons/01-mix.md) · [Notebook](workbook.ipynb) · [Notation](NOTATION.md)

Start on paper. For code, use a blank Python file or a copy of the workbook in JupyterLab. The workbook has prompts and empty cells. The first four lessons need only Python and its standard library. Keep your own work in a folder such as `work/`. Record the exact cell or file where your first unexpected result occurs.

## Build one operation at a time

Choose one row below. Predict the result, write a test for it and implement just that operation. Keep the first version even after learning a shorter method. Numeric values below are practice checks, separate from the main color calculation.

| Operation | Input or change | What to check after predicting |
| --- | --- | --- |
| Weighted sum | Weights [0.25, 0.75], rows [4, 0] and [0, 8] | Output [1, 6]. Reversing both lists together leaves it unchanged. |
| Dot product | [−1, 2] and [3, 5] | One scalar, 7. A mismatched length should fail clearly. |
| Raw scores | Two queries, five keys, each with three coordinates | Two rows of five numbers |
| Masked softmax | [0, 0, 50] with the last key hidden | [0.5, 0.5, 0]. A fully hidden row should fail clearly in our implementation. |
| Matrix product | Rows [1, 2, 3] and [4, 5, 6] times the column [1, 0, −1] | A 2 × 1 result with −2 in both rows |
| Attention | All visible values equal [3, 7] | Every mixture returns [3, 7] regardless of its scores, within rounding error. |
| Causality | Replace the final token | Earlier outputs remain unchanged with dropout off. |
| Normalization | Constant row with initial scale and offset | Finite zeros |
| Residual block | Force both branches to return zero | Output equals input |
| Vocabulary loss | Three equal logits and any valid target | Natural log of 3, about 1.0986 |
| Training | One small gradient step | Compare the measured loss change with the predicted direction. Investigate any disagreement. |

## Find the first difference

When a check fails, compare one entry at a time. Use this order for a head.

1. Confirm IDs, row order and shapes.
2. Compare one row of each projection with a hand calculation.
3. Check one raw score and its scale.
4. Verify which sources are visible and that each row of weights sums to one.
5. Multiply one row of weights by one column of values.

Write down the last correct number and the first surprising number. That gives a tutor something precise to help with.

## Compare implementations

Keep all inputs and weights identical. Use small, fixed arrays for the comparison. Compare plain Python with NumPy first. Then use PyTorch tensors with the same shapes and precision. Try a small absolute tolerance such as one millionth for simple examples. Explain larger differences rather than increasing the tolerance immediately.

Only after your own head passes, compare it with [PyTorch scaled dot-product attention](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html). Use zero dropout and the same scaling. Check mask conventions before copying a Boolean mask. Keep a batch axis and a head axis separate when you introduce them.

[Record your own next step](LEARNING.md#record-your-next-step)

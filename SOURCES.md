# Sources and deeper reading

[Course home](README.md) · [Notation](NOTATION.md)

Use one source when a question comes up. The examples, color sequence, hand-picked weights, two-head model and practice tests are teaching choices for this course. The numeric checks are calculations on those examples. They are independent of real model measurements.

| When | Source | What to look for |
| --- | --- | --- |
| Lessons 1–4 | [Vaswani et al., Attention Is All You Need](https://arxiv.org/pdf/1706.03762) | Section 3.2 and equation 1 for the weighted sum, scaling and attention heads |
| Lessons 1–2 | [Python tutorial](https://docs.python.org/3/tutorial/introduction.html#lists) · [Control flow](https://docs.python.org/3/tutorial/controlflow.html#for-statements) | Indexing and loops |
| Lessons 2–4 | [Mathematics for Machine Learning](https://mml-book.github.io/) | Chapters 2 and 3 for matrix multiplication and inner products |
| Lessons 3–4 | [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | Follow a single token through attention using the drawings |
| Lessons 4–6 | [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) | Compare the attention implementation after making your own attempt. Check normalization order separately. |
| Lessons 5–6 | [Original architecture](https://arxiv.org/abs/1706.03762) · [Xiong et al., On Layer Normalization in the Transformer Architecture](https://arxiv.org/abs/2002.04745) | Residual branches, feed-forward layers, positions and the two normalization orders |
| Lessons 6–8 | [LayerNorm](https://docs.pytorch.org/docs/stable/generated/torch.nn.LayerNorm.html) · [CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) · [Autograd](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) | Variance convention, raw logits and differentiation |
| Lesson 9 | [Dive into Deep Learning](https://www.d2l.ai/chapter_attention-mechanisms-and-transformers/transformer.html) | Contrast encoder, decoder and cross-attention |

The course stands on its own. Use these public references to compare a method after your own attempt. The repository does not redistribute the papers or textbooks.

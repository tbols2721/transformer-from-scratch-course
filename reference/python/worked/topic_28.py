"""28   Cross-entropy

General notation
We say “H of p and q equals the negative sum of p sub i times the natural log of q sub i.”

This example
We say “The negative natural log of the probability of token ID 1 equals the natural log of (e to the negative 2 plus 1 plus e to the negative 3), about 0.169846.”

Goodfellow, Bengio & Courville, Deep Learning, §3.13
"""

SOURCE = "https://www.deeplearningbook.org/contents/prob.html"

CARD_NOTATION = (
    r"H(p,q)=-\sum_{i=1}^{C}p_i\ln q_i",
    r"-\ln p_{\mathrm{ID}\,1}=\ln(e^{-2}+1+e^{-3})\approx0.169846",
)


# %% 28.01  A certain correct forecast
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(1)]=0
# We say “H is the negative of the sum of 1 times log 1. Using natural logs, the loss equals
# 0 nats.”
def example_01():
    """Compute cross-entropy for target [1, 0] and model probabilities [1, 0]."""
    import math
    p, q = [1, 0], [1, 0]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.02  An even split
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(0.5)]\approx 0.693147
# We say “H is the negative of the sum of 1 times log 0.5. Using natural logs, the loss is
# about 0.693147 nats.”
def example_02():
    """Compute cross-entropy for target [1, 0] and model probabilities [0.5, 0.5]."""
    import math
    p, q = [1, 0], [0.5, 0.5]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.03  A confident correct guess
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(0.9)]\approx 0.105361
# We say “H is the negative of the sum of 1 times log 0.9. Using natural logs, the loss is
# about 0.105361 nats.”
def example_03():
    """Compute cross-entropy for target [1, 0] and model probabilities [0.9, 0.1]."""
    import math
    p, q = [1, 0], [0.9, 0.1]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.04  A confident miss
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(0.1)]\approx 2.30259
# We say “H is the negative of the sum of 1 times log 0.1. Using natural logs, the loss is
# about 2.30259 nats.”
def example_04():
    """Compute cross-entropy for target [1, 0] and model probabilities [0.1, 0.9]."""
    import math
    p, q = [1, 0], [0.1, 0.9]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.05  Select the middle class
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(0.6)]\approx 0.510826
# We say “H is the negative of the sum of 1 times log 0.6. Using natural logs, the loss is
# about 0.510826 nats.”
def example_05():
    """Compute cross-entropy for target [0, 1, 0] and model probabilities [0.1, 0.6, 0.3]."""
    import math
    p, q = [0, 1, 0], [0.1, 0.6, 0.3]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.06  Fair target, fair model
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[0.5\ln(0.5)+0.5\ln(0.5)]\approx 0.693147
# We say “H is the negative of the sum of 0.5 times log 0.5 plus 0.5 times log 0.5. Using
# natural logs, the loss is about 0.693147 nats.”
def example_06():
    """Compute cross-entropy for target [0.5, 0.5] and model probabilities [0.5, 0.5]."""
    import math
    p, q = [0.5, 0.5], [0.5, 0.5]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.07  Fair target, biased model
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[0.5\ln(0.9)+0.5\ln(0.1)]\approx 1.20397
# We say “H is the negative of the sum of 0.5 times log 0.9 plus 0.5 times log 0.1. Using
# natural logs, the loss is about 1.20397 nats.”
def example_07():
    """Compute cross-entropy for target [0.5, 0.5] and model probabilities [0.9, 0.1]."""
    import math
    p, q = [0.5, 0.5], [0.9, 0.1]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.08  Matching a skewed target
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[0.75\ln(0.75)+0.25\ln(0.25)]\approx 0.562335
# We say “H is the negative of the sum of 0.75 times log 0.75 plus 0.25 times log 0.25.
# Using natural logs, the loss is about 0.562335 nats.”
def example_08():
    """Compute cross-entropy for target [0.75, 0.25] and model probabilities [0.75, 0.25]."""
    import math
    p, q = [0.75, 0.25], [0.75, 0.25]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.09  Reversing a target
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[0.75\ln(0.25)+0.25\ln(0.75)]\approx 1.11164
# We say “H is the negative of the sum of 0.75 times log 0.25 plus 0.25 times log 0.75.
# Using natural logs, the loss is about 1.11164 nats.”
def example_09():
    """Compute cross-entropy for target [0.75, 0.25] and model probabilities [0.25, 0.75]."""
    import math
    p, q = [0.75, 0.25], [0.25, 0.75]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.10  Three soft target weights
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[0.2\ln(0.4)+0.3\ln(0.4)+0.5\ln(0.2)]\approx 1.26286
# We say “H is the negative of the sum of 0.2 times log 0.4 plus 0.3 times log 0.4 plus 0.5
# times log 0.2. Using natural logs, the loss is about 1.26286 nats.”
def example_10():
    """Compute cross-entropy for target [0.2, 0.3, 0.5] and model probabilities [0.4, 0.4, 0.2]."""
    import math
    p, q = [0.2, 0.3, 0.5], [0.4, 0.4, 0.2]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.11  Next color
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(0.7)]\approx 0.356675
# We say “H is the negative of the sum of 1 times log 0.7. Using natural logs, the loss is
# about 0.356675 nats.”
def example_11():
    """The vocabulary is red, blue, green. The observed next token is green. Compute cross-entropy for target [0, 0, 1] and model probabilities [0.1, 0.2, 0.7]."""
    import math
    p, q = [0, 0, 1], [0.1, 0.2, 0.7]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.12  Classifying scanned labels
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[0.8\ln(0.6)+0.2\ln(0.4)]\approx 0.591919
# We say “H is the negative of the sum of 0.8 times log 0.6 plus 0.2 times log 0.4. Using
# natural logs, the loss is about 0.591919 nats.”
def example_12():
    """In a sample, 80% of labels are printed and 20% handwritten. Use one fixed prediction for all scans. Compute cross-entropy for target [0.8, 0.2] and model probabilities [0.6, 0.4]."""
    import math
    p, q = [0.8, 0.2], [0.6, 0.4]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.13  Rare message
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(0.01)]\approx 4.60517
# We say “H is the negative of the sum of 1 times log 0.01. Using natural logs, the loss is
# about 4.60517 nats.”
def example_13():
    """A filter assigned 1% to the alert class. The observed message was an alert. Compute cross-entropy for target [0, 1] and model probabilities [0.99, 0.01]."""
    import math
    p, q = [0, 1], [0.99, 0.01]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.14  Parcel routing
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[0.6\ln(0.5)+0.3\ln(0.25)+0.1\ln(0.25)]\approx 0.970406
# We say “H is the negative of the sum of 0.6 times log 0.5 plus 0.3 times log 0.25 plus 0.1
# times log 0.25. Using natural logs, the loss is about 0.970406 nats.”
def example_14():
    """Actual route shares for three depots are 60%, 30% and 10%. A fixed model predicted another mix. Compute cross-entropy for target [0.6, 0.3, 0.1] and model probabilities [0.5, 0.25, 0.25]."""
    import math
    p, q = [0.6, 0.3, 0.1], [0.5, 0.25, 0.25]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# %% 28.15  Recognizing a spoken word
# General notation  H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i
# We say “H of p and q is the negative of the sum over indices with positive p sub i of p
# sub i times the natural log of q sub i.”
# This example      H=-[1\ln(0.45)]\approx 0.798508
# We say “H is the negative of the sum of 1 times log 0.45. Using natural logs, the loss is
# about 0.798508 nats.”
def example_15():
    """The recognizer lists three candidates. The second candidate was spoken. Compute cross-entropy for target [0, 1, 0] and model probabilities [0.4, 0.45, 0.15]."""
    import math
    p, q = [0, 1, 0], [0.4, 0.45, 0.15]
    terms = []
    for a, b in zip(p, q):
        terms.append(-a*math.log(b) if a else 0)
    result = sum(terms)
    return result


# Teaching notes for study.py
CASES = {1: {'title': 'A certain correct forecast',
     'question': 'Compute cross-entropy for target [1, 0] and model probabilities [1, 0].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[1\ln(1)]=0",
     'reading': 'The loss equals the negative natural log of 1, the probability assigned to the '
                'observed class.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The observed class is position 1. Its Python index is 0. Ignore other classes '
               'because they carry zero target mass.',
               'At position 1, the negative natural log of 1 is about 0. Multiply by 1 to obtain '
               '0.',
               'The plotted loss terms are [0, 0]. A class with zero target weight contributes '
               'zero without a logarithm. Add the terms once.',
               'The total is about 0 nats. Natural logarithms set the unit. Only the mass assigned '
               'to the observed class enters this loss.'],
     'answer': 'Cross-entropy is approximately 0 nats.',
     'check': 'Exponentiating the negative loss must recover the observed probability. Here '
              'exp(−0) is approximately 1.'},
 2: {'title': 'An even split',
     'question': 'Compute cross-entropy for target [1, 0] and model probabilities [0.5, 0.5].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[1\ln(0.5)]\approx 0.693147",
     'reading': 'The loss equals the negative natural log of 0.5, the probability assigned to the '
                'observed class.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The observed class is position 1. Its Python index is 0. Ignore other classes '
               'because they carry zero target mass.',
               'At position 1, the negative natural log of 0.5 is about 0.693147. Multiply by 1 to '
               'obtain 0.693147.',
               'The plotted loss terms are [0.693147, 0]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 0.693147 nats. Natural logarithms set the unit. Only the mass '
               'assigned to the observed class enters this loss.'],
     'answer': 'Cross-entropy is approximately 0.693147 nats.',
     'check': 'Exponentiating the negative loss must recover the observed probability. Here '
              'exp(−0.693147) is approximately 0.5.'},
 3: {'title': 'A confident correct guess',
     'question': 'Compute cross-entropy for target [1, 0] and model probabilities [0.9, 0.1].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[1\ln(0.9)]\approx 0.105361",
     'reading': 'The loss equals the negative natural log of 0.9, the probability assigned to the '
                'observed class.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The observed class is position 1. Its Python index is 0. Ignore other classes '
               'because they carry zero target mass.',
               'At position 1, the negative natural log of 0.9 is about 0.105361. Multiply by 1 to '
               'obtain 0.105361.',
               'The plotted loss terms are [0.105361, 0]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 0.105361 nats. Natural logarithms set the unit. Only the mass '
               'assigned to the observed class enters this loss.'],
     'answer': 'Cross-entropy is approximately 0.105361 nats.',
     'check': 'Exponentiating the negative loss must recover the observed probability. Here '
              'exp(−0.105361) is approximately 0.9.'},
 4: {'title': 'A confident miss',
     'question': 'Compute cross-entropy for target [1, 0] and model probabilities [0.1, 0.9].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[1\ln(0.1)]\approx 2.30259",
     'reading': 'The loss equals the negative natural log of 0.1, the probability assigned to the '
                'observed class.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The observed class is position 1. Its Python index is 0. Ignore other classes '
               'because they carry zero target mass.',
               'At position 1, the negative natural log of 0.1 is about 2.30259. Multiply by 1 to '
               'obtain 2.30259.',
               'The plotted loss terms are [2.30259, 0]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 2.30259 nats. Natural logarithms set the unit. Only the mass '
               'assigned to the observed class enters this loss.'],
     'answer': 'Cross-entropy is approximately 2.30259 nats.',
     'check': 'Exponentiating the negative loss must recover the observed probability. Here '
              'exp(−2.30259) is approximately 0.1.'},
 5: {'title': 'Select the middle class',
     'question': 'Compute cross-entropy for target [0, 1, 0] and model probabilities [0.1, 0.6, '
                 '0.3].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[1\ln(0.6)]\approx 0.510826",
     'reading': 'The loss equals the negative natural log of 0.6, the probability assigned to the '
                'observed class.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The observed class is position 2. Its Python index is 1. Ignore other classes '
               'because they carry zero target mass.',
               'At position 2, the negative natural log of 0.6 is about 0.510826. Multiply by 1 to '
               'obtain 0.510826.',
               'The plotted loss terms are [0, 0.510826, 0]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 0.510826 nats. Natural logarithms set the unit. Only the mass '
               'assigned to the observed class enters this loss.'],
     'answer': 'Cross-entropy is approximately 0.510826 nats.',
     'check': 'Exponentiating the negative loss must recover the observed probability. Here '
              'exp(−0.510826) is approximately 0.6.'},
 6: {'title': 'Fair target, fair model',
     'question': 'Compute cross-entropy for target [0.5, 0.5] and model probabilities [0.5, 0.5].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[0.5\ln(0.5)+0.5\ln(0.5)]\approx 0.693147",
     'reading': 'Average the negative natural logs of the predicted probabilities using the target '
                'weights.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The target spreads mass across classes. Use each target probability as a weight. '
               'Do not reduce the target to its largest class.',
               'At position 1, the negative natural log of 0.5 is about 0.693147. Multiply by 0.5 '
               'to obtain 0.346574.',
               'The plotted loss terms are [0.346574, 0.346574]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 0.693147 nats. Natural logarithms set the unit. Each weight is '
               'already included. Dividing by the class count again would distort this average.'],
     'answer': 'Cross-entropy is approximately 0.693147 nats.',
     'check': 'Predicting the target itself gives 0.693147 nats. The excess loss is approximately '
              '0 nats. It cannot be negative in exact arithmetic.'},
 7: {'title': 'Fair target, biased model',
     'question': 'Compute cross-entropy for target [0.5, 0.5] and model probabilities [0.9, 0.1].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[0.5\ln(0.9)+0.5\ln(0.1)]\approx 1.20397",
     'reading': 'Average the negative natural logs of the predicted probabilities using the target '
                'weights.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The target spreads mass across classes. Use each target probability as a weight. '
               'Do not reduce the target to its largest class.',
               'At position 1, the negative natural log of 0.9 is about 0.105361. Multiply by 0.5 '
               'to obtain 0.0526803.',
               'The plotted loss terms are [0.0526803, 1.15129]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 1.20397 nats. Natural logarithms set the unit. Each weight is '
               'already included. Dividing by the class count again would distort this average.'],
     'answer': 'Cross-entropy is approximately 1.20397 nats.',
     'check': 'Predicting the target itself gives 0.693147 nats. The excess loss is approximately '
              '0.510826 nats. It cannot be negative in exact arithmetic.'},
 8: {'title': 'Matching a skewed target',
     'question': 'Compute cross-entropy for target [0.75, 0.25] and model probabilities [0.75, '
                 '0.25].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[0.75\ln(0.75)+0.25\ln(0.25)]\approx 0.562335",
     'reading': 'Average the negative natural logs of the predicted probabilities using the target '
                'weights.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The target spreads mass across classes. Use each target probability as a weight. '
               'Do not reduce the target to its largest class.',
               'At position 1, the negative natural log of 0.75 is about 0.287682. Multiply by '
               '0.75 to obtain 0.215762.',
               'The plotted loss terms are [0.215762, 0.346574]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 0.562335 nats. Natural logarithms set the unit. Each weight is '
               'already included. Dividing by the class count again would distort this average.'],
     'answer': 'Cross-entropy is approximately 0.562335 nats.',
     'check': 'Predicting the target itself gives 0.562335 nats. The excess loss is approximately '
              '0 nats. It cannot be negative in exact arithmetic.'},
 9: {'title': 'Reversing a target',
     'question': 'Compute cross-entropy for target [0.75, 0.25] and model probabilities [0.25, '
                 '0.75].',
     'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
     'substitution': r"H=-[0.75\ln(0.25)+0.25\ln(0.75)]\approx 1.11164",
     'reading': 'Average the negative natural logs of the predicted probabilities using the target '
                'weights.',
     'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
               'probability, so the loss is finite.',
               'The target spreads mass across classes. Use each target probability as a weight. '
               'Do not reduce the target to its largest class.',
               'At position 1, the negative natural log of 0.25 is about 1.38629. Multiply by 0.75 '
               'to obtain 1.03972.',
               'The plotted loss terms are [1.03972, 0.0719205]. A class with zero target weight '
               'contributes zero without a logarithm. Add the terms once.',
               'The total is about 1.11164 nats. Natural logarithms set the unit. Each weight is '
               'already included. Dividing by the class count again would distort this average.'],
     'answer': 'Cross-entropy is approximately 1.11164 nats.',
     'check': 'Predicting the target itself gives 0.562335 nats. The excess loss is approximately '
              '0.549306 nats. It cannot be negative in exact arithmetic.'},
 10: {'title': 'Three soft target weights',
      'question': 'Compute cross-entropy for target [0.2, 0.3, 0.5] and model probabilities [0.4, '
                  '0.4, 0.2].',
      'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
      'substitution': r"H=-[0.2\ln(0.4)+0.3\ln(0.4)+0.5\ln(0.2)]\approx 1.26286",
      'reading': 'Average the negative natural logs of the predicted probabilities using the '
                 'target weights.',
      'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
                'probability, so the loss is finite.',
                'The target spreads mass across classes. Use each target probability as a weight. '
                'Do not reduce the target to its largest class.',
                'At position 1, the negative natural log of 0.4 is about 0.916291. Multiply by 0.2 '
                'to obtain 0.183258.',
                'The plotted loss terms are [0.183258, 0.274887, 0.804719]. A class with zero '
                'target weight contributes zero without a logarithm. Add the terms once.',
                'The total is about 1.26286 nats. Natural logarithms set the unit. Each weight is '
                'already included. Dividing by the class count again would distort this average.'],
      'answer': 'Cross-entropy is approximately 1.26286 nats.',
      'check': 'Predicting the target itself gives 1.02965 nats. The excess loss is approximately '
               '0.233211 nats. It cannot be negative in exact arithmetic.'},
 11: {'title': 'Next color',
      'question': 'The vocabulary is red, blue, green. The observed next token is green. Compute '
                  'cross-entropy for target [0, 0, 1] and model probabilities [0.1, 0.2, 0.7].',
      'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
      'substitution': r"H=-[1\ln(0.7)]\approx 0.356675",
      'reading': 'The loss equals the negative natural log of 0.7, the probability assigned to the '
                 'observed class.',
      'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
                'probability, so the loss is finite.',
                'The observed class is position 3. Its Python index is 2. Ignore other classes '
                'because they carry zero target mass.',
                'At position 3, the negative natural log of 0.7 is about 0.356675. Multiply by 1 '
                'to obtain 0.356675.',
                'The plotted loss terms are [0, 0, 0.356675]. A class with zero target weight '
                'contributes zero without a logarithm. Add the terms once.',
                'The total is about 0.356675 nats. Natural logarithms set the unit. Only the mass '
                'assigned to the observed class enters this loss.'],
      'answer': 'Cross-entropy is approximately 0.356675 nats.',
      'check': 'Exponentiating the negative loss must recover the observed probability. Here '
               'exp(−0.356675) is approximately 0.7.'},
 12: {'title': 'Classifying scanned labels',
      'question': 'In a sample, 80% of labels are printed and 20% handwritten. Use one fixed '
                  'prediction for all scans. Compute cross-entropy for target [0.8, 0.2] and model '
                  'probabilities [0.6, 0.4].',
      'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
      'substitution': r"H=-[0.8\ln(0.6)+0.2\ln(0.4)]\approx 0.591919",
      'reading': 'Average the negative natural logs of the predicted probabilities using the '
                 'target weights.',
      'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
                'probability, so the loss is finite.',
                'The target spreads mass across classes. Use each target probability as a weight. '
                'Do not reduce the target to its largest class.',
                'At position 1, the negative natural log of 0.6 is about 0.510826. Multiply by 0.8 '
                'to obtain 0.40866.',
                'The plotted loss terms are [0.40866, 0.183258]. A class with zero target weight '
                'contributes zero without a logarithm. Add the terms once.',
                'The total is about 0.591919 nats. Natural logarithms set the unit. Each weight is '
                'already included. Dividing by the class count again would distort this average.'],
      'answer': 'Cross-entropy is approximately 0.591919 nats.',
      'check': 'Predicting the target itself gives 0.500402 nats. The excess loss is approximately '
               '0.0915162 nats. It cannot be negative in exact arithmetic.'},
 13: {'title': 'Rare message',
      'question': 'A filter assigned 1% to the alert class. The observed message was an alert. '
                  'Compute cross-entropy for target [0, 1] and model probabilities [0.99, 0.01].',
      'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
      'substitution': r"H=-[1\ln(0.01)]\approx 4.60517",
      'reading': 'The loss equals the negative natural log of 0.01, the probability assigned to '
                 'the observed class.',
      'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
                'probability, so the loss is finite.',
                'The observed class is position 2. Its Python index is 1. Ignore other classes '
                'because they carry zero target mass.',
                'At position 2, the negative natural log of 0.01 is about 4.60517. Multiply by 1 '
                'to obtain 4.60517.',
                'The plotted loss terms are [0, 4.60517]. A class with zero target weight '
                'contributes zero without a logarithm. Add the terms once.',
                'The total is about 4.60517 nats. Natural logarithms set the unit. Only the mass '
                'assigned to the observed class enters this loss.'],
      'answer': 'Cross-entropy is approximately 4.60517 nats.',
      'check': 'Exponentiating the negative loss must recover the observed probability. Here '
               'exp(−4.60517) is approximately 0.01.'},
 14: {'title': 'Parcel routing',
      'question': 'Actual route shares for three depots are 60%, 30% and 10%. A fixed model '
                  'predicted another mix. Compute cross-entropy for target [0.6, 0.3, 0.1] and '
                  'model probabilities [0.5, 0.25, 0.25].',
      'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
      'substitution': r"H=-[0.6\ln(0.5)+0.3\ln(0.25)+0.1\ln(0.25)]\approx 0.970406",
      'reading': 'Average the negative natural logs of the predicted probabilities using the '
                 'target weights.',
      'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
                'probability, so the loss is finite.',
                'The target spreads mass across classes. Use each target probability as a weight. '
                'Do not reduce the target to its largest class.',
                'At position 1, the negative natural log of 0.5 is about 0.693147. Multiply by 0.6 '
                'to obtain 0.415888.',
                'The plotted loss terms are [0.415888, 0.415888, 0.138629]. A class with zero '
                'target weight contributes zero without a logarithm. Add the terms once.',
                'The total is about 0.970406 nats. Natural logarithms set the unit. Each weight is '
                'already included. Dividing by the class count again would distort this average.'],
      'answer': 'Cross-entropy is approximately 0.970406 nats.',
      'check': 'Predicting the target itself gives 0.897946 nats. The excess loss is approximately '
               '0.0724603 nats. It cannot be negative in exact arithmetic.'},
 15: {'title': 'Recognizing a spoken word',
      'question': 'The recognizer lists three candidates. The second candidate was spoken. Compute '
                  'cross-entropy for target [0, 1, 0] and model probabilities [0.4, 0.45, 0.15].',
      'notation': r"H(p,q)=-\sum_{i:p_i>0}p_i\ln q_i",
      'substitution': r"H=-[1\ln(0.45)]\approx 0.798508",
      'reading': 'The loss equals the negative natural log of 0.45, the probability assigned to '
                 'the observed class.',
      'steps': ['Both rows sum to one. Every class with positive target mass has positive model '
                'probability, so the loss is finite.',
                'The observed class is position 2. Its Python index is 1. Ignore other classes '
                'because they carry zero target mass.',
                'At position 2, the negative natural log of 0.45 is about 0.798508. Multiply by 1 '
                'to obtain 0.798508.',
                'The plotted loss terms are [0, 0.798508, 0]. A class with zero target weight '
                'contributes zero without a logarithm. Add the terms once.',
                'The total is about 0.798508 nats. Natural logarithms set the unit. Only the mass '
                'assigned to the observed class enters this loss.'],
      'answer': 'Cross-entropy is approximately 0.798508 nats.',
      'check': 'Exponentiating the negative loss must recover the observed probability. Here '
               'exp(−0.798508) is approximately 0.45.'}}

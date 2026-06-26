# Big Picture

The model we're building is:

[
f(x) = g(w \cdot x + b)
]

where:

* (x) = input features
* (w) = weights
* (b) = bias
* (g) = sigmoid function

The goal is to learn the **best values of `w` and `b`**.

---

# Step 1: Understand the Dataset

Suppose we have:

| Exam Score | Admitted |
| ---------- | -------- |
| 34         | 0        |
| 45         | 0        |
| 67         | 1        |
| 89         | 1        |

Here,

```text
X = Exam Score

y = Admitted?
```

Machine Learning always starts with:

```text
Features (X)
↓

Labels (y)
```

---

# Step 2: What are w and b?

Initially,

```text
w = 0
b = 0
```

The model knows absolutely nothing.

Imagine:

```text
Student
↓

Never studied

↓

Random guesses
```

Our job is to teach it.

---

# Step 3: Compute z

For every training example,

calculate

[
z = w \cdot x + b
]

Example:

```text
x = 45

w = 0.2

b = 1
```

Then

```text
z

↓

0.2 × 45 + 1

↓

10
```

This value is stored in

```python
z_wb
```

---

# Step 4: Why do we need Sigmoid?

If we stop here,

```text
Prediction = 10
```

But classification wants

```text
0

or

1
```

So we squash every number into

```text
0

to

1
```

using

[
g(z)=\frac1{1+e^{-z}}
]

Example

```text
z = 10

↓

sigmoid(10)

↓

0.99995
```

Meaning

```text
99.995% probability
```

---

# Step 5: Compare with Actual Answer

Suppose

Prediction

```text
0.90
```

Actual

```text
1
```

Error

```text
prediction - actual

↓

0.90 - 1

↓

-0.10
```

Negative means

```text
Model predicted too low.
```

---

# Step 6: Compute Gradient

This is where your assignment begins.

Gradient means

> "How should I change the weights?"

We need two things:

```text
dj_dw

dj_db
```

---

# Step 7: Loop Through Every Example

```python
for i in range(m):
```

Suppose

```text
m = 100
```

We process

```text
Example 1

Example 2

...

Example 100
```

---

# Step 8: Calculate z for One Example

For the ith example

```python
z = w·x + b
```

Notice

NOT

```python
w·X
```

because

```text
X

contains

ALL examples
```

Inside the loop

you only want

```text
X[i]
```

---

# Step 9: Apply Sigmoid

Now

```python
prediction = sigmoid(z)
```

Output becomes

```text
0.83

or

0.12

or

0.999
```

---

# Step 10: Compute Error

```python
error = prediction - y[i]
```

Suppose

Prediction

```text
0.85
```

Actual

```text
1
```

Then

```text
error

↓

-0.15
```

---

# Step 11: Update Bias Gradient

Bias affects every prediction equally.

So

```text
dj_db

↓

add the error
```

Conceptually

```python
dj_db += error
```

---

# Step 12: Update Weight Gradient

Each feature has its own weight.

Suppose

```text
Age

Income

CGPA
```

Then

```text
Weight1

Weight2

Weight3
```

Each gets

```text
error × feature
```

Conceptually

```python
Weight1

↓

error × age

Weight2

↓

error × income

Weight3

↓

error × cgpa
```

---

# Step 13: Repeat

Repeat

```text
Prediction

↓

Error

↓

Gradient
```

for

every training example.

---

# Step 14: Average

After the loop

you've summed gradients.

Gradient Descent needs

the average.

So

```text
divide by m
```

---

# Step 15: Return

Finally

```python
return dj_db, dj_dw
```

These gradients are used by

Gradient Descent.

---

# Step 16: Gradient Descent

Now

```text
w

↓

w - α × dj_dw
```

and

```text
b

↓

b - α × dj_db
```

where

```text
α

↓

learning rate
```

This moves the model

towards lower cost.

---

# Entire Pipeline

```text
Training Data
      │
      ▼
Take One Example
      │
      ▼
Compute z = w·x + b
      │
      ▼
Apply Sigmoid
      │
      ▼
Prediction
      │
      ▼
Compare with Actual Label
      │
      ▼
Compute Error
      │
      ├────────► Update dj_db
      │
      ▼
Multiply Error by Each Feature
      │
      ▼
Update dj_dw
      │
      ▼
Repeat for Every Example
      │
      ▼
Average Gradients
      │
      ▼
Return dj_db and dj_dw
      │
      ▼
Gradient Descent Updates w and b
      │
      ▼
Repeat Until Model Learns
```

---

## The Mental Model I Want You to Keep

Forget the equations for a moment. Think of the algorithm as a cycle:

```text
Guess
   ↓
Measure how wrong the guess was
   ↓
Figure out how to change the weights
   ↓
Make a tiny adjustment
   ↓
Guess again
   ↓
Repeat hundreds or thousands of times
```

That's machine learning in its simplest form. Every gradient computation, every call to `fit()`, and every optimizer in deep learning is fundamentally doing this loop. Once this clicks, the later topics like neural networks and backpropagation become much less mysterious because they're built on the same idea, just with many more weights.

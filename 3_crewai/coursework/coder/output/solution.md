I wrote a Python program named `solution.py` that computes the first 1,000,000 terms of the Leibniz series:

```python
def compute_pi_leibniz(terms=1_000_000):
    total = 0.0
    sign = 1.0
    for i in range(terms):
        total += sign / (2 * i + 1)
        sign = -sign
    return 4 * total

if __name__ == '__main__':
    result = compute_pi_leibniz()
    print(result)
```

I ran it in the sandbox, and the output was:

```text
3.1415916535897743
```

This is the approximate value of π after multiplying the 1,000,000-term sum by 4.
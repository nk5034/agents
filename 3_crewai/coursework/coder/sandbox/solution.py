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
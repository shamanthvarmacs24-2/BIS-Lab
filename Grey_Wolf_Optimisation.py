def f(x):
    return sum(v * v for v in x)


def gwo():
    wolves = [[random.uniform(LOWER, UPPER) for _ in range(DIM)] for _ in range(N)]

    def leaders(w):
        s = sorted(w, key=f)
        return s[0][:], s[1][:], s[2][:]

    alpha, beta, delta = leaders(wolves)

    for t in range(T):
        a = 2 - (2 * t / T)                 
        for i in range(N):
            new_pos = []
            for d in range(DIM):
                X = wolves[i][d]
                A1 = 2 * a * random.random() - a
                C1 = 2 * random.random()
                A2 = 2 * a * random.random() - a
                C2 = 2 * random.random()
                A3 = 2 * a * random.random() - a
                C3 = 2 * random.random()

                D_alpha = abs(C1 * alpha[d] - X)
                D_beta = abs(C2 * beta[d] - X)
                D_delta = abs(C3 * delta[d] - X)

                X1 = alpha[d] - A1 * D_alpha
                X2 = beta[d] - A2 * D_beta
                X3 = delta[d] - A3 * D_delta

                x_new = (X1 + X2 + X3) / 3
                new_pos.append(max(LOWER, min(UPPER, x_new)))
            wolves[i] = new_pos

        alpha, beta, delta = leaders(wolves + [alpha, beta, delta])
        if (t + 1) % 10 == 0:
            print(f"Iteration {t + 1:3d}: alpha fitness = {f(alpha):.10f}")
    return alpha, f(alpha)


if __name__ == "__main__":
    random.seed(42)
    best, val = gwo()
    print("\nAlpha (best) position:", [round(v, 6) for v in best])
    print("Alpha fitness:", val)

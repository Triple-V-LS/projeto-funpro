import numpy as np

def fx(x):
    return (x**2 + x**3 + 4 * x) 

def valor_exato(a: float, b: float) -> float:
    F = lambda x: (x**3 / 3) + (x**4 / 4) + (2 * x**2)
    return F(b) - F(a)

def integral_monte_carlo(fx, a, b, n=10000, seed=None):
    rng = np.random.default_rng(seed)
    x = rng.uniform(a, b, n)
    valores = fx(x)
    return (b - a) * np.mean(valores)

def replicacoes(f, a, b, n, reps, seed=None):
    rng = np.random.default_rng(seed)
    return np.array([integral_monte_carlo(f, a, b, n, rng) for _ in range(reps)])


import numpy as np


def prob_simbol_2(p: float, n: int = 5) -> float:
    if p < 0 or p > 0.5:
        raise ValueError("Valoarea lui p trebuie sa fie in intervalul [0, 0.5]")

    P0 = np.array([1.0, 0.0, 0.0])

    T = np.array([
        [p, 1 - 2 * p, p],
        [1 - 2 * p, p, p],
        [p, p, 1 - 2 * p]
    ])
    T_putere_n = np.linalg.matrix_power(T, n)
    P5 = P0 @ T_putere_n
    return P5[1]


if __name__ == "__main__":
    p = float(input("Scrie o probabilitate de transmitere: "))
    print("Prob de transmitere a simbolului 2 dupa 5 iteratii este:", prob_simbol_2(p, n=5))
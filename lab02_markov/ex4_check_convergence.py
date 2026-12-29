import numpy as np


def verifica_convergenta(T: np.ndarray, N: int, K: int, eps: float = 1e-3) -> bool:
    # 1. Construim vectorul initial P0 = [1/K, 1/K, ..., 1/K]
    P0 = np.full(K, 1.0 / K)

    # 2. Calculam P(N-1) si P(N)
    P_prev = P0 @ np.linalg.matrix_power(T, N - 1)
    P_curr = P_prev @ T

    # 3. Verificam daca toate elementele din |P(N) - P(N-1)| sunt < 0.001
    diferenta = np.abs(P_curr - P_prev)
    return bool(np.all(diferenta < eps))


if __name__ == "__main__":
    # Citim N si K de pe prima linie
    N, K = map(int, input("Introdu N si K: ").split())

    # Citim cele K linii ale matricei T
    linii = []
    print(f"Introdu cele {K} linii ale matricei T:")
    for _ in range(K):
        linie = list(map(float, input().split()))
        linii.append(linie)

    T = np.array(linii)

    rezultat = verifica_convergenta(T, N, K)
    print(rezultat)
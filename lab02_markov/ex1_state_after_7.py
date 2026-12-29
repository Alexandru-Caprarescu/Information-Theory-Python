import numpy as np

def compute_nth_state(P_start: np.ndarray, T: np.ndarray, n: int) -> np.ndarray:
    T_putere_n = np.linalg.matrix_power(T, n)
    return P_start @ T_putere_n

T = np.array([
    [0.25, 0.5, 0.25],
    [0.5, 0.25, 0.25],
    [0.25, 0.25, 0.5]
])

P0 = np.array(list(map(float, input("Introdu P0 (3 nr separate printr-un spatiu):").split())))

rezultat = compute_nth_state(P0, T, 7)
print("Vectorul de prob dupa 7 iteratii este:", rezultat)

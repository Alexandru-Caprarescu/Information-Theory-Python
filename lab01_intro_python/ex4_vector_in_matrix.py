import numpy as np


def vector_in_matrice(matrice: np.ndarray, vector: np.ndarray) -> bool:
    # Parcurgem matricea linie cu linie
    for linie in matrice:
        # Comparam linia curenta cu vectorul cautat
        if np.array_equal(linie, vector):
            return True

    # Daca am trecut prin toate liniile si nu am gasit potrivire
    return False


if __name__ == "__main__":
    mat = np.array([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ])

    v1 = np.array([4, 5, 6])
    v2 = np.array([1, 5, 9])

    print("v1 in matrice:", vector_in_matrice(mat, v1))  # -> True
    print("v2 in matrice:", vector_in_matrice(mat, v2))  # -> False
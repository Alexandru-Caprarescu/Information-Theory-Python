import numpy as np


def normalizeaza(vector: np.ndarray) -> np.ndarray:
    # 1. Calculam media si abaterea standard
    medie = np.mean(vector)
    deviatie = np.std(vector)

    # 2. Cazul limita: daca toate elementele sunt egale, deviatia e 0
    if deviatie == 0:
        return np.zeros_like(vector, dtype=float)

    # 3. Aplicam formula (element cu element, automat in NumPy)
    vector_normalizat = (vector - medie) / deviatie
    return vector_normalizat


if __name__ == "__main__":
    v = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    rezultat = normalizeaza(v)

    print("Vector initial:", v)
    print("Vector normalizat:", rezultat)
    print("Media noua:", np.mean(rezultat))      # -> 0.0
    print("Dispersia noua:", np.var(rezultat))   # -> 1.0
import numpy as np

def istoric_stare_3 (P0: np.ndarray, T: np.ndarray, nr_iteratii: int = 8):
    istoric = []
    P_curent = P0

    for i in range (nr_iteratii):
        P_curent = P_curent @ T
        istoric.append(float(P_curent[2]))

    return istoric

T = np.array([
    [0.01, 0.98, 0.01],
    [0.98, 0.01, 0.01],
    [0.01, 0.01, 0.98]
])
P0 = np.array(input("Introdu P0: ").split(), dtype = float)
rezultat= istoric_stare_3(P0, T, nr_iteratii=8)
print("Lista cu probabilitatile corespunzatoare starii 3 este: ")
for prob in rezultat:
    print(prob)
from typing import List, Union
import numpy as np


def p2(lp: List[float]) -> Union[List[float], str]:
    rezultate = []

    for p in lp:
        # 1. Verificam validitatea fiecarui p
        if p < 0 or p > 1:
            return "Date de intrare invalide!"

        # 2. Calculam capacitatea CTS (conventia 0 * log2(0) = 0)
        if p == 0:
            c = np.log2(3)
        elif p == 1:
            c = np.log2(3) - 1
        else:
            c = np.log2(3) + (1 - p) * np.log2(1 - p) + p * np.log2(p / 2)

        rezultate.append(float(c))

    return rezultate


if __name__ == "__main__":
    # Exemplu de test cu valorile din tabelul de la Aplicatia 3
    valori_p = list(map(float, input("Introdu valorile lui p separate prin spatiu: ").split()))
    print("Capacitatile CTS:", p2(valori_p))
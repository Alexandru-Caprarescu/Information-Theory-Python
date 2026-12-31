from typing import Union
import numpy as np


def p1(a: str, p: float) -> Union[float, str]:
    # 1. Verificam daca p este o probabilitate valida
    if p < 0 or p > 1:
        return "Date de intrare invalide!"

    # 2. Calculam capacitatea in functie de tipul canalului
    if a == "CBS":
        # Conventia 0 * log2(0) = 0 => la p=0 sau p=1, h2(p) = 0, deci C = 1.0
        if p == 0 or p == 1:
            return 1.0
        return float(1 + p * np.log2(p) + (1 - p) * np.log2(1 - p))

    elif a == "CBA":
        return float(1 - p)

    else:
        return "Date de intrare invalide!"


if __name__ == "__main__":
    tip = input("Introdu tipul canalului (CBS/CBA): ")
    p = float(input("Introdu probabilitatea p (intre 0 si 1): "))
    print("Rezultat:", p1(tip, p))
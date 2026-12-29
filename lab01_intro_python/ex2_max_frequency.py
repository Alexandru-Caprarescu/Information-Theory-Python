def gaseste_maxim_aparitii(lista: list) -> tuple:
    frecventa = {}
    for numar in lista:
        frecventa[numar] = frecventa.get(numar, 0) + 1

    max_aparitii = max(frecventa.values())

    candidati = []
    for numar, ap in frecventa.items():
        if ap == max_aparitii:
            candidati.append(numar)

    return (min(candidati), max_aparitii)


if __name__ == "__main__":
    exemplu = [1, 4, 3, 2, 1, 4]
    print(gaseste_maxim_aparitii(exemplu))  # -> (1, 2)
def numara_caractere(text: str) -> dict:
    frecventa = {}
    for caracter in text:
        frecventa[caracter] = frecventa.get(caracter, 0)  + 1
    return frecventa

if __name__ == "__main__":
    text = "teoria transmisiunii informatiei"
    print(numara_caractere(text))
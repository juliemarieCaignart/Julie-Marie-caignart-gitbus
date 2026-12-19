def demander_nb_notes() -> int:
    return int(input("Combien de notes saisir ? "))

def saisir_notes(nb: int) -> list[float]:
    return [float(input(f"Note {i} : ")) for i in range(1, nb + 1)]

def calculer_moyenne(notes: list[float]) -> float:
    return sum(notes) / len(notes) if notes else 0.0

def mention(moy: float) -> str:
    if moy >= 16:
        return "Très bien"
    if moy >= 14:
        return "Bien"
    if moy >= 12:
        return "Assez bien"
    if moy >= 10:
        return "Admis"
    return "Ajourné"

if __name__ == "__main__":
    nb = demander_nb_notes()
    notes = saisir_notes(nb)
    moy = calculer_moyenne(notes)
    print(f"Moyenne : {moy:.2f} — {mention(moy)}")

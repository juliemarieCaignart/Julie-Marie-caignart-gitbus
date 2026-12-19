def demander_nb_notes() -> int:
    return int(input("Combien de notes saisir ? "))

def saisir_notes(nb: int) -> list[float]:
    return [float(input(f"Note {i} : ")) for i in range(1, nb + 1)]

def calculer_moyenne(notes: list[float]) -> float:
    return sum(notes) / len(notes) if notes else 0.0

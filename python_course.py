class Studente:
    def __init__(self, nome, cognome, eta, nmatricola):
        self.nome = nome
        self.cognome = cognome
        self.eta = eta
        self.nmatricola = nmatricola
        self.voti = []

    def presentati(self):
        return f"Ciao, mi chiamo {self.nome} {self.cognome}, ho {self.eta} anni e il mio numero di matricola è {self.nmatricola}."

    def aggiungi_voto(self, voto):
        self.voti.append(voto)
        print(f"-> Voto {voto} aggiunto a {self.nome}.")

    def calcola_media(self):
        if len(self.voti) == 0:
            return 0
        return sum(self.voti) / len(self.voti)

    def studia(self, ore):
        print(f"-> {self.nome} ha studiato per {ore} ore.")

# --- Esecuzione del Programma ---
studente1 = Studente("Gabriele", "Grassi", 24, "20115738")
studente2 = Studente("Alessandra", "Esposito", 24, "20073348")

# --- Studente1 ---
print(studente1.presentati())
studente1.aggiungi_voto(29)
studente1.aggiungi_voto(30)
print(f"Media di {studente1.nome}: {studente1.calcola_media()}")
studente1.studia(5)
print("-" * 30)

# --- Studente2 ---
print(studente2.presentati())
studente2.aggiungi_voto(25)
studente2.aggiungi_voto(30)
print(f"Media di {studente2.nome}: {studente2.calcola_media()}")
studente2.studia(3)
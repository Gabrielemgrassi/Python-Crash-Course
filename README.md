**Gestione Studenti - Progetto Python**  
Questo progetto implementa una classe *Studente* in Python, progettata per gestire in modo autonomo le informazioni personali e il percorso accademico di diversi studenti.

**Descrizione**  
L'obiettivo di questo script è dimostrare i concetti fondamentali della Programmazione Orientata agli Oggetti (OOP). Attraverso l'uso del metodo __init__, ogni istanza di Studente viene inizializzata con attributi specifici: nome, cognome, età e numero di matricola. La gestione dei voti è resa dinamica dall'attributo self.voti = [].

**Metodi di Azione**  
Il comportamento di ogni oggetto è definito dai seguenti metodi:

-**presentati(self)**: utilizza le *f-string* per restituire una stringa formattata con i dati personali salvati in *self*;

-**aggiungi_voto(self, voto)**: modifica lo stato dell'oggetto aggiungendo un nuovo voto alla lista *self.voti*;

-**calcola_media(self)**: esegue un controllo logico (if) per verificare la presenza di voti, evitando errori di divisione per zero e calcolando la media aritmetica;

-**studia(self, ore)**: accetta un parametro esterno per descrivere l'attività di studio svolta dallo studente.

**Esecuzione e Test**  
La parte finale dello script simula l'utilizzo pratico della classe: vengono create due istanze, *studente1* e *studente2*, richiamando i relativi metodi per verificare il corretto funzionamento del programma e la gestione indipendente dei dati per ogni studente.

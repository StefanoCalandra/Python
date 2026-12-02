"""Esercizi Python dell’astronave Andromeda."""

import math
from abc import ABC, abstractmethod


def esercizio01():
    """Navigazione su una mappa 2D."""
    # Simulazione della navigazione spaziale dell'astronave Andromeda su una mappa bidimensionale


    class Astronave:
         # Inizializza la posizione dell'astronave nel piano cartesiano (x, y)
        def __init__(self, x, y):
            self.x = x
            self.y = y

        # Stampa la posizione attuale dell'astronave
        def stampa_posizione(self):
            print(f"Posizione attuale: ({self.x}, {self.y})")

        # Sposta l'astronave verso nuove coordinate (dest_x, dest_y)
        def muovi_a(self, dest_x, dest_y):
            self.x = dest_x
            self.y = dest_y
            print(f"Nuove coordinate: ({self.x}, {self.y})")

        # Calcola la distanza euclidea tra la posizione attuale e una posizione di destinazione
        def distanza_da(self, dest_x, dest_y):
            return math.sqrt((dest_x - self.x)**2 + (dest_y - self.y)**2)

    # Creazione dell'istanza dell'astronave chiamata Epsilon, inizialmente alla posizione (0, 0)
    Epsilon = Astronave(0, 0)
    # Visualizza la posizione iniziale dell'astronave
    Epsilon.stampa_posizione()
    # Sposta l'astronave alla posizione (5, 5)
    Epsilon.muovi_a(5, 5)
    # Calcola la distanza dalla nuova posizione all'origine (0, 0)
    distanza = Epsilon.distanza_da(0, 0)
    # Mostra la distanza calcolata
    print(f"L'astronave è a {distanza} unità dall'origine.")


def esercizio02():
    """Raccolta di risorse."""
    # Simulazione del rifornimento di risorse tra pianeti tramite l'astronave Andromeda

    class Pianeta:
        # Inizializza un pianeta con un nome e un dizionario di risorse disponibili
        def __init__(self, nome, risorse):
            self.nome = nome
            self.risorse = risorse

    class Astronave:
        # Inizializza l'astronave con una capacità di carico massima. All'inizio non ha carico né risorse raccolte.
        def __init__(self, capacita_carico):
            self.capacita_carico = capacita_carico
            self.carico_attuale = 0
            self.risorse_raccolte = {}

        @staticmethod
        # Restituisce un messaggio standard di esplorazione per un dato pianeta
        def messaggio_esplorazione(nome_pianeta):
            return f"Esplorando il pianeta {nome_pianeta}..."

        @classmethod
        # Crea un'istanza dell'astronave con una capacità di carico predefinita (150)
        def astronave_standard(cls):
            return cls(capacita_carico=150)

        # Restituisce la quantità di carico ancora disponibile
        def capacita_rimanente(self):
            return self.capacita_carico - self.carico_attuale

        # Verifica se una certa massa può essere caricata senza superare la capacità massima
        def _puo_caricare(self, massa):
            return self.carico_attuale + massa <= self.capacita_carico

        # Esplora un pianeta e raccoglie risorse compatibilmente con la capacità di carico
        def esplora(self, pianeta):
            print(Astronave.messaggio_esplorazione(pianeta.nome))

            for risorsa, massa in pianeta.risorse.items():
                if self._puo_caricare(massa):
                    self.carico_attuale += massa
                    self.risorse_raccolte[risorsa] = self.risorse_raccolte.get(risorsa, 0) + massa
                    print(f"Raccolta la risorsa {risorsa} con massa {massa}!")
                else:
                    print(f"Impossibile raccogliere ulteriormente {risorsa} a causa della capacità di carico!")

    # Definizione dei pianeti con le rispettive risorse disponibili
    terra = Pianeta("Terra", {'ferro': 50, 'oro': 25})
    marte = Pianeta("Marte", {'ferro': 30, 'argento': 40})
    venere = Pianeta("Venere", {'platino': 90, 'oro': 120})

    # Creazione dell'astronave con capacità di carico standard
    voyager = Astronave.astronave_standard()

    # Esplorazione dei pianeti da parte dell'astronave
    voyager.esplora(terra)
    voyager.esplora(marte)
    voyager.esplora(venere)

    # Stampa delle risorse raccolte durante le esplorazioni
    print("\nRisorse raccolte dall'astronave:")
    for risorsa, massa in voyager.risorse_raccolte.items():
        print(f"{risorsa}: {massa}")


def esercizio03():
    """Computer centrale (Singleton)."""
    # Implementazione del computer centrale dei motori dell'astronave Andromeda (pattern Singleton)

    class ComputerCentrale:
        _instanza = None    # Variabile di classe per memorizzare l'istanza Singleton

        # Crea una nuova istanza solo se non esiste già
        def __new__(cls):
            if cls._instanza is None:
                cls._instanza = super().__new__(cls)
                cls._instanza.stato = "In Attesa"   # Stato iniziale dell'astronave
                cls._instanza.motori = "Spenti"     # Stato iniziale dei motori
            return cls._instanza

        # Restituisce una stringa che descrive lo stato corrente dell'astronave
        def statoAstronave(self):
            return f"Stato Andromeda: {self.stato}, Motori: {self.motori}"

        # Attiva i motori e imposta lo stato dell'astronave in movimento
        def avviaMotori(self):
            self.motori = "Accessi"
            self.stato = "In Movimento"

        # Spegne i motori e imposta lo stato dell'astronave in attesa
        def spegniMotori(self):
            self.motori = "Spenti"
            self.stato = "In Attesa"

    # Verifica che entrambe le variabili puntino alla stessa istanza (Singleton)
    computer1 = ComputerCentrale()
    computer2 = ComputerCentrale()
    print(computer1 == computer2)

    # Stato iniziale dell'astronave
    print(computer1.statoAstronave())
    # Avvio dei motori tramite la prima istanza
    computer1.avviaMotori()
    # Lo stato cambia anche per la seconda istanza (essendo la stessa)
    print(computer2.statoAstronave())
    # Spegnimento dei motori tramite la seconda istanza
    computer2.spegniMotori()
    # Lo stato riflette la modifica anche nella prima istanza
    print(computer1.statoAstronave())


def esercizio04():
    """Lista collegata di pianeti."""
    # Implementazione di una lista collegata (Linked List) che rappresenta la sequenza di pianeti da visitare dalla navicella Andromeda.

    class Pianeta:
         # Ogni oggetto Pianeta rappresenta un nodo nella lista collegata, contenente il nome del pianeta e un riferimento al pianeta successivo.
        def __init__(self, nome):
            self.nome = nome                # Nome del pianeta
            self.successivo = None          # Riferimento al pianeta successivo (inizialmente nessuno)

    class LinkedListPianeti:
        # Questa classe gestisce la lista collegata dei pianeti.
        def __init__(self):
            self.testa = None               # Riferimento al primo pianeta della lista (inizialmente vuota)

        # Aggiunge un nuovo pianeta alla fine della lista
        def aggiungi_pianeta(self, nome_pianeta):
            nuovo_pianeta = Pianeta(nome_pianeta)
            # Se la lista è vuota, il nuovo pianeta diventa la testa
            if self.testa is None:
                self.testa = nuovo_pianeta
                return
            # Altrimenti, percorre la lista fino all'ultimo nodo e aggiunge lì il nuovo pianeta
            ultimo_pianeta = self.testa
            while ultimo_pianeta.successivo:
                ultimo_pianeta = ultimo_pianeta.successivo
            ultimo_pianeta.successivo = nuovo_pianeta

        # Visualizza tutti i pianeti nella lista, nell'ordine di visita
        def visualizza_pianeti(self):
            pianeta_corrente = self.testa
            while pianeta_corrente:
                print(pianeta_corrente.nome, end = " -> ")
                pianeta_corrente = pianeta_corrente.successivo
            print("Fine Lista")     # Indica la fine della sequenza dei pianeti

    # Esempio d’uso della lista dei pianeti
    lista_pianeti = LinkedListPianeti()
    lista_pianeti.aggiungi_pianeta("Nettuno")
    lista_pianeti.aggiungi_pianeta("Urano")
    lista_pianeti.aggiungi_pianeta("Saturno")
    lista_pianeti.aggiungi_pianeta("Giove")
    lista_pianeti.visualizza_pianeti()


def esercizio05():
    """Stack delle comunicazioni."""
    # Definizione di una comunicazione ricevuta dall'astronave Andromeda da un pianeta (utilizzata nello stack)

    class Comunicazione:
        # Inizializza una comunicazione con mittente e messaggio
        def __init__(self, mittente, messaggio):
            self.mittente = mittente
            self.messaggio = messaggio

        # Rappresentazione testuale della comunicazione
        def __str__(self):
            return f"Da {self.mittente} -> {self.messaggio}"

    # Stack per gestire le comunicazioni ricevute (ultimo messaggio inserito è il primo a essere letto)
    class StackComunicazioni:
        # Inizializza lo stack con una capacità massima (default: 10)
        def __init__(self, capacita=10):
            self.comunicazioni = []
            self.capacita = capacita

        # Inserisce una nuova comunicazione in cima allo stack
        def push(self, comunicazione):
            if self.size() < self.capacita:
                self.comunicazioni.append(comunicazione)
                print(f"\nAggiunto messaggio: {comunicazione}")
            else:
                print("\nErrore: capacità massima raggiunta!")

        # Rimuove e restituisce la comunicazione più recente (in cima allo stack)
        def pop(self):
            if not self.is_empty():
                return self.comunicazioni.pop()
            else:
                print("\nErrore: lo stack è vuoto!")
                return None

        # Restituisce la comunicazione più recente senza rimuoverla
        def peek(self):
            if not self.is_empty():
                return self.comunicazioni[-1]
            else:
                return None

        # Verifica se lo stack è vuoto
        def is_empty(self):
            return self.size() == 0

        # Restituisce il numero di comunicazioni presenti nello stack
        def size(self):
            return len(self.comunicazioni)

    # --- Simulazione ---

    # Crea uno stack di comunicazioni con capacità massima di 3 messaggi
    stack_comunicazioni = StackComunicazioni(3)

    # Crea alcune comunicazioni da diversi pianeti
    com1 = Comunicazione("Pianeta A", "Saluti all'equipaggio di Andromeda!")
    com2 = Comunicazione("Pianeta B", "Richiesta di assistenza urgente.")
    com3 = Comunicazione("Pianeta C", "Invio risorse e beni.")
    com4 = Comunicazione("Pianeta D", "Festa galattica prevista per domani!")

    # Inserisce le prime tre comunicazioni nello stack
    stack_comunicazioni.push(com1)
    stack_comunicazioni.push(com2)
    stack_comunicazioni.push(com3)

    # Tenta di inserire una quarta comunicazione oltre la capacità massima
    stack_comunicazioni.push(com4)

    # Mostra l'ultima comunicazione ricevuta (senza rimuoverla)
    ultima_comunicazione = stack_comunicazioni.peek()
    if ultima_comunicazione:
        print(f"\nUltima Comunicazione ricevuta: {ultima_comunicazione}")

    # Rimuove la comunicazione più recente dallo stack
    comunicazione_rimossa = stack_comunicazioni.pop()
    if ultima_comunicazione:
        print(f"\nRimossa Ultima Comunicazione ricevuta: {ultima_comunicazione}")

    # Mostra la nuova comunicazione in cima allo stack dopo la rimozione
    ultima_comunicazione = stack_comunicazioni.peek()
    if ultima_comunicazione:
        print(f"\nUltima Comunicazione ricevuta: {ultima_comunicazione}")

    # Rimuove tutte le comunicazioni rimanenti dallo stack
    stack_comunicazioni.pop()
    stack_comunicazioni.pop()
    stack_comunicazioni.pop()   # Questo genererà un errore perché lo stack sarà vuoto


def esercizio06():
    """Sistema d'allarme (Observer)."""
    # Sistema d'allarme dell'astronave Andromeda


    # Interfaccia astratta per tutti gli osservatori (es. reparti dell'astronave)
    class Observer(ABC):
        # Metodo astratto che definisce il comportamento di aggiornamento quando lo stato dell'allarme cambia
        @abstractmethod
        def aggiorna(self, status: bool):
            pass

    # Interfaccia astratta per il soggetto osservato (sistema d'allarme)
    class Subject(ABC):
        # Lista degli osservatori registrati
        def __init__(self):
            self._observers = []

        # Registra un nuovo osservatore al sistema
        def aggiungi_observer(self, observer: Observer):
            self._observers.append(observer)

        # Rimuove un osservatore registrato dal sistema
        def rimuovi_observer(self, observer: Observer):
            self._observers.remove(observer)

        # Notifica tutti gli osservatori registrati del cambiamento di stato
        def notifica_observers(self, status: bool):
            for observer in self._observers:
                observer.aggiorna(status)

    # Implementazione concreta del soggetto: il sistema di allarme generale
    class SistemiDiAllarme(Subject):
        # Stato iniziale dell'allarme (disattivato)
        def __init__(self):
            super().__init__()
            self._is_active = False

        # Attiva l'allarme e notifica tutti gli osservatori
        def attiva_allarme(self):
            self._is_active = True
            self.notifica_observers(self._is_active)

        # Disattiva l'allarme e notifica tutti gli osservatori
        def disattiva_allarme(self):
            self._is_active = False
            self.notifica_observers(self._is_active)

    # Implementazione concreta di un osservatore: il ponte di comando
    class PonteComando(Observer):
        def aggiorna(self, status: bool):
            if status == True:
                print("Ponte di Comando: Blocca tutte le porte")
            else:
                print("Ponte di Comando: Sblocca tutte le porte")

    # Implementazione concreta di un osservatore: la sala motori
    class SalaMotori(Observer):
        def aggiorna(self, status: bool):
            if status == True:
                print("Sala Motori: Preparazione manovra evasiva")
            else:
                print("Sala Motori: Riprendere normale operatività")

    # Implementazione concreta di un osservatore: le cabine dell'equipaggio
    class CabineEquipaggio(Observer):
        def aggiorna(self, status: bool):
            if status == True:
                print("Cabine Equipaggio: Mettersi in sicurezza")
            else:
                print("Cabine Equipaggio: Tornare alla normalità")

    # Creazione del soggetto (allarme) e degli osservatori
    allarme = SistemiDiAllarme()
    comando = PonteComando()
    motori = SalaMotori()
    cabine = CabineEquipaggio()

    # Registrazione degli osservatori
    allarme.aggiungi_observer(comando)
    allarme.aggiungi_observer(motori)
    allarme.aggiungi_observer(cabine)

    # Simulazione di attivazione dell’allarme
    print("\nALLARME!!! ")
    allarme.attiva_allarme()

    # Simulazione di disattivazione dell’allarme
    print("\nFine Emergenza ")
    allarme.disattiva_allarme()

    # Rimozione di un osservatore (sala motori) e nuova simulazion
    allarme.rimuovi_observer(motori)
    print("\nSimulzione secondo allarme:")
    allarme.attiva_allarme()
    print("\nFine secondo allarme:")
    allarme.disattiva_allarme()


def esercizio07():
    """Mappa stellare bidirezionale."""
    # Mappa spaziale dell'astronave Andromeda rappresentata con liste di adiacenza (grafo non orientato)

    class CorpoCeleste:
        # Inizializza un corpo celeste con un nome e un dizionario di corpi collegati con la distanza
        def __init__(self, nome):
            self.nome = nome
            self.adiacenti = {} # {CorpoCeleste: distanza}

        # Crea un collegamento tra questo corpo e un altro, specificando la distanza
        def aggiungi_collegamento(self, altro_corpo, distanza):
            self.adiacenti[altro_corpo] = distanza

        # Rimuove il collegamento da questo corpo verso un altro, se esistente
        def rimuovi_collegamento(self, altro_corpo):
            if altro_corpo in self.adiacenti:
                del self.adiacenti[altro_corpo]

        # Rappresentazione testuale del corpo celeste e dei suoi collegamenti
        def __str__(self):
            adiacenze = ", ".join([f"{corpo.nome} (distanza: {distanza} Anni Luce)" for corpo, distanza in self.adiacenti.items()])
            return f"{self.nome} -> {adiacenze}"

    class MappaStellare:
        def __init__(self):
            self.corpi_celesti = {} # Mappa dei nomi ai rispettivi oggetti CorpoCeleste

        # Aggiunge un nuovo corpo alla mappa e lo restituisce
        def aggiungi_corpo_celeste(self, nome):
            corpo = CorpoCeleste(nome)
            self.corpi_celesti[nome] = corpo
            return corpo

        # Rimuove un corpo dalla mappa, eliminando anche tutti i collegamenti verso di esso
        def rimuovi_corpo_celeste(self, nome):
            if nome in self.corpi_celesti:
                # Rimuove questo corpo da tutti gli adiacenti degli altri
                for corpo in self.corpi_celesti.values():
                    corpo.rimuovi_collegamento(self.corpi_celesti[nome])
                del self.corpi_celesti[nome]

        # Crea un collegamento bidirezionale tra due corpi celesti
        def aggiungi_percorso(self, nome_a, nome_b, distanza):
            if nome_a in self.corpi_celesti and nome_b in self.corpi_celesti:
                self.corpi_celesti[nome_a].aggiungi_collegamento(self.corpi_celesti[nome_b], distanza)
                self.corpi_celesti[nome_b].aggiungi_collegamento(self.corpi_celesti[nome_a], distanza)

        # Rappresentazione testuale dell'intera mappa stellare
        def __str__(self):
            return "\n".join(str(corpo) for corpo in self.corpi_celesti.values())

    nomi_pianeti = ["Zyther", "Quaxon", "Woburn", "Vulcan", "Talos", "Sirius", "Remulak", "Orion"]

    mappa = MappaStellare()

    # Aggiunge tutti i pianeti alla mappa
    for nome in nomi_pianeti:
        mappa.aggiungi_corpo_celeste(nome)

    # Aggiunge collegamenti bidirezionali tra i pianeti con relative distanze
    mappa.aggiungi_percorso("Zyther", "Quaxon", 2.5)
    mappa.aggiungi_percorso("Quaxon", "Woburn", 3.1)
    mappa.aggiungi_percorso("Woburn", "Vulcan", 1.2)
    mappa.aggiungi_percorso("Vulcan", "Talos", 4.8)
    mappa.aggiungi_percorso("Talos", "Sirius", 2.6)
    mappa.aggiungi_percorso("Sirius", "Remulak", 5.0)
    mappa.aggiungi_percorso("Remulak", "Orion", 3.3)
    mappa.aggiungi_percorso("Orion", "Nebulon", 1.9)

    # Stampa la mappa completa
    print(mappa)

    # Rimuove il pianeta 'Quaxon' dalla mappa (inclusi tutti i suoi collegamenti)
    mappa.rimuovi_corpo_celeste("Quaxon")
    print("Rimosso il pianeta Quaxon")
    print(mappa)


def esercizio07_2():
    """Mappa stellare unidirezionale."""
    # Mappa spaziale dell'astronave Andromeda rappresentata con liste di adiacenza

    class CorpoCeleste:
        # Inizializza un corpo celeste con un nome e una lista di collegamenti adiacenti (dizionari)
        def __init__(self, nome):
            self.nome = nome
            self.adiacenti = {}  # Dizionario dei collegamenti: {nome_altro_corpo: distanza}

        # Aggiunge un collegamento tra questo corpo celeste e un altro
        def aggiungi_collegamento(self, nome_destinazione, distanza):
            self.adiacenti[nome_destinazione] = distanza

        # Rimuove un collegamento verso un altro corpo celeste, se esiste
        def rimuovi_collegamento(self, nome_destinazione):
            if nome_destinazione in self.adiacenti:
                del self.adiacenti[nome_destinazione]

        # Restituisce una stringa che descrive i collegamenti del corpo celeste
        def __str__(self):
            if not self.adiacenti:
                return f"{self.nome} non ha collegamenti."
            risultato = f"{self.nome} è collegato a:\n"
            for nome, distanza in self.adiacenti.items():
                risultato += f"  - {nome} (distanza: {distanza} Anni Luce)\n"
            return risultato.strip()


    class MappaStellare:
        def __init__(self):
            self.grafo = {}  # Dizionario dei corpi celesti nella mappa: {nome_corpo: CorpoCeleste}

        # Aggiunge un nuovo corpo celeste alla mappa, se non esiste già
        def aggiungi_corpo(self, nome):
            if nome not in self.grafo:
                self.grafo[nome] = CorpoCeleste(nome)

        # Rimuove un corpo celeste e tutti i collegamenti verso di esso da altri corpi
        def rimuovi_corpo(self, nome):
            if nome in self.grafo:
                # Elimina i riferimenti da altri corpi a questo
                for corpo in self.grafo.values():
                    corpo.rimuovi_collegamento(nome)
                del self.grafo[nome]

        # Modifica il nome di un corpo celeste, aggiornando anche tutti i collegamenti esistenti
        def modifica_corpo(self, vecchio_nome, nuovo_nome):
            if vecchio_nome in self.grafo and nuovo_nome not in self.grafo:
                corpo = self.grafo.pop(vecchio_nome)
                corpo.nome = nuovo_nome
                self.grafo[nuovo_nome] = corpo
                # Aggiorna tutti i collegamenti degli altri corpi che puntavano al vecchio nome
                for altro_corpo in self.grafo.values():
                    if vecchio_nome in altro_corpo.adiacenti:
                        distanza = altro_corpo.adiacenti.pop(vecchio_nome)
                        altro_corpo.adiacenti[nuovo_nome] = distanza

        # Aggiunge un percorso (collegamento) unidirezionale tra due corpi celesti, se esistono entrambi
        def aggiungi_percorso(self, origine, destinazione, distanza):
            if origine in self.grafo and destinazione in self.grafo:
                self.grafo[origine].aggiungi_collegamento(destinazione, distanza)

        # Rimuove un percorso (collegamento) unidirezionale da un corpo celeste a un altro
        def rimuovi_percorso(self, origine, destinazione):
            if origine in self.grafo:
                self.grafo[origine].rimuovi_collegamento(destinazione)

        # Stampa una rappresentazione testuale dell'intera mappa stellare
        def mostra_mappa(self):
            for corpo in self.grafo.values():
                print(corpo)
                print()


    # -------------------------
    # Esempio di utilizzo
    # -------------------------

    mappa = MappaStellare()

    # Aggiunge tre corpi celesti alla mappa
    mappa.aggiungi_corpo("Terra")
    mappa.aggiungi_corpo("Marte")
    mappa.aggiungi_corpo("Alpha Centauri")

    # Aggiunge collegamenti tra i corpi
    mappa.aggiungi_percorso("Terra", "Marte", 0.52)
    mappa.aggiungi_percorso("Terra", "Alpha Centauri", 4.37)
    mappa.aggiungi_percorso("Marte", "Alpha Centauri", 4.0)

    # Visualizza la mappa attuale
    mappa.mostra_mappa()

    # Rimuove il collegamento dalla Terra a Marte e mostra la mappa aggiornata
    mappa.rimuovi_percorso("Terra", "Marte")
    print("\nDopo la rimozione del percorso Terra -> Marte:\n")
    mappa.mostra_mappa()

    # Cambia il nome di 'Alpha Centauri' in 'ProximaCentauri' e mostra la mappa aggiornata
    mappa.modifica_corpo("Alpha Centauri", "Proxima Centauri")
    print("\nDopo la modifica del nome Alpha Centauri in Proxima Centauri:\n")
    mappa.mostra_mappa()


def esercizio08():
    """Stati del modulo scientifico."""
    #


    # Classe astratta che definisce l'interfaccia per gli stati del modulo
    class StatoModulo(ABC):
        @abstractmethod
        def handle_request(self, contesto):
            pass

    class StatoAnalisi(StatoModulo):
        def handle_request(self, contesto):
            print(f"[{contesto.nome} - è in stato di analisi dei dati.")

    class StatoRaccoltaDati(StatoModulo):
        def handle_request(self, contesto):
            print(f"[{contesto.nome} - è in stato di analisi dei dati.")

    class StatoStandby(StatoModulo):
        def handle_request(self, contesto):
            print(f"[{contesto.nome} - è in standby.")

    class StatoManutenzione(StatoModulo):
        def handle_request(self, contesto):
            print(f"[{contesto.nome} - è in manutenzione.")

    # Classe contestuale che cambia comportamento a seconda dello stato
    class ModuloScientifico:
        def __init__(self, nome):
            self.nome = nome
            self.stato = StatoStandby()

        # Metodo per cambiare lo stato del modulo
        def set_state(self, stato):
            self.stato = stato

        # Metodo che delega la gestione allo stato corrente
        def richiesta(self):
            self.stato.handle_request(self)

    # Creazione di tre moduli scientifici con nomi diversi
    modulo1 = ModuloScientifico("Nebula")
    modulo2 = ModuloScientifico("Galileo")
    modulo3 = ModuloScientifico("Celestia")

    # Impostazione degli stati iniziali per ogni modulo
    modulo1.set_state(StatoAnalisi())
    modulo2.set_state(StatoRaccoltaDati())
    modulo3.set_state(StatoManutenzione())

    # Simulazione del primo turno di richiesta
    print("*** Turno 1")
    modulo1.richiesta()
    modulo2.richiesta()
    modulo3.richiesta()

    # Cambio di stato per ogni modulo
    modulo1.set_state(StatoManutenzione())
    modulo2.set_state(StatoAnalisi())
    modulo3.set_state(StatoRaccoltaDati())

    # Simulazione del secondo turno di richiesta
    print("*** Turno 2")
    modulo1.richiesta()
    modulo2.richiesta()
    modulo3.richiesta()


def esercizio08_2():
    """Stati con transizioni automatiche."""
    # --- Stato (State Interface) ---
    class StatoModulo(ABC):
        @property
        def modulo(self):
            return self._modulo

        @modulo.setter
        def modulo(self, modulo):
            self._modulo = modulo

        @abstractmethod
        def handle(self):
            """Logica specifica di questo stato."""
            pass

        @abstractmethod
        def descrizione(self) -> str:
            """Nome testuale dello stato."""
            pass

    # --- Stati concreti ---
    class StatoRaccoltaDati(StatoModulo):
        def handle(self):
            print(f"[{self.modulo.nome} - Raccolta] Sta raccogliendo dati...")
            # logica custom, poi transizione
            self.modulo.set_stato(StatoAnalisi())

        def descrizione(self):
            return "Raccolta Dati"

    class StatoAnalisi(StatoModulo):
        def handle(self):
            print(f"[{self.modulo.nome} - Analisi] Sta analizzando i dati...")
            self.modulo.set_stato(StatoStandby())

        def descrizione(self):
            return "Analisi Dati"

    class StatoStandby(StatoModulo):
        def handle(self):
            print(f"[{self.modulo.nome} - Standby] In attesa di istruzioni.")
            # può restare o cambiare esternamente

        def descrizione(self):
            return "Standby"

    class StatoManutenzione(StatoModulo):
        def handle(self):
            print(f"[{self.modulo.nome} - Manutenzione] Esecuzione manutenzione...")
            self.modulo.set_stato(StatoStandby())

        def descrizione(self):
            return "Manutenzione"

    # --- Contesto (Context class) ---
    class ModuloScientifico:
        def __init__(self, nome: str, stato_iniziale: StatoModulo = None):
            self.nome = nome
            self._stato: StatoModulo = None
            self.set_stato(stato_iniziale or StatoStandby())

        def set_stato(self, nuovo_stato: StatoModulo):
            nuovo_stato.modulo = self
            print(f"⟳ [{self.nome}] Stato: {self._stato.descrizione() if self._stato else 'Nessuno'} → {nuovo_stato.descrizione()}")
            self._stato = nuovo_stato

        def richiesta_operativa(self):
            print(f"\n[{self.nome}] Esecuzione: {self._stato.descrizione()}")
            self._stato.handle()

    # --- Esempio di utilizzo ---
    mod = ModuloScientifico("ModGeo")
    mod.set_stato(StatoRaccoltaDati())
    mod.richiesta_operativa()  # Raccolta → Analisi
    mod.richiesta_operativa()  # Analisi → Standby
    mod.set_stato(StatoManutenzione())
    mod.richiesta_operativa()  # Manutenzione → Standby


def esercizio09():
    """Componenti dell'astronave (Composite)."""
    # Stati


    # Component: Classe astratta che rappresenta un componente generico dell'astronave.
    class ComponenteAstronave(ABC):
        def __init__(self, nome):
            self.nome = nome

        @abstractmethod
        def operazione(self):
            pass

        # Metodi opzionali per la gestione dei sotto-componenti (utilizzati solo nei compositi).
        def aggiungi(self, componente):
            pass
        def rimuovi(self, componente):
            pass
        def ottieniFiglio(self, index):
            pass

    # Leaf: Rappresenta un sistema semplice e indivisibile (foglia) della struttura composita.
    class Sistema(ComponenteAstronave):
        def operazione(self):
            print(f"Sistema {self.nome} in operazione.")

    # Composite: Contiene altri componenti (sistemi o altri moduli complessi).
    class ModuloComplesso(ComponenteAstronave):
        def __init__(self, nome):
            super().__init__(nome)
            self._componenti = []

        # Esegue un'operazione e la propaga ricorsivamente ai sotto-componenti.
        def operazione(self):
            print(f"Modulo Complesso {self.nome} in operazione:")
            for componente in self._componenti:
                componente.operazione()

        # Aggiunge un componente (foglia o composito).
        def aggiungi(self, componente):
            self._componenti.append(componente)

        # Rimuove un componente.
        def rimuovi(self, componente):
            self._componenti.remove(componente)

        # Ottiene un componente figlio in base all'indice.
        def ottieniFiglio(self, index):
            if index < 0 or index >= len(self._componenti):
                return None
            return self._componenti[index]

    # Creazione dei sistemi di base (foglie).
    sistema_navigazione = Sistema("Navigazione")
    sistema_difesa = Sistema("Difesa")
    sistema_ricerca = Sistema("Ricerca Scientifica")

    # Creazione del modulo di comando e aggiunta dei suoi sistemi.
    modulo_comando = ModuloComplesso("Modulo Comando")
    modulo_comando.aggiungi(sistema_navigazione)
    modulo_comando.aggiungi(sistema_difesa)

    # Creazione del modulo scientifico e aggiunta del sistema di ricerca.
    modulo_scienza = ModuloComplesso("Modulo Scienza")
    modulo_scienza.aggiungi(sistema_ricerca)

    # Creazione dell'astronave principale e aggiunta dei moduli principali.
    astronave_andromeda = ModuloComplesso("Astronave Andromeda")
    astronave_andromeda.aggiungi(modulo_comando)
    astronave_andromeda.aggiungi(modulo_scienza)

    # --- Esecuzione dell'operazione su tutta la struttura ---
    astronave_andromeda.operazione()


def esercizio10():
    """Creazione di moduli standard (Factory Method)."""
    # Factory Method Pattern


    # ModuloSpaziale funge da 'Product' nel Factory Method Pattern
    class ModuloSpaziale():
        def __init__(self, nome, tipo, funzione):
            self.nome = nome
            self.tipo = tipo
            self.funzione = funzione

    # Ogni sottoclasse è un 'ConcreteProduct' specializzato
    class ModuloEsplorazione(ModuloSpaziale):
        def __init__(self):
            super().__init__("Modulo Esplorazione", "Esplorazione", "Esplora nuovi settori spaziali")

    class ModuloDifesa(ModuloSpaziale):
        def __init__(self):
            super().__init__("Modulo Difesa", "Difesa", "Proteggere l'astronave da minaccie")

    class ModuloRicerca(ModuloSpaziale):
        def __init__(self):
            super().__init__("Modulo Ricerca", "Ricerca", "Condurre ricerche scientifiche")

    class ModuloSupportoVitale(ModuloSpaziale):
        def __init__(self):
            super().__init__("Modulo Supporto Vitale", "Supporto Vitale", "Fornire supporto vitale all'equipaggio")

    # Creazione definisce il metodo factory 'Creator' che dev'essere implementato
    class Creazione(ABC):
        @abstractmethod
        def crea_modulo(self, tipo_modulo):
            pass

    # FactoryModuliSpaziali implementa il metodo 'Concrete Creator' per costruire il modulo giusto
    class FactoryModuliSpaziali(Creazione):
        def crea_modulo(self, tipo_modulo):
            if tipo_modulo == "Esplorazione":
                return ModuloEsplorazione()
            if tipo_modulo == "Difesa":
                return ModuloDifesa()
            if tipo_modulo == "Ricerca":
                return ModuloRicerca()
            if tipo_modulo == "Supporto Vitale":
                return ModuloSupportoVitale()
            else:
                raise ValueError(f"Tipo modulo non valido: {tipo_modulo}")

    #Test
    factory = FactoryModuliSpaziali()

    # Moduli
    modulo_esplorazione = factory.crea_modulo("Esplorazione")
    print(f"Modulo creato: {modulo_esplorazione.nome}")
    modulo_difesa = factory.crea_modulo("Difesa")
    print(f"Modulo creato: {modulo_difesa.nome}")
    modulo_ricerca = factory.crea_modulo("Ricerca")
    print(f"Modulo creato: {modulo_ricerca.nome}")

    try:
        factory.crea_modulo("Non Valid")
    except ValueError as e:
        print(f"Errore: {e}")


def esercizio10_2():
    """Creazione di moduli personalizzati (Factory Method)."""
    # Factory Method Pattern


    # ModuloSpaziale funge da 'Product' nel Factory Method Pattern
    class ModuloSpaziale():
        def __init__(self, nome, tipo, funzione):
            self.nome = nome
            self.tipo = tipo
            self.funzione = funzione

        def __str__(self):
            return f"[{self.tipo}] {self.nome} → {self.funzione}"

    # Ogni sottoclasse è un 'ConcreteProduct' specializzato
    class ModuloEsplorazione(ModuloSpaziale):
        def __init__(self, nome, funzione):
            super().__init__(nome, "Esplorazione", funzione)

    class ModuloDifesa(ModuloSpaziale):
        def __init__(self, nome, funzione):
            super().__init__(nome, "Difesa", funzione)

    class ModuloRicerca(ModuloSpaziale):
        def __init__(self, nome, funzione):
            super().__init__(nome, "Ricerca", funzione)

    class ModuloSupportoVitale(ModuloSpaziale):
        def __init__(self, nome, funzione):
            super().__init__(nome, "Supporto Vitale", funzione)

    # Creazione definisce il metodo factory 'Creator' che dev'essere implementato
    class Creazione(ABC):
        @abstractmethod
        def crea_modulo(self, tipo_modulo: str, nome: str, funzione: str) -> ModuloSpaziale:
            pass

    # FactoryModuliSpaziali implementa il metodo 'Concrete Creator' per costruire il modulo giusto
    class FactoryModuliSpaziali(Creazione):
        def crea_modulo(self, tipo_modulo: str, nome: str, funzione: str) -> ModuloSpaziale:
            tipo = tipo_modulo.lower()
            if tipo == "esplorazione":
                return ModuloEsplorazione(nome, funzione)
            elif tipo == "difesa":
                return ModuloDifesa(nome, funzione)
            elif tipo == "ricerca":
                return ModuloRicerca(nome, funzione)
            elif tipo == "supporto":
                return ModuloSupportoVitale(nome, funzione)
            else:
                raise ValueError(f"Tipo modulo non supportato: {tipo_modulo}")

    # Istanza della factory
    factory = FactoryModuliSpaziali()

    # Creazione dei vari moduli tramite il Factory Method
    modulo1 = factory.crea_modulo("esplorazione", "Andromeda I", "Mappatura satellitare")
    modulo2 = factory.crea_modulo("difesa", "Guardian", "Sistema antimissile")
    modulo3 = factory.crea_modulo("ricerca", "Lab-X", "Analisi biologica")
    modulo4 = factory.crea_modulo("supporto", "Eden", "Controllo ambientale")

    # Output testuale dei moduli creati
    print(modulo1)
    print(modulo2)
    print(modulo3)
    print(modulo4)


ESERCIZI = {
    '01': ('Navigazione su una mappa 2D', esercizio01),
    '02': ('Raccolta di risorse', esercizio02),
    '03': ('Computer centrale (Singleton)', esercizio03),
    '04': ('Lista collegata di pianeti', esercizio04),
    '05': ('Stack delle comunicazioni', esercizio05),
    '06': ("Sistema d'allarme (Observer)", esercizio06),
    '07': ('Mappa stellare bidirezionale', esercizio07),
    '07-2': ('Mappa stellare unidirezionale', esercizio07_2),
    '08': ('Stati del modulo scientifico', esercizio08),
    '08-2': ('Stati con transizioni automatiche', esercizio08_2),
    '09': ("Componenti dell'astronave (Composite)", esercizio09),
    '10': ('Creazione di moduli standard (Factory Method)', esercizio10),
    '10-2': ('Creazione di moduli personalizzati (Factory Method)', esercizio10_2),
}


def main():
    print("Esercizi Python dell'astronave Andromeda")
    for numero, (titolo, _) in ESERCIZI.items():
        print(f"{numero:>4}  {titolo}")
    print("   0  Esci")

    while True:
        try:
            scelta = input("\nScegli un esercizio: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if scelta == "0":
            return

        scelta = scelta.zfill(2) if scelta.isdecimal() else scelta
        if scelta not in ESERCIZI:
            print("Scelta non valida. Inserisci un numero del menu.")
            continue

        titolo, esegui = ESERCIZI[scelta]
        print(f"\nEsercizio {scelta} — {titolo}")
        esegui()


if __name__ == "__main__":
    main()

import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_stazioni = []
        self._lista_tratte = []
        self._dizionario_stazioni = {}
        self._dizionario_tratte = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        if len(self._lista_stazioni) != 0:
            pass
        else:
            self._lista_stazioni = DAO.read_all_stazioni()
            for s in self._lista_stazioni:
                self._dizionario_stazioni[s.id] = s

        if len(self._lista_tratte) != 0:
            pass
        else:
            self._lista_tratte = DAO.read_all_tratte()
            for t in self._lista_tratte:
                self._dizionario_tratte[t.id] = t

        for t in self._lista_tratte:
            for s in self._lista_stazioni:
                if (s.id == t.id_stazione1 or s.id == t.id_stazione2) and t.anno <= year:
                    self.G.add_node(s)

        for t in self._lista_tratte:
            for nodo in self.G.nodes:
                if (nodo.id == t.id_stazione1 or nodo.id == t.id_stazione2) and t.anno <= year:
                    self.G.add_edge(self._dizionario_stazioni[t.id_stazione1], self._dizionario_stazioni[t.id_stazione2])


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return sorted(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        num_of_neighbors = 0
        for n in self.G.neighbors(node):
            num_of_neighbors += 1

        return num_of_neighbors

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        metodo1 = nx.dfs_tree(self.G, start)
        result1 = []
        for n in metodo1:
            if n != start and n not in result1:
                result1.append(n)

        visitati = set()  # insieme per tener traccia dei nodi già visitati
        metodo2 = []
        result2 = []

        def ricorsione(nodo):

            visitati.add(nodo)
            metodo2.append(nodo)
            for n in self.G.neighbors(nodo):
                if n not in visitati:
                    ricorsione(n)

        ricorsione(start)
        for n in metodo2:
            if n != start and n not in result2:
                result2.append(n)

        return result1
        #return result2

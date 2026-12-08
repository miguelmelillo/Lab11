from dataclasses import dataclass

@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: float
    binari: int
    attiva: int

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __hash__(self):
        return hash(self.id)

    def __lt__(self, other):
        return self.id < other.id
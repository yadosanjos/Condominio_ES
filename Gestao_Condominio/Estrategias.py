from abc import ABC, abstractmethod

class EstrategiaPeso(ABC): 
    @abstractmethod 
    def calcular(self, fracao_ideal: float) -> float: 
        pass

    @abstractmethod
    def descricao(self) -> str:
        pass


class PesoPorFracaoIdeal(EstrategiaPeso):
    def calcular(self, fracao_ideal: float) -> float:
        return float(fracao_ideal)

    def descricao(self) -> str:
        return "Peso proporcional à fração ideal"


class PesoPorUnidade(EstrategiaPeso):
    def calcular(self, fracao_ideal: float) -> float:
        return 1.0

    def descricao(self) -> str:
        return "Uma unidade, um voto"


class EstrategiaQuorum(ABC): 
    @abstractmethod 
    def medir(self, presentes: list, todas: list) -> float: 
        pass

    @abstractmethod
    def descricao(self) -> str:
        pass


class QuorumPorFracaoIdeal(EstrategiaQuorum):
    def medir(self, presentes: list, todas: list) -> float:
        total = sum(u['fracao_ideal'] if isinstance(u, dict) else u.fracao_ideal for u in todas)
        soma_pres = sum(u['fracao_ideal'] if isinstance(u, dict) else u.fracao_ideal for u in presentes)
        return (soma_pres / total) if total > 0 else 0.0

    def descricao(self) -> str:
        return "Quórum por fração ideal"


class QuorumPorUnidade(EstrategiaQuorum):
    def medir(self, presentes: list, todas: list) -> float:
        return (len(presentes) / len(todas)) if todas else 0.0

    def descricao(self) -> str:
        return "Quórum por número de unidades"
from abc import ABC, abstractmethod


class ProcesadorPago(ABC):
    @abstractmethod
    def pagar(self, monto: float) -> bool:
        pass
from django.db import transaction
from .models import Libro, Inventario, Orden
from .domain.impuestos import CalculadorImpuestos


class CompraRapidaService:
    def __init__(self, procesador_pago):
        self.procesador_pago = procesador_pago

    @transaction.atomic
    def procesar(self, libro_id: int) -> float:
        libro = Libro.objects.get(id=libro_id)
        inventario = Inventario.objects.get(libro=libro)

        if inventario.cantidad <= 0:
            raise ValueError("No hay existencias.")

        total = CalculadorImpuestos.obtener_total_con_iva(libro.precio)

        if not self.procesador_pago.pagar(total):
            raise ValueError("No se pudo procesar el pago.")

        inventario.cantidad -= 1
        inventario.save()

        Orden.objects.create(libro=libro, total=total)

        return total
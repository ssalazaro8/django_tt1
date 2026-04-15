from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.views import View

from .models import Libro
from .services import CompraRapidaService
from .infra.gateways import BancoNacionalProcesador
from .domain.impuestos import CalculadorImpuestos


class CompraRapidaView(View):
    template_name = "tienda_app/compra_rapida.html"

    def get(self, request, libro_id):
        libro = get_object_or_404(Libro, id=libro_id)
        total = CalculadorImpuestos.obtener_total_con_iva(libro.precio)

        return render(request, self.template_name, {
            "libro": libro,
            "total": total
        })

    def post(self, request, libro_id):
        servicio = CompraRapidaService(BancoNacionalProcesador())

        try:
            total = servicio.procesar(libro_id)
            return HttpResponse(f"Compra exitosa. Total pagado: ${total}")
        except ValueError as e:
            return HttpResponse(str(e), status=400)
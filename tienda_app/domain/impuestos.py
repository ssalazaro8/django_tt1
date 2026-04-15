class CalculadorImpuestos:
    IVA = 0.19

    @classmethod
    def obtener_total_con_iva(cls, precio_base: float) -> float:
        return round(float(precio_base) * (1 + cls.IVA), 2)
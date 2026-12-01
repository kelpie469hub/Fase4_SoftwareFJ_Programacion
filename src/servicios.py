from abc import ABC, abstractmethod
from math import isfinite
from excepciones import DatoInvalidoError, ServicioNoDisponibleError


class Servicio(ABC):
    """Clase abstracta de los servicios de Software FJ."""

    def __init__(self, id_servicio, nombre, costo_base):
        self._validar_numero(costo_base, "El costo base")

        if costo_base <= 0:
            raise DatoInvalidoError("El costo base debe ser mayor a cero.")

        self._id_servicio = id_servicio
        self._nombre = nombre
        self._costo_base = costo_base
        self._disponible = True

    @property
    def nombre(self):
        return self._nombre

    @property
    def costo_base(self):
        return self._costo_base

    @property
    def disponible(self):
        return self._disponible

    def cambiar_disponibilidad(self, disponible):
        if not isinstance(disponible, bool):
            raise DatoInvalidoError("La disponibilidad debe ser True o False.")

        self._disponible = disponible

    def verificar_disponibilidad(self):
        if not self._disponible:
            raise ServicioNoDisponibleError(
                f"El servicio '{self._nombre}' no está disponible."
            )

    @staticmethod
    def _validar_numero(valor, campo):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise DatoInvalidoError(f"{campo} debe ser numérico.")

        if isinstance(valor, float) and not isfinite(valor):
            raise DatoInvalidoError(f"{campo} debe ser finito.")

    def _validar_calculo(self, duracion_horas, impuesto, descuento):
        self.verificar_disponibilidad()
        self._validar_numero(duracion_horas, "La duración")
        self._validar_numero(impuesto, "El impuesto")
        self._validar_numero(descuento, "El descuento")

        if duracion_horas <= 0:
            raise DatoInvalidoError("La duración debe ser mayor a cero.")

        if impuesto < 0 or not 0 <= descuento <= 1:
            raise DatoInvalidoError("Impuesto o descuento inválido.")

    @abstractmethod
    def calcular_costo(self, duracion_horas, *args, **kwargs):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass


class ReservaSala(Servicio):

    def __init__(self, id_servicio, nombre, costo_base, capacidad_personas):
        super().__init__(id_servicio, nombre, costo_base)
        self._capacidad_personas = capacidad_personas

    @property
    def capacidad_personas(self):
        return self._capacidad_personas

    def calcular_costo(self, duracion_horas, impuesto=0.0, descuento=0.0):
        self._validar_calculo(duracion_horas, impuesto, descuento)

        subtotal = self._costo_base * duracion_horas
        total = subtotal * (1 + impuesto)
        return total * (1 - descuento)

    def describir_servicio(self):
        return f"Reserva de Sala '{self._nombre}' (Capacidad: {self.capacidad_personas} personas)."


class AlquilerEquipo(Servicio):

    def __init__(self, id_servicio, nombre, costo_base, tipo_equipo):
        super().__init__(id_servicio, nombre, costo_base)
        self._tipo_equipo = tipo_equipo

    @property
    def tipo_equipo(self):
        return self._tipo_equipo

    def calcular_costo(self, duracion_horas, impuesto=0.0, descuento=0.0):
        self._validar_calculo(duracion_horas, impuesto, descuento)

        # Recargo del 10% por mantenimiento.
        subtotal = self._costo_base * duracion_horas * 1.10
        total = subtotal * (1 + impuesto)
        return total * (1 - descuento)

    def describir_servicio(self):
        return f"Alquiler de Equipo '{self._nombre}' (Tipo: {self.tipo_equipo})."


class AsesoriaEspecializada(Servicio):

    def __init__(self, id_servicio, nombre, costo_base, area_especialidad):
        super().__init__(id_servicio, nombre, costo_base)
        self._area_especialidad = area_especialidad

    @property
    def area_especialidad(self):
        return self._area_especialidad

    def calcular_costo(self, duracion_horas, impuesto=0.0,
                       descuento=0.0, es_urgente=False):

        self._validar_calculo(duracion_horas, impuesto, descuento)

        subtotal = self._costo_base * duracion_horas

        # Recargo del 20% si la asesoría es urgente.
        if es_urgente:
            subtotal *= 1.20

        total = subtotal * (1 + impuesto)
        return total * (1 - descuento)

    def describir_servicio(self):
        return f"Asesoría Especializada '{self._nombre}' (Área: {self.area_especialidad})."

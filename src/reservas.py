from math import isfinite
from entidades import EntidadBase, Cliente
from servicios import Servicio
from excepciones import ReservaInvalidaError


class Reserva(EntidadBase):
    """Integra un cliente, un servicio, duración y estado."""

    def __init__(self, id_reserva, cliente, servicio, duracion_horas):
        super().__init__(id_reserva)

        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError(
                "El cliente proporcionado no es válido."
            )

        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError(
                "El servicio proporcionado no es válido."
            )

        if isinstance(duracion_horas, bool) or not isinstance(duracion_horas, (int, float)):
            raise ReservaInvalidaError(
                "La duración debe ser numérica."
            )

        if not isfinite(duracion_horas) or duracion_horas <= 0:
            raise ReservaInvalidaError(
                "La duración debe ser finita y mayor a cero."
            )

        self._cliente = cliente
        self._servicio = servicio
        self._duracion_horas = duracion_horas
        self._estado = "Pendiente"

    @property
    def cliente(self):
        return self._cliente

    @property
    def servicio(self):
        return self._servicio

    @property
    def duracion_horas(self):
        return self._duracion_horas

    @property
    def estado(self):
        return self._estado

    def confirmar(self):
        """Confirma una reserva si el servicio está disponible."""

        if self._estado != "Pendiente":
            raise ReservaInvalidaError(
                f"No se puede confirmar una reserva en estado '{self._estado}'."
            )

        self._servicio.verificar_disponibilidad()

        self._estado = "Confirmada"
        return f"Reserva {self._id_entidad} confirmada exitosamente."

    def cancelar(self):
        """Cancela una reserva que no ha sido procesada."""

        if self._estado in ("Cancelada", "Procesada"):
            raise ReservaInvalidaError(
                f"No se puede cancelar una reserva en estado '{self._estado}'."
            )

        self._estado = "Cancelada"
        return f"Reserva {self._id_entidad} cancelada."

    def procesar(self, impuesto=0.0, descuento=0.0):
        """Procesa una reserva confirmada y calcula su costo."""

        if self._estado != "Confirmada":
            raise ReservaInvalidaError(
                "Solo se pueden procesar reservas confirmadas."
            )

        costo_final = self._servicio.calcular_costo(
            self._duracion_horas, impuesto, descuento
        )

        self._estado = "Procesada"
        return costo_final

    def obtener_detalles(self):
        """Devuelve la información completa de la reserva."""

        return (
            f"Reserva [{self._id_entidad}] - Estado: {self._estado}\n"
            f"  -> {self._cliente.obtener_detalles()}\n"
            f"  -> Servicio: {self._servicio.describir_servicio()}\n"
            f"  -> Duración: {self._duracion_horas} horas"
        )
    def obtener_detalles(self):
        return (
            f"Reserva [{self._id_entidad}] - Estado: {self._estado}\n"
            f"  -> {self._cliente.obtener_detalles()}\n"
            f"  -> Servicio: {self._servicio.describir_servicio()}\n"
            f"  -> Duración: {self._duracion_horas} horas"
        )

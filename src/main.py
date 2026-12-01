# Archivo principal: Simulación del Sistema Integral Software FJ

from entidades import Cliente
from reservas import Reserva
from servicios import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from excepciones import (
    DatoInvalidoError,
    ReservaInvalidaError,
    ServicioNoDisponibleError,
    SoftwareFJError
)
from logger import registrar_evento, registrar_error


def ejecutar_operacion(numero, descripcion, accion, error_esperado=None):
    """Ejecuta una operación y registra su resultado."""

    print(f"\n--- Operación {numero}: {descripcion} ---")

    try:
        resultado = accion()

    except SoftwareFJError as e:
        registrar_error(f"Operación {numero}: {e}")

        if error_esperado and isinstance(e, error_esperado):
            print(f"[ERROR CONTROLADO] {e}")
        else:
            print(f"[FALLO] Excepción no esperada: {e}")

        if e.__cause__:
            print(f"Causa original: {e.__cause__}")
            registrar_error(f"Causa original: {e.__cause__}")

    except Exception as e:
        registrar_error(f"Operación {numero}: Error inesperado: {e}")
        print(f"[ERROR INESPERADO] {e}")

    else:
        if error_esperado:
            registrar_error(
                f"Operación {numero}: No se detectó el error esperado."
            )
            print("[FALLO] La operación debía generar una excepción.")
        else:
            registrar_evento(f"Operación {numero}: {descripcion}")
            print("[ÉXITO] Operación realizada correctamente.")

            if isinstance(resultado, str):
                print(resultado)

            return resultado

    finally:
        print(f"Operación {numero} finalizada.")


def crear_reserva_desde_entrada(id_reserva, cliente, servicio, entrada):
    """Convierte la duración y aplica encadenamiento de excepciones."""

    try:
        duracion = float(entrada)

    except (ValueError, TypeError) as e:
        raise ReservaInvalidaError(
            "La duración ingresada debe ser numérica."
        ) from e

    return Reserva(id_reserva, cliente, servicio, duracion)


def crear_servicios():
    """Crea los tres tipos de servicios del sistema."""

    sala = ReservaSala("S001", "Sala VIP", 50000, 10)
    equipo = AlquilerEquipo("S002", "Video Beam", 30000, "Proyector")
    asesoria = AsesoriaEspecializada(
        "S003", "Asesoría en Python", 80000, "Programación"
    )

    print(sala.describir_servicio())
    print(equipo.describir_servicio())
    print(asesoria.describir_servicio())

    # Demostración del polimorfismo y los recargos.
    print(f"Costo de sala: ${sala.calcular_costo(2):,.2f}")
    print(f"Costo de equipo: ${equipo.calcular_costo(2):,.2f}")
    print(
        f"Costo de asesoría urgente: "
        f"${asesoria.calcular_costo(2, es_urgente=True):,.2f}"
    )

    return sala, equipo, asesoria


def probar_disponibilidad(cliente, servicio):
    """Comprueba la disponibilidad mediante try/finally puro."""

    disponibilidad_original = servicio.disponible
    servicio.cambiar_disponibilidad(False)

    try:
        reserva = Reserva("R003", cliente, servicio, 2)
        reserva.confirmar()

    finally:
        servicio.cambiar_disponibilidad(disponibilidad_original)
        print("Disponibilidad original restaurada.")


def ejecutar_simulacion():

    print("=" * 60)
    print("INICIANDO SISTEMA INTEGRAL DE GESTIÓN - SOFTWARE FJ")
    print("=" * 60)

    # ---------------------------------------------------------
    # OPERACIÓN 1: Registro válido de cliente
    # ---------------------------------------------------------

    cliente1 = ejecutar_operacion(
        1,
        "Registro válido de cliente",
        lambda: Cliente(
            "C001", "Ana Gomez", "ana@correo.com", "3001234567"
        )
    )

    # ---------------------------------------------------------
    # OPERACIÓN 2: Teléfono con tipo de dato incorrecto
    # ---------------------------------------------------------

    ejecutar_operacion(
        2,
        "Registro de cliente con teléfono numérico",
        lambda: Cliente(
            "C002", "Carlos Perez", "carlos@correo.com", 3109876543
        ),
        DatoInvalidoError
    )

    # ---------------------------------------------------------
    # OPERACIÓN 3: Creación válida de servicios
    # ---------------------------------------------------------

    servicios = ejecutar_operacion(
        3,
        "Creación de tres servicios",
        crear_servicios
    )

    sala, equipo, asesoria = servicios or (None, None, None)

    # ---------------------------------------------------------
    # OPERACIÓN 4: Costo ingresado como texto
    # ---------------------------------------------------------

    ejecutar_operacion(
        4,
        "Creación de servicio con costo inválido",
        lambda: ReservaSala("S004", "Sala Fantasma", "gratis", 5),
        DatoInvalidoError
    )

    # ---------------------------------------------------------
    # OPERACIÓN 5: Creación y confirmación de reserva válida
    # ---------------------------------------------------------

    def confirmar_reserva():
        reserva = crear_reserva_desde_entrada(
            "R001", cliente1, sala, "3"
        )

        print(reserva.obtener_detalles())
        print(reserva.confirmar())

        return reserva

    reserva1 = ejecutar_operacion(
        5,
        "Creación y confirmación de reserva",
        confirmar_reserva
    )

    # ---------------------------------------------------------
    # OPERACIÓN 6: Alquiler con duración negativa
    # ---------------------------------------------------------

    ejecutar_operacion(
        6,
        "Alquiler de equipo con duración negativa",
        lambda: equipo.calcular_costo(-5),
        DatoInvalidoError
    )

    # ---------------------------------------------------------
    # OPERACIÓN 7: Procesamiento válido de reserva
    # ---------------------------------------------------------

    def procesar_reserva():
        costo = reserva1.procesar(
            impuesto=0.19,
            descuento=0.10
        )

        print(f"Estado actual: {reserva1.estado}")

        return f"Costo total: ${costo:,.2f}"

    ejecutar_operacion(
        7,
        "Procesamiento de reserva con IVA y descuento",
        procesar_reserva
    )

    # ---------------------------------------------------------
    # OPERACIÓN 8: Cancelación de reserva procesada
    # ---------------------------------------------------------

    ejecutar_operacion(
        8,
        "Intento de cancelar una reserva procesada",
        lambda: reserva1.cancelar(),
        ReservaInvalidaError
    )

    # ---------------------------------------------------------
    # OPERACIÓN 9: Encadenamiento real de excepciones
    # ---------------------------------------------------------

    ejecutar_operacion(
        9,
        "Registro de reserva con duración en texto inválido",
        lambda: crear_reserva_desde_entrada(
            "R002", cliente1, equipo, "tres"
        ),
        ReservaInvalidaError
    )

    # ---------------------------------------------------------
    # OPERACIÓN 10: Servicio no disponible y try/finally puro
    # ---------------------------------------------------------

    ejecutar_operacion(
        10,
        "Intento de reservar un servicio no disponible",
        lambda: probar_disponibilidad(cliente1, asesoria),
        ServicioNoDisponibleError
    )

    print("\n" + "=" * 60)
    print("SIMULACIÓN FINALIZADA. El sistema sigue estable.")
    print("Revisa el archivo logs/eventos.log")
    print("=" * 60)


if __name__ == "__main__":
    ejecutar_simulacion()

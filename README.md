# Fase4_SoftwareFJ_Programacion

## Sistema Integral de Gestión de Clientes, Servicios y Reservas – Software FJ


## Información del curso

- Curso: Programación (213023)
- Fase: 4 – Componente práctico
- Programa: Ingeniería Electrónica – UNAD
- Integrantes:
  - GERMAN ALBEIRO CAMARGO ZAMBRANO
  - MONICA TATIANA SAENZ SANTAMARIA

## Descripción del proyecto

Aplicación desarrollada en Python mediante programación orientada a objetos, sin base de datos, que permite gestionar clientes, servicios y reservas.

El sistema implementa abstracción, herencia, polimorfismo, encapsulamiento, validación de datos, manejo avanzado de excepciones y registro de eventos.

## Arquitectura y clases principales

- EntidadBase: clase abstracta base del sistema.
- Cliente: gestión de clientes y validación de datos.
- Servicio: clase abstracta para los diferentes servicios.
- ReservaSala: gestión de reservas de salas.
- AlquilerEquipo: alquiler de equipos con recargo del 10 %.
- AsesoriaEspecializada: asesorías con recargo del 20 % cuando son urgentes.
- Reserva: gestión de reservas, disponibilidad y estados.

## Estados de las reservas

- Pendiente.
- Confirmada.
- Cancelada.
- Procesada.

## Manejo de excepciones

- SoftwareFJError
- DatoInvalidoError
- ReservaInvalidaError
- ServicioNoDisponibleError

El sistema incluye try/except, try/except/else/finally, try/finally puro, encadenamiento de excepciones mediante raise from, control de errores inesperados y registro de eventos y errores.

## Estructura del repositorio

```text
Fase4_SoftwareFJ_Programacion/
├── src/
│   ├── entidades.py
│   ├── excepciones.py
│   ├── logger.py
│   ├── main.py
│   ├── reservas.py
│   └── servicios.py
├── .gitignore
└── README.md
```


## Descripción de los archivos

| Archivo | Función |
| --- | --- |
| entidades.py | Clase abstracta EntidadBase y gestión de clientes. |
| excepciones.py | Excepciones personalizadas del sistema. |
| logger.py | Registro de eventos y errores. |
| main.py | Ejecución de las 10 simulaciones. |
| reservas.py | Gestión y validación de reservas. |
| servicios.py | Gestión de servicios, disponibilidad y cálculo de costos. |
| .gitignore | Exclusión de archivos temporales y registros generados. |
| README.md | Documentación del proyecto. |



## Requisitos

- Python 3.
- Git (opcional para clonar el repositorio).

No requiere instalar librerías externas.

## Cómo ejecutar el programa

1. Clonar el repositorio:

```bash
git clone https://github.com/kelpie469hub/Fase4_SoftwareFJ_Programacion.git
```

2. Ingresar a la carpeta del proyecto:

```bash
cd Fase4_SoftwareFJ_Programacion
```

3. Ejecutar el programa:

```bash
python src/main.py
```

4. Consultar el archivo de registro logs/eventos.log.

Los archivos de registro y los archivos temporales de Python se excluyen del repositorio mediante .gitignore.

## Simulaciones incluidas

El programa ejecuta exactamente 10 operaciones válidas e inválidas.

| Operación | Descripción | Resultado esperado |
| --- | --- | --- |
| 1 | Registro válido de cliente | Éxito |
| 2 | Registro con teléfono numérico | Error controlado |
| 3 | Creación de servicios y cálculo de costos | Éxito |
| 4 | Creación de servicio con costo en texto | Error controlado |
| 5 | Creación y confirmación de reserva | Éxito |
| 6 | Alquiler de equipo con duración negativa | Error controlado |
| 7 | Procesamiento de reserva con IVA y descuento | Éxito |
| 8 | Cancelación de reserva procesada | Error controlado |
| 9 | Duración en texto y encadenamiento de excepciones | Error controlado |
| 10 | Servicio no disponible y uso de try/finally puro | Error controlado |



## Mejoras realizadas según la retroalimentación del docente

- Validación de los tipos de datos de los clientes.
- Validación de costos y duraciones.
- Prevención de costos negativos.
- Implementación de disponibilidad de servicios.
- Uso de la excepción ServicioNoDisponibleError.
- Restricción de cancelación de reservas procesadas.
- Separación de las clases Cliente y Reserva.
- Organización de los imports.
- Mejoramiento del encapsulamiento de atributos.
- Implementación del encadenamiento de excepciones.
- Implementación de try/finally puro.
- Actualización de las 10 simulaciones.
- Creación del archivo .gitignore.
- Eliminación de archivos temporales y registros del repositorio.
- Creación de una rama de correcciones y un Pull Request.
- Actualización de la documentación.

## Control de versiones

El proyecto utiliza Git y GitHub para gestionar los cambios, registrar los aportes de los integrantes y facilitar la integración de las correcciones mediante ramas, commits y Pull Requests.

## Universidad

Universidad Nacional Abierta y a Distancia – UNAD.

Ingeniería Electrónica – 2026.

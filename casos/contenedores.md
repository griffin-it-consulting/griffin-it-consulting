# ¿Basta una segunda tarea de ECS para acelerar una API?

[English](contenedores.en.md) · **Español** · [Todos los ejemplos](../SOLUTIONS.es.md) · [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md)

**Primero haría una prueba de carga.** La configuración de ejemplo indica cuántos recursos reserva ECS. Para saber si las solicitudes terminan antes, hay que medir los tiempos de respuesta con la misma carga.

| Configuración | Tareas | Unidades de CPU | Memoria |
| --- | ---: | ---: | ---: |
| API de ejemplo | 1 | 256 | 512 MiB |
| Proyección con dos copias | 2 | 512 | 1.024 MiB |

Mantén la imagen, los datos y la tasa de solicitudes. Compara la latencia p95 y la tasa de errores con una tarea y luego con dos. Si la latencia apenas cambia, investiga dónde está la demora antes de pagar por más capacidad.

[Ver otro ejemplo sobre programar una tercera tarea en hora punta](https://griffin-it-consulting.github.io/assets/reports/review-es.html)

## Prueba local

Desde la raíz de [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md), usa un entorno de Python con las dependencias de [requirements.txt](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/requirements.txt).

```sh
python -m container_platform capacity --config config/platform.example.yaml
```

La primera fila sale de `totals.desired`. La segunda se calcula multiplicando por dos. El comando lee un archivo local y no ejecuta una prueba de carga.

[Código](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/container_platform/capacity.py) · [Pruebas](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/tests/test_capacity.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

---

[Solicitar una revisión de tu proyecto](https://griffin-it-consulting.github.io/contact.html?service=ECS%20Fargate&lang=es) · [Qué datos enviar](../PROJECT-BRIEF.es.md)

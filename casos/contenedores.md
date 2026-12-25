# ¿Cuánta capacidad reservaría ECS?

[English](contenedores.en.md) · [Comparar proyectos](../SOLUTIONS.es.md) · [Perfil](../README.es.md)

*Ejemplo con datos ficticios. Las cifras y los resultados no corresponden a un cliente.*

La API de ejemplo tiene una cantidad fija de tareas. Por eso coinciden la capacidad mínima, la deseada y la máxima.

| Configuración | Tareas | Unidades de CPU | Memoria |
| --- | ---: | ---: | ---: |
| API de ejemplo | 1 | 256 | 512 MiB |
| Dos tareas idénticas | 2 | 512 | 1.024 MiB |

La segunda fila muestra el doble de recursos por cálculo. El tiempo de respuesta sigue siendo una incógnita. Antes de aumentar la capacidad, reproduce la misma carga punta en ambas configuraciones y compara la latencia p95 y los errores.

[Ver otro ejemplo con capacidad programada](https://griffin-it-consulting.github.io/assets/reports/review-es.html)

## Cómo reproducirlo

Sigue el [inicio rápido de Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md#inicio-rápido) y ejecuta el comando desde la raíz del proyecto.

```sh
python -m container_platform capacity --config config/platform.example.yaml
```

[Ver las pruebas](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/tests/test_capacity.py) · [Consultar por un caso similar](../PROJECT-BRIEF.es.md)

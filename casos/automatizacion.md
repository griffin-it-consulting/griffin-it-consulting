# ¿Qué pasa si se retira el consentimiento tras la aprobación?

[English](automatizacion.en.md) · [Comparar proyectos](../SOLUTIONS.es.md) · [Perfil](../README.es.md)

*Ejemplo con datos ficticios. Las cifras y los resultados no corresponden a un cliente.*

Una persona del equipo comercial prepara una respuesta con una plantilla. Otra la aprueba, pero el contacto retira su consentimiento antes del envío.

| Evento | Resultado esperado |
| --- | --- |
| Quien solicita la respuesta intenta aprobarla | El sistema bloquea la aprobación. |
| El contacto retira su consentimiento después de la aprobación | El sistema bloquea la entrega simulada. |
| Tras reiniciar, vuelve a llegar un evento ya procesado | El historial local conserva una sola entrega. |

Antes de conectar un canal real, define dónde se registra el consentimiento vigente y qué hará el equipo si la comprobación falla. Estas pruebas usan una base temporal de SQLite y no envían mensajes.

## Cómo reproducirlo

Sigue el [inicio rápido de AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md#inicio-rápido) y ejecuta el comando desde la raíz del proyecto.

```sh
python -m unittest discover -s tests -p test_sales.py -v
```

[Ver las pruebas](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/tests/test_sales.py) · [Consultar por un caso similar](../PROJECT-BRIEF.es.md)

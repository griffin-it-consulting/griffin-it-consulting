# ¿Qué pasa si el contacto retira su consentimiento tras la aprobación?

[English](automatizacion.en.md) · **Español** · [Todos los ejemplos](../SOLUTIONS.es.md) · [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md)

**El envío debe detenerse.** Una persona del equipo comercial prepara una respuesta con una plantilla. Otra la aprueba y luego el contacto retira su consentimiento. El ejemplo vuelve a comprobarlo justo antes de la entrega.

| Escenario | Resultado esperado |
| --- | --- |
| Quien solicita la respuesta intenta aprobarla | El sistema rechaza la aprobación. |
| El contacto retira el consentimiento tras la aprobación | El sistema bloquea la entrega simulada. |
| Tras un reinicio se repite un evento ya entregado | El historial conserva una sola entrega. |

Antes de conectar un canal real, identificaría dónde se registra el consentimiento vigente y acordaría con el equipo qué hacer si ese registro no está disponible.

## Prueba local

Desde la raíz de [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md), usa Python 3.10 o posterior.

```sh
python -m unittest discover -s tests -p test_sales.py -v
```

Busca `test_revoked_consent_blocks_existing_approval`. Usa una base temporal de SQLite y no envía mensajes.

[Código](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/automation_platform/engine.py) · [Pruebas](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/tests/test_sales.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

---

[Solicitar una revisión de tu proyecto](https://griffin-it-consulting.github.io/contact.html?service=Business%20automation&lang=es) · [Qué datos enviar](../PROJECT-BRIEF.es.md)

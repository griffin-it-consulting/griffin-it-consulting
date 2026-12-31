# ¿Qué ocurre si el mismo trabajo llega dos veces?

[English](saas.en.md) · **Español** · [Todos los ejemplos](../SOLUTIONS.es.md) · [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md)

**Comprobaría a quién pertenece el trabajo antes de descartar un evento repetido.** Este diseño SaaS compara el evento con el registro del trabajo. Dos clientes pueden usar el mismo identificador de evento, así que el ejemplo combina ese dato con el identificador del cliente.

| Evento | Resultado local |
| --- | --- |
| Primera entrega válida para un cliente activo | `eligible` |
| Reintento idéntico del mismo cliente | `duplicate` |
| El trabajo pertenece a otro cliente | `owner_mismatch` |
| El cliente está inactivo | `inactive_tenant` |

El ejercicio clasifica eventos en memoria sin ejecutar trabajos. Antes de adoptar el diseño, probaría los reintentos simultáneos y la recuperación tras un reinicio con almacenamiento persistente. La aplicación y los recursos desplegables de Terraform siguen pendientes.

## Prueba local

Desde la raíz de [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md), usa un entorno de Python con las dependencias de [requirements-test.txt](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/requirements-test.txt).

```sh
python scripts/replay.py
python -m unittest discover -s tests -p test_replay.py -v
```

El primer comando muestra los cuatro resultados. El segundo verifica, entre otros casos, que dos clientes puedan usar el mismo identificador de evento de forma independiente.

[Código](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/scripts/replay.py) · [Pruebas](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/tests/test_replay.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

---

[Solicitar una revisión de tu proyecto](https://griffin-it-consulting.github.io/contact.html?service=Serverless%20SaaS&lang=es) · [Qué datos enviar](../PROJECT-BRIEF.es.md)

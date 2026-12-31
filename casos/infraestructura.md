# ¿Debe un cambio rutinario de Terraform reemplazar una VPC?

[English](infraestructura.en.md) · **Español** · [Todos los ejemplos](../SOLUTIONS.es.md) · [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md)

**Pausaría el despliegue para revisar por qué hay que reemplazar la VPC.** Aunque Terraform cree primero el recurso nuevo, el plan incluye eliminar el anterior. El control de este proyecto detiene esa operación en un despliegue rutinario.

| Plan de ejemplo | Resultado local |
| --- | --- |
| Crear un recurso en la cuenta y el perfil previstos | Pasa el control |
| Crear el reemplazo y eliminar el recurso anterior | Se detiene |
| Usar otro perfil o presentar un plan incompleto | Se detiene |

Antes de continuar, identifica los servicios afectados, acuerda cuánto tiempo podrían interrumpirse y documenta cómo recuperar el servicio. Superar este control solo confirma que el plan cumple las reglas evaluadas.

## Prueba local

Desde la raíz de [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md), usa Python 3.10 o posterior.

```sh
python -B -m unittest discover -s tests/unit -p test_plan_guard.py -v
```

Busca `test_replacement_is_blocked`. La prueba pasa si el control rechaza el ejemplo. Solo procesa datos JSON locales y no modifica infraestructura.

[Código](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/scripts/check_plan.py) · [Pruebas](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/tests/unit/test_plan_guard.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/actions/workflows/terraform-ci.yml)

---

[Solicitar una revisión de tu proyecto](https://griffin-it-consulting.github.io/contact.html?service=AWS%20Terraform&lang=es) · [Qué datos enviar](../PROJECT-BRIEF.es.md)

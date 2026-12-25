# ¿Cuándo se recuperaría la inversión?

[English](finops.en.md) · [Comparar proyectos](../SOLUTIONS.es.md) · [Perfil](../README.es.md)

*Ejemplo con datos ficticios. Las cifras y los resultados no corresponden a un cliente.*

Un equipo estima que el cambio bajaría su gasto mensual en cómputo de USD 1.000 a USD 700. Operar la nueva configuración suma USD 50 mensuales. La implementación cuesta USD 1.000 y la adquisición, USD 500.

| Indicador | Cálculo | Resultado |
| --- | --- | ---: |
| Ahorro neto mensual | 1.000 − 700 − 50 | USD 250 |
| Plazo de recuperación | 1.500 ÷ 250 | 6 meses |
| Beneficio neto del primer año | 12 × 250 − 1.500 | USD 1.500 |

Si el equipo exige recuperar la inversión en seis meses, la propuesta cumple justo ese límite. Si la operación cuesta USD 100 al mes, el plazo sube a **7,5 meses**. Conviene confirmar ese gasto antes de aprobar el cambio.

## Cómo reproducirlo

Sigue el [inicio rápido de Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md#inicio-rápido) y ejecuta el comando desde la raíz del proyecto.

```sh
python -m finops_platform roi --baseline 1000 --optimized 700 --recurring 50 --implementation 1000 --acquisition 500
```

[Ver las pruebas](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/tests/test_financial.py) · [Consultar por un caso similar](../PROJECT-BRIEF.es.md)

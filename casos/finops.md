# ¿Se recupera la inversión en seis meses?

[English](finops.en.md) · **Español** · [Todos los ejemplos](../SOLUTIONS.es.md) · [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md)

**Sí, si el gasto operativo adicional no supera los USD 50 mensuales.** En este ejemplo, el gasto en cómputo baja de USD 1.000 a USD 700 al mes. El equipo invierte USD 1.000 en implementación y USD 500 en adquisición.

| Costo extra al mes | Ahorro neto al mes | Plazo | Beneficio neto año 1 |
| ---: | ---: | ---: | ---: |
| USD 50 | USD 250 | 6 meses | USD 1.500 |
| USD 100 | USD 200 | 7,5 meses | USD 900 |

La meta exige ahorrar USD 1.500 ÷ 6 = USD 250 al mes. De los USD 300 de ahorro bruto quedan USD 50 para cubrir la operación. Antes de aprobar el cambio, preguntaría quién se hará cargo de operarlo y cuánto costará ese trabajo. Todas las cifras son ilustrativas.

## Prueba local

Desde la raíz de [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md), usa un entorno de Python con las dependencias de [requirements.lock](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/requirements.lock).

```sh
python -m finops_platform roi --baseline 1000 --optimized 700 --recurring 50 --implementation 1000 --acquisition 500
python -m finops_platform roi --baseline 1000 --optimized 700 --recurring 100 --implementation 1000 --acquisition 500
```

Compara el campo `payback_months` de ambos resultados. Pasa de `6.00` a `7.50` al cambiar únicamente `--recurring`.

[Código](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/finops_platform/finance.py) · [Pruebas](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/tests/test_financial.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-intelligent-finops/actions/workflows/local-validation.yml)

---

[Solicitar una revisión de tu proyecto](https://griffin-it-consulting.github.io/contact.html?service=Cloud%20costs&lang=es) · [Qué datos enviar](../PROJECT-BRIEF.es.md)

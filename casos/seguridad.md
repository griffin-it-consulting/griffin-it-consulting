# ¿Por qué un hallazgo HIGH recibe 90 puntos de 100?

[English](seguridad.en.md) · **Español** · [Todos los ejemplos](../SOLUTIONS.es.md) · [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md)

**El modelo local usa el extremo superior del intervalo para ordenar la revisión.** Si solo conocemos la severidad, el hallazgo puede recibir entre 30 y 90 puntos. Primero verificaría la exposición porque es el dato desconocido con más peso en este ejemplo.

| Información disponible | Puntaje posible | Prioridad asignada |
| --- | ---: | ---: |
| Solo severidad HIGH | 30–90 | 90 |
| Además, exposición verificada de 0 | 30–65 | 65 |

El modelo asigna 75 puntos a HIGH y da un peso del 40 % a la severidad, que aporta 30 puntos. La exposición puede sumar hasta 25. Aún quedan 35 entre la criticidad y la sensibilidad de los datos. Los datos son ficticios. Los puntajes pertenecen al modelo de este proyecto y no representan probabilidades.

## Prueba local

Desde la raíz de [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md), usa Python 3.10 o posterior.

```sh
python -c "from security_platform.model import risk; print(risk({'severity':'HIGH'}))"
python -c "from security_platform.model import risk; print(risk({'severity':'HIGH'}, {'exposure':{'value':0,'provenance':'verified'}}))"
```

Compara `minimum`, `maximum` y `score`. El mínimo sigue en 30. Los otros dos valores bajan 25 puntos.

[Código](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/security_platform/model.py) · [Pruebas](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/tests/test_security.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-cloud-security-platform/actions/workflows/checks.yml)

---

[Solicitar una revisión de tu proyecto](https://griffin-it-consulting.github.io/contact.html?service=Cloud%20security&lang=es) · [Qué datos enviar](../PROJECT-BRIEF.es.md)

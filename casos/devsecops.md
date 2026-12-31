# ¿Puede otra persona reproducir esta versión?

[English](devsecops.en.md) · **Español** · [Todos los ejemplos](../SOLUTIONS.es.md) · [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md)

**Empezaría por generar dos paquetes desde el mismo código.** La prueba local crea dos archivos ZIP y los compara. La segunda verifica qué pasa cuando la huella del archivo difiere de la esperada.

| Comprobación | Resultado esperado |
| --- | --- |
| Repetir el empaquetado con los mismos archivos y entorno | Ambos ZIP tienen la misma huella SHA-256. |
| Indicar una huella incorrecta | La extracción se detiene antes de crear la carpeta de destino. |
| Indicar la huella correcta | La carpeta resultante contiene el README. |

Antes de publicar, repetiría el proceso en otro entorno de compilación y verificaría la firma de la versión. Estas pruebas cubren la reproducibilidad local y la integridad del archivo. Queda por verificar la identidad de quien lo publica.

## Prueba local

Desde la raíz de [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md), usa un entorno de Python con las dependencias de [requirements.txt](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/requirements.txt).

```sh
python -m unittest discover -s tests -p test_platform.py -k distribution -v
```

Busca `test_distribution` y `test_distribution_digest_precedes_extraction`. Ambas pruebas usan carpetas temporales.

[Código](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/devsecops/packaging.py) · [Pruebas](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/tests/test_platform.py) · [GitHub Actions](https://github.com/griffin-it-consulting/aws-devsecops-platform/actions/workflows/ci.yml)

---

[Solicitar una revisión de tu proyecto](https://griffin-it-consulting.github.io/contact.html?service=GitHub%20Actions&lang=es) · [Qué datos enviar](../PROJECT-BRIEF.es.md)

# Siete decisiones de arquitectura en AWS

[English](SOLUTIONS.md) · **Español** · [Perfil](README.es.md) · [Ficha de proyecto](PROJECT-BRIEF.es.md)

Elige la pregunta más cercana a tu caso. Cada ejemplo incluye mi recomendación, el razonamiento y una prueba para comprobar el resultado. Los ejemplos usan datos ficticios y se ejecutan sin credenciales de AWS.

## Costos y capacidad

**[¿Se recupera la inversión en seis meses?](casos/finops.md)**

En este ejemplo, ahorrar USD 300 al mes y gastar USD 50 en operación deja USD 250 netos. Así se recuperan USD 1.500 en seis meses. Prueba qué pasa si el gasto operativo se duplica. [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md)

**[¿Basta una segunda tarea de ECS para acelerar una API?](casos/contenedores.md)**

La API reserva 256 unidades de CPU y 512 MiB. Distingue qué cifras se duplican con dos tareas y cuáles requieren una prueba de carga. [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md)

## Seguridad e infraestructura

**[¿Por qué un hallazgo HIGH recibe 90 puntos de 100?](casos/seguridad.md)**

Un solo dato verificado reduce el intervalo de 30–90 a 30–65. El modelo local muestra qué información sigue faltando. [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md)

**[¿Debe un cambio rutinario de Terraform reemplazar una VPC?](casos/infraestructura.md)**

Un control local detiene un reemplazo antes del despliegue. Comprueba la regla con un plan ficticio sin acceder a AWS. [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md)

## Entrega de software y aplicaciones

**[¿Puede otra persona reproducir esta versión?](casos/devsecops.md)**

Compara dos paquetes y verifica cuándo se detiene la extracción. La firma y la prueba en otro entorno de compilación quedan pendientes. [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md)

**[¿Qué pasa si el contacto retira su consentimiento tras la aprobación?](casos/automatizacion.md)**

Si el contacto retira su consentimiento, una segunda verificación bloquea la respuesta ya aprobada. El flujo usa SQLite y simula la entrega. [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md)

**[¿Qué ocurre si el mismo trabajo llega dos veces?](casos/saas.md)**

El ejercicio en memoria distingue un reintento de un trabajo que pertenece a otro cliente. El proyecto cubre el diseño y los contratos de datos. [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md)

## Antes de un piloto

Define un resultado medible, quién puede aprobarlo y qué obligaría a revertir el cambio. Si combinas proyectos, acuerda quién administra la red, los roles de IAM y el estado de Terraform. Revisa la licencia de cada repositorio antes de reutilizarlo.

[Describe tu cambio](PROJECT-BRIEF.es.md) · [Comparar servicios y precios](https://griffin-it-consulting.github.io/?lang=es#services)

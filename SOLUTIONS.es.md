# Elige un proyecto de AWS

[English](SOLUTIONS.md) · [Perfil](README.es.md) · [Ficha de proyecto](PROJECT-BRIEF.es.md)

Empieza por la decisión más cercana a tu caso. Cada proyecto funciona de forma independiente. Los enlaces llevan al código de una prueba concreta y a los controles automáticos más recientes.

## Costos y capacidad

**[Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md)** · [Código de prueba](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/tests/test_financial.py) · [CI](https://github.com/griffin-it-consulting/aws-intelligent-finops/actions/workflows/local-validation.yml)

El ejemplo recupera una inversión de USD 1.500 en seis meses. Antes de presupuestar, sustituye las tarifas y el uso de ejemplo por datos propios. [Ver el ejemplo paso a paso](casos/finops.md)

**[Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md)** · [Código de prueba](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/tests/test_capacity.py) · [CI](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

La API de ejemplo reserva 256 unidades de CPU y 512 MiB. Una prueba de carga debe confirmar si esa capacidad permite cumplir la meta de latencia. [Ver el ejemplo paso a paso](casos/contenedores.md)

## Seguridad e infraestructura

**[Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md)** · [Código de prueba](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/tests/test_security.py) · [CI](https://github.com/griffin-it-consulting/aws-cloud-security-platform/actions/workflows/checks.yml)

Con severidad HIGH y tres factores desconocidos, el modelo local calcula un rango de 30 a 90. Antes de actuar, comprueba la exposición, la criticidad y la sensibilidad de los datos.

**[Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md)** · [Código de prueba](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/tests/unit/test_plan_guard.py) · [CI](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/actions/workflows/terraform-ci.yml)

El control bloquea un plan rutinario de Terraform que reemplaza un recurso. Falta confirmar quién administra los servicios existentes y validar el plan en la cuenta de destino.

## Entrega de software y diseño de aplicaciones

**[DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md)** · [Código de prueba](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/tests/test_platform.py) · [CI](https://github.com/griffin-it-consulting/aws-devsecops-platform/actions/workflows/ci.yml)

La prueba genera dos archivos ZIP y compara sus huellas digitales. La firma y el despliegue aún requieren pruebas en el entorno de destino.

**[Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md)** · [Código de prueba](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/tests/test_replay.py) · [CI](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

El ejercicio en memoria detecta eventos duplicados y trabajos de otro cliente. Quedan por implementar la aplicación y los recursos desplegables de Terraform.

**[AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md)** · [Código de prueba](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/tests/test_sales.py) · [CI](https://github.com/griffin-it-consulting/aws-ai-business-automation/actions/workflows/checks.yml)

Retirar el consentimiento bloquea una respuesta ya aprobada. La demostración local usa plantillas y simula la entrega. [Ver el ejemplo paso a paso](casos/automatizacion.md)

## Antes de un piloto

Define un resultado medible, quién puede aprobarlo y qué obligaría a revertir el cambio. Si combinas proyectos, acuerda quién administra la red, los roles de IAM y el estado de Terraform. Revisa la licencia de cada repositorio antes de reutilizarlo.

[Describe tu cambio](PROJECT-BRIEF.es.md) · [Comparar servicios](https://griffin-it-consulting.github.io/services.html?lang=es)

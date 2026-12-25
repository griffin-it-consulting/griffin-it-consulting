<div align="center">

<a href="https://griffin-it-consulting.github.io/?lang=es"><img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/refs/heads/main/assets/banner.es.png?v=7ad11983" alt="Griffin IT Consulting. Consultoría AWS independiente. Revisiones por escrito desde USD 49." width="100%"></a>

[English](README.md) · [Servicios y precios](https://griffin-it-consulting.github.io/services.html?lang=es) · **[Solicitar una revisión](https://griffin-it-consulting.github.io/contact.html?lang=es)**

</div>

Soy **Emanuel González Michea**, consultor AWS independiente en Chile. Reviso costos, permisos de acceso y cambios de infraestructura en Terraform y Amazon ECS. Te explico por escrito qué cambiaría, por qué y cómo lo probaría antes de pasar a producción.

## ¿Necesita esta API una tercera tarea de ECS todo el día?

> **Mantén dos tareas en producción.** En preproducción, reproduce el mismo pico de tráfico con dos tareas y luego con tres.

En este ejemplo, la demanda se concentra entre las 12 y las 16 horas. Con una tarifa ficticia de USD 0,05 por hora de tarea, el cómputo adicional cuesta **USD 6** por las 120 horas punta de un mes de 30 días o **USD 36** por las 720 horas del mes.

Solo propondría un piloto si la tercera tarea está lista antes del pico, la latencia p95 se mantiene por debajo de 300 ms durante toda la franja y la tasa de errores no aumenta respecto de la prueba con dos tareas.

[Leer el informe de ejemplo y el plan de reversión](https://griffin-it-consulting.github.io/assets/reports/review-es.html) · [PDF de una página](https://griffin-it-consulting.github.io/assets/reports/review-es.pdf)

## Serie de arquitectura AWS

Creé estos proyectos de referencia con datos ficticios. Puedes [probar los siete ejemplos en tu equipo](SOLUTIONS.es.md) sin credenciales de AWS.

- [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md) — Comprueba cómo USD 50 más al mes alargan el plazo de recuperación de 6 a 7,5 meses.
- [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md) — Compara las reservas de CPU y memoria con una y dos tareas de ECS.
- [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md) — Descubre por qué un hallazgo de gravedad alta puede recibir entre 30 y 90 puntos.
- [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md) — Detecta si un plan rutinario de Terraform reemplaza un recurso.
- [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md) — Comprueba si al empaquetar dos veces la misma versión se obtienen archivos ZIP idénticos.
- [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md) — Verifica si retirar el consentimiento bloquea una respuesta ya aprobada.
- [Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md) — Detecta eventos duplicados y trabajos que pertenecen a otro cliente.

[Explorar los diagramas de arquitectura](https://griffin-it-consulting.github.io/?lang=es#case-4)

## Credenciales

<img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/aws-developer-associate.png" alt="" height="26" align="center"> [AWS Certified Developer – Associate](https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543) · <img src="https://raw.githubusercontent.com/griffin-it-consulting/griffin-it-consulting/main/assets/certifications/comptia-security-plus.png" alt="" height="26" align="center"> [CompTIA Security+ ce](https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce)

Técnico de Nivel Superior en Administración en la Nube por el Instituto Profesional Providencia, Chile. Titulado con distinción.

## Hablemos de tu cambio en AWS

[Solicita una revisión](https://griffin-it-consulting.github.io/contact.html?lang=es) o escribe a [emanuelgm1998@gmail.com](mailto:emanuelgm1998@gmail.com). Cuéntame qué quieres cambiar, qué decisión necesitas tomar y para cuándo.

[Ficha de proyecto](PROJECT-BRIEF.es.md) · [LinkedIn](https://www.linkedin.com/in/griffin-it-consulting/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/?lang=es)

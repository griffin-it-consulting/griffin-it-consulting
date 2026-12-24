<p align="center">
  <img src="assets/griffin-banner-associate.png" alt="Griffin IT Consulting — Revisión independiente de arquitectura AWS" width="100%">
</p>

<p align="center">
  <a href="https://griffin-it-consulting.github.io/?lang=es"><strong>Griffin IT Consulting</strong></a> &nbsp;·&nbsp;
  <a href="#serie-de-arquitectura-aws">Serie de Arquitectura</a> &nbsp;·&nbsp;
  <a href="SOLUTIONS.es.md">Elegir una solución</a> &nbsp;·&nbsp;
  <a href="https://griffin-it-consulting.github.io/assets/reports/review-es.html">Informe de ejemplo</a> &nbsp;·&nbsp;
  <a href="mailto:emanuelgm1998@gmail.com">Solicitar una revisión</a> &nbsp;·&nbsp;
  <a href="README.md">English</a>
</p>

<p align="center">
  <img src="assets/badges/aws-certified.svg" alt="AWS Certified Developer – Associate" height="30"> &nbsp;
  <img src="assets/badges/comptia-security-plus.svg" alt="CompTIA Security+ ce" height="30"> &nbsp;
  <img src="assets/badges/architecture-series.svg" alt="Serie de Arquitectura AWS — 7 proyectos" height="30"> &nbsp;
  <img src="assets/badges/chile-remote.svg" alt="Chile · Remoto" height="30">
</p>

<p align="center">
  <a href="mailto:emanuelgm1998@gmail.com?subject=Llamada%20de%2020%20min%20sobre%20AWS&amp;body=Qu%C3%A9%20necesitamos%20decidir%3A%0D%0AFecha%20objetivo%3A%0D%0AHorarios%20preferidos%20(hora%20de%20Chile)%3A"><img src="assets/badges/intro-call.es.svg" alt="Agendar llamada de 20 minutos" height="40"></a>
</p>

# Revisión independiente de arquitectura AWS

**Griffin IT Consulting** es una consultora boutique de arquitectura y seguridad cloud con base en Chile. Ayudamos a equipos de ingeniería y finanzas a decidir si conviene aprobar un cambio en AWS, realizar un piloto o replantear el diseño.

> **Griffin — claridad antes del compromiso.**

## Resumen

Soy **Emanuel González Michea**, fundador y consultor de Griffin IT Consulting. En cada proyecto recibes **una recomendación por escrito** con alternativas, costos mensuales estimados y riesgos de seguridad, junto con criterios explícitos para desplegar o revertir el cambio.

| Entregable | Qué responde |
| --- | --- |
| **Recomendación por escrito** | Qué opción recomendamos y por qué, en un lenguaje que ingeniería y finanzas pueden llevar a la práctica. |
| **Estimación de costo mensual** | El impacto esperado en el gasto de AWS y los supuestos detrás de cada cifra. |
| **Revisión de seguridad y riesgo** | IAM, límites de red, controles de auditoría y los riesgos que permanecen. |
| **Criterios de aceptación** | La evidencia necesaria para autorizar el despliegue, pausar o revertir el cambio. |

## Qué hacemos

- **Arquitectura de Soluciones AWS** — diseños cloud seguros, escalables y conscientes del costo, alineados con el AWS Well-Architected Framework.
- **Seguridad Cloud y CSPM** — IAM, Zero Trust, límites de red, controles de auditoría y gestión continua de la postura de seguridad.
- **DevSecOps y entrega** — validación local, pipelines CI/CD reutilizables y seguridad de la cadena de suministro (SBOM, Sigstore, Scorecard).
- **Plataformas de contenedores y serverless** — ECS/EKS Fargate, redes privadas, escalado y aislamiento entre clientes.
- **FinOps** — estimación de costos, dimensionamiento correcto y cambios de Terraform revisados antes del despliegue.
- **Automatización con IA** — automatización con revisión humana, historial de decisiones y trazabilidad.

## Modelo de trabajo

1. **Descubrimiento** — compartes el cambio, la decisión que necesitas tomar y la fecha objetivo.
2. **Alcance y propuesta** — respondemos con alcance, entregables y plazos.
3. **Revisión escrita** — alternativas, estimación de costos, riesgos de seguridad y criterios de aceptación.
4. **Piloto y validación** — despliegue por etapas con señales de éxito medibles.
5. **Despliegue o reversión** — recomendación explícita de continuar o detener.

## Una decisión de arquitectura en la práctica

> **¿Conviene pagar por capacidad adicional todo el mes si la demanda sube solo cuatro horas al día?**
>
> En este ejemplo ilustrativo de Amazon ECS, una tercera tarea cuesta **USD 6 adicionales al mes** en horario punta o **USD 36 adicionales** si funciona todo el día. Recomiendo probar la opción programada en preproducción y medir la latencia y los errores antes de autorizar el piloto.

<p align="center">
  <img src="assets/decision-preview.es.png" alt="Comparación ilustrativa de costos de Amazon ECS: USD 72 base, USD 6 al mes por una tercera tarea en horario punta o USD 36 al mes de forma continua" width="100%">
</p>

[Ver supuestos y criterios de aceptación](https://griffin-it-consulting.github.io/assets/reports/review-es.html) · [PDF de una página](https://griffin-it-consulting.github.io/assets/reports/review-es.pdf)

## Serie de arquitectura AWS

[Comparar alcance y validación](SOLUTIONS.es.md) · [Explorar diagramas y demostraciones](https://griffin-it-consulting.github.io/?lang=es#portafolio)

| Proyecto | Qué puedes evaluar |
| --- | --- |
| [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md) | Segmentación de red, permisos IAM y auditoría con Terraform en una región de AWS. |
| [DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md) | Validaciones locales y flujos reutilizables de GitHub Actions para entregar software. |
| [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md) | Configuración de servicios, redes privadas y escalado con Amazon ECS Fargate. |
| [Serverless SaaS Architecture](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md) | Diagramas y contratos de referencia para separar los datos de cada cliente y procesar tareas en segundo plano. |
| [Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md) | Panel propio para priorizar hallazgos de ejemplo y simular respuestas de forma local. |
| [Intelligent FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md) | Costos estimados y cambios propuestos en Terraform que puedes revisar antes del despliegue. |
| [AI Business Automation](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md) | Simulación local de ventas con plantillas, aprobación humana e historial de decisiones en Sales Kit v0.2. |

[Los 9 repositorios públicos](https://griffin-it-consulting.github.io/?lang=es#repositories) · [Código del sitio](https://github.com/griffin-it-consulting/griffin-it-consulting.github.io) · [Repositorio del perfil](https://github.com/griffin-it-consulting/griffin-it-consulting)

## Certificaciones

<p align="center">
  <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543" title="Verificar AWS Certified Developer – Associate en Credly">
    <img src="assets/certifications/aws-developer-associate.svg" alt="Insignia oficial AWS Certified Developer – Associate" height="100">
  </a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce" title="Verificar CompTIA Security+ ce en Credly">
    <img src="assets/certifications/comptia-security-plus.svg" alt="Insignia oficial CompTIA Security+ ce" height="100">
  </a>
</p>

<p align="center"><a href="https://www.credly.com/users/emanuel-gonzalez.f52e9a04">Verificar certificaciones en Credly</a></p>

- **AWS Certified Developer – Associate** · **CompTIA Security+ ce**
- **Técnico de Nivel Superior en Administración en la Nube** (IPP, Chile) — titulado con distinción
- **14** cursos completados en The Linux Foundation · **7** insignias de Cisco Networking Academy · **5** insignias de formación de AWS Educate

<details>
<summary><strong>Especialidades y herramientas</strong></summary>

| Área | Competencias |
|:--|:--|
| <img src="assets/icons/architecture.svg" width="18" alt=""> **Arquitectura de Soluciones AWS** | AWS Well-Architected Framework · Arquitecturas cloud seguras y escalables · Alta disponibilidad y resiliencia · Arquitecturas serverless · Estrategias de migración a la nube · Optimización de costos |
| <img src="assets/icons/security.svg" width="18" alt=""> **Seguridad Cloud** | AWS IAM · Zero Trust Architecture · Cloud Security Posture Management · Seguridad de red · Security by design · Seguridad de la cadena de suministro de software |
| <img src="assets/icons/infrastructure-as-code.svg" width="18" alt=""> **Infraestructura como Código** | Terraform · OpenTofu · AWS CloudFormation |
| <img src="assets/icons/devsecops.svg" width="18" alt=""> **DevSecOps** | GitHub Actions · CI/CD · Checkov · Trivy · SBOMs · Sigstore · OpenSSF Scorecard |
| <img src="assets/icons/cloud-native.svg" width="18" alt=""> **Cloud Native** | Docker · Kubernetes · Amazon EKS · Amazon ECS · KEDA · GitOps · OpenTelemetry |
| <img src="assets/icons/automation.svg" width="18" alt=""> **Automatización** | Python · PowerShell · Bash · Node.js · n8n · Automatización con IA |

</details>

## Formación

**Técnico de Nivel Superior en Administración en la Nube**<br>
Instituto Profesional Providencia (IPP), Chile<br>
Titulado con distinción · 7 de enero de 2026

### Formación complementaria

<details>
<summary><strong>The Linux Foundation</strong> — 14 cursos completados</summary>

- LFEL1006 — Securing Projects with OpenSSF Scorecard
- LFEL1014 — Scaling Cloud Native Applications with KEDA
- LFEL1012 — Secure AI/ML-Driven Software Development
- LFEL1010 — XSS Exploits and Defenses
- LFW111 — Introduction to Node.js
- LFD121 — Developing Secure Software
- LFEL1007 — Automating Supply Chain Security: SBOMs and Signatures
- LFS148 — Getting Started with OpenTelemetry
- LFS169 — Introduction to GitOps
- LFS158 — Introduction to Kubernetes
- LFS182 — Securing Your Software Supply Chain with Sigstore
- LFS157 — Introduction to Serverless on Kubernetes
- LFS183 — Introduction to Zero Trust
- LFEL1011 — OpenAPI Fundamentals

</details>

<details>
<summary><strong>Cisco Networking Academy</strong> — 7 insignias de curso</summary>

- Endpoint Security
- Cybersecurity Defense Analyst Career Path
- Cyber Threat Management
- JavaScript Essentials 2
- Network Defense
- Python Essentials 2
- Ethical Hacker

</details>

<details>
<summary><strong>AWS Educate</strong> — 5 insignias de formación</summary>

- Getting Started with Compute
- Getting Started with Storage
- Introduction to Cloud 101
- Introduction to Generative AI
- Machine Learning Foundations

</details>

<a href="https://www.credly.com/users/emanuel-gonzalez-michea/badges/credly"><img src="assets/icons/credly.svg" width="42" align="middle" alt="Credly"> Ver insignias de formación</a>

## Hablemos de tu proyecto

Escríbeme a **[emanuelgm1998@gmail.com](mailto:emanuelgm1998@gmail.com)** o conecta en **[LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)**. Cuéntame qué cambio estás evaluando, qué necesitas decidir y para cuándo. Te responderé con una propuesta de alcance y los entregables.

[Preparar la consulta](PROJECT-BRIEF.es.md) · [Conocer el método de trabajo](https://griffin-it-consulting.github.io/?lang=es#approach)

---

<p align="left"><strong>Griffin™</strong></p>

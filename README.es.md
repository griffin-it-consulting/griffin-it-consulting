<img src="assets/portfolio/banner-es.png" width="100%" alt="Emanuel G. Michea, Cloud Engineer. Arquitectura AWS, seguridad y FinOps">

<div align="center">

[English](README.md) · [Proyectos](#proyectos) · [Habilidades](#habilidades-y-dónde-comprobarlas) · [Certificaciones](#certificaciones) · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Correo](mailto:emanuelgm1998@gmail.com)

</div>

Soy Cloud Engineer en Chile. Construyo infraestructura en AWS con Terraform, Python y GitHub Actions, con foco en seguridad y costos.

Tengo las certificaciones **AWS Certified Developer – Associate** y **CompTIA Security+**. Desplegué cinco de estos proyectos en mi propia cuenta de AWS, los probé y los borré el mismo día. Cada uno conserva sus capturas, resultados y límites.

## Proyectos

Son proyectos personales con datos ficticios, no trabajos para clientes.

### Desplegados y probados en AWS

| Proyecto | Qué comprobé | Límite principal |
| --- | --- | --- |
| **[Contenedores en ECS Fargate](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md)**<br>Terraform · ALB · ECR | Las dos tareas quedaron sanas y el servicio respondió bien | HTTPS, autoescalado y carga sin probar en AWS |
| **[Entrega de contenedores con controles](https://github.com/griffin-it-consulting/aws-devsecops-platform/blob/main/README.es.md)**<br>GitHub Actions · WAF · ECS | WAF bloqueó una petición maliciosa simulada y dejó pasar la normal | Desplegado a mano; la entrega desde GitHub no se ha ejecutado contra AWS |
| **[Canal de alertas de seguridad](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md)**<br>SQS · Lambda · DynamoDB | Las 9 alertas de prueba se guardaron y ninguna falló | Aún sin alertas reales de Security Hub |
| **[Red de AWS auditada](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/blob/main/README.es.md)**<br>VPC · CloudTrail · KMS | Los registros llegaron a un bucket cifrado y sin acceso público | La alarma de tráfico no se ha activado |
| **[Revisión de costos de Terraform](https://github.com/griffin-it-consulting/aws-intelligent-finops/blob/main/README.es.md)**<br>Python · Athena · DynamoDB | Funcionaron 6 de 7 componentes, probados por separado | Sin factura real; no demuestra ahorros |

### Diseño y trabajo local

| Proyecto | Qué funciona hoy | Límite principal |
| --- | --- | --- |
| **[Diseño serverless para varios clientes](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/blob/main/README.es.md)** | Un simulador detecta tareas repetidas y rechaza la de otro cliente | Nunca se ha desplegado |
| **[Flujo de aprobación de ventas](https://github.com/griffin-it-consulting/aws-ai-business-automation/blob/main/README.es.md)**<br>Python · SQLite | La misma consulta enviada dos veces deja un solo envío simulado | No usa IA ni AWS |

**¿Tienes poco tiempo?** Empieza por [Contenedores](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md#probada-en-aws) si buscas infraestructura, o por [Alertas de seguridad](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md#probada-en-aws) si buscas seguridad. Las capturas están en la [galería](https://griffin-it-consulting.github.io/?lang=es#projects).

## Habilidades y dónde comprobarlas

| Área | Herramientas | Dónde verlo |
| --- | --- | --- |
| Infraestructura como código | Terraform, pruebas simuladas, revisión de planes | [Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/tree/main/terraform) |
| Contenedores | ECS Fargate, ECR, Application Load Balancer | [Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/tree/main/terraform) |
| Integración y seguridad del código | GitHub Actions, Checkov, Trivy, Gitleaks | [Flujos de DevSecOps](https://github.com/griffin-it-consulting/aws-devsecops-platform/tree/main/.github/workflows) |
| Seguridad en la nube | KMS, CloudTrail · IAM, WAF | [Módulos de Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation/tree/main/terraform/modules) · [DevSecOps](https://github.com/griffin-it-consulting/aws-devsecops-platform/tree/main/terraform) |
| Eventos y datos | Lambda, SQS, DynamoDB | [Canal de alertas](https://github.com/griffin-it-consulting/aws-cloud-security-platform/tree/main/terraform) |
| Programación y datos de costos | Python con pruebas automáticas, Athena | [FinOps](https://github.com/griffin-it-consulting/aws-intelligent-finops) |

## Cómo trabajo

- **Guardo la evidencia.** Cada prueba en AWS tiene un registro de lo que se probó y lo que no.
- **Muestro los fallos.** El canal de alertas [falló en su primer despliegue](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/VALIDATION.md#aws-test--2026-12-26). Las causas y las correcciones están documentadas.
- **Explico las decisiones.** Los [siete ejercicios](SOLUTIONS.es.md) muestran el razonamiento de cada proyecto y se ejecutan sin cuenta de AWS.

## Certificaciones

<p>
<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/certifications/aws-developer-associate.png" alt="" height="30" align="middle">&nbsp; AWS Certified Developer – Associate</a><br>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/certifications/comptia-security-plus.png" alt="" height="30" align="middle">&nbsp; CompTIA Security+ ce</a><br>
<a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/certifications/amd-rocm-associate.png" alt="" height="30" align="middle">&nbsp; AMD ROCm Certified Associate</a>
</p>

Cada enlace abre la credencial en Credly.

**Formación:** Técnico de Nivel Superior en Administración en la Nube, Instituto Profesional Providencia (Chile). Titulado con distinción.

## Contacto

¿Buscas a alguien para un puesto Cloud o AWS? Escríbeme por [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) o por [correo](mailto:emanuelgm1998@gmail.com).

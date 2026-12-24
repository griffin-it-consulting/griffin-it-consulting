# Dimensionar contenedores antes de desplegar

> Demostración propia con datos sintéticos. No es un proyecto de cliente.

## Problema
Desplegar sin saber cuánta capacidad queda reservada lleva a pagar de más o quedarse corto.

## Solución
Una configuración define red, servicios y escalamiento en Amazon ECS Fargate, y un informe muestra la capacidad antes de aprobar.

## Cómo funciona
```mermaid
flowchart LR
  A["Configuración"] --> B["Informe de capacidad"] --> C["Revisión"] --> D["Despliegue"]
```

## Resultado
Infraestructura probada localmente: 13 pruebas Python y 6 de Terraform aprobadas. Checkov muestra 6 hallazgos abiertos y falta un despliegue real.

[Ver el código](https://github.com/griffin-it-consulting/aws-container-platform) · [Volver al perfil](../README.es.md)

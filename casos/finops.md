# Saber cuánto cuesta un cambio antes de hacerlo

> Demostración propia con datos sintéticos. No es un proyecto de cliente.

## Problema
Un cambio de infraestructura se aprueba sin tener claro su costo ni en cuánto tiempo se recupera.

## Solución
Analizo archivos de Terraform, comparo escenarios de costo y propongo cambios revisables, sin conectarme a la cuenta AWS.

## Cómo funciona
```mermaid
flowchart LR
  A["Terraform"] --> B["Estimación de costos"] --> C["Comparación"] --> D["Propuesta revisable"]
```

## Resultado
Demo local con 47 pruebas de Python aprobadas. Falta validarla en una cuenta AWS real. El ahorro depende de cada caso y no está garantizado.

[Ver el código](https://github.com/griffin-it-consulting/aws-intelligent-finops) · [Volver al perfil](../README.es.md)

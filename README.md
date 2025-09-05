# Visualizador de Datos Médicos

Este proyecto visualiza y realiza cálculos a partir de datos de exámenes médicos usando matplotlib, seaborn y pandas.

## Descripción

El conjunto de datos contiene información sobre pacientes, incluyendo medidas corporales, resultados de análisis de sangre y opciones de estilo de vida. El proyecto explora la relación entre enfermedades cardiacas y diversas variables médicas.

## Características

- **Carga y preprocesamiento de datos**: Importa datos desde CSV y realiza limpieza
- **Cálculo de BMI**: Determina si los pacientes tienen sobrepeso
- **Normalización de datos**: Convierte valores a formato binario (0 = bueno, 1 = malo)
- **Visualización categórica**: Gráfico de barras para variables categóricas
- **Mapa de calor**: Matriz de correlación entre variables médicas

## Instalación

```bash
pip install -r requirements.txt
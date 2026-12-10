# Desafío I+D Multicloud con IA - Track A

Este proyecto se desarrolló como parte del desafío Track A - I+D Multicloud con IA. Su objetivo es crear un pipeline inteligente para recopilar y analizar los costes de entornos multicloud, aplicando un modelo predictivo.

## Objetivo
Construir un pipeline de ingesta, procesamiento y análisis de datos públicos de costes de la nube, con un modelo predictivo (regresión lineal).

## Requisitos
- Python 3.x
- pandas
- scikit-learn
- matplotlib
- seaborn
- jupyter

## Estructura del proyecto
- `/data`: datasets (en bruto y procesados)
- `/outputs`: archivos generados por el pipeline (gráfico y CSV)
- `/src`: código del pipeline
- `/notebooks`: notebook explicativo
- `README.md`

## Cómo ejecutarlo

1. Instala las dependencias:  
   `pip install -r requirements.txt`

2. Ejecuta el pipeline:  
   `python src/pipeline.py`

3. Consulta el gráfico generado:  
   `outputs/result_plot.png`

4. Notebook:  
   Ábrelo con Jupyter:  
   `jupyter notebook notebooks/pipeline_aws_pricing.ipynb`

## Entregables
- Código fuente comentado
- Notebook explicativo
- Gráfico de resultados
- CSV con los datos tratados

## Modelo predictivo
Regresión lineal para predecir el coste mensual en función del tipo de instancia, la región y el sistema operativo.

## Posibles mejoras
- Probar modelos más robustos, como Random Forest.
- Implementar validación cruzada.
- Crear un panel de visualización de los resultados.

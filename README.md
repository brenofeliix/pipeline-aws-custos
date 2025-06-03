# Desafio P&D Multicloud com IA - Trilha A

Este projeto foi desenvolvido como parte do desafio da Trilha A - P&D Multicloud com IA, visando a criação de um pipeline inteligente para coleta e análise de custos de ambientes multicloud, com aplicação de modelo preditivo.

## 📌 Objetivo
Construir um pipeline de ingestão, processamento e análise de dados públicos de custo de nuvem, com aplicação de modelo preditivo (Regressão Linear).

## 📦 Requisitos
- Python 3.x
- pandas
- scikit-learn
- matplotlib
- seaborn
- jupyter

## 📂 Estrutura do Projeto
- `/data`: datasets (bruto e processado)
- `/outputs`: arquivos gerados pelo pipeline (gráfico e CSV)
- `/src`: código do pipeline
- `/notebooks`: notebook explicativo
- `README.md`

## 🚀 Como Executar

1. Instale dependências:  
   `pip install -r requirements.txt`

2. Execute o pipeline:  
   `python src/pipeline.py`

3. Visualize o gráfico gerado:  
   `outputs/result_plot.png`

4. Notebook:  
   Abra com Jupyter:  
   `jupyter notebook notebooks/pipeline_aws_pricing.ipynb`

## ✅ Entrega
- Código-fonte comentado
- Notebook explicativo
- Gráfico de resultado
- CSV com dados tratados

## 📊 Modelo Preditivo
Regressão Linear para prever o custo mensal com base no tipo de instância, região e sistema operacional.

## 🚀 Possíveis melhorias
- Testar modelos mais robustos, como Random Forest.
- Implementar validação cruzada.
- Criar painel de visualização dos resultados.
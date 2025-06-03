import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# 1. Ingestão
def load_data(filepath):
    """
    Carrega o dataset a partir do caminho especificado.

    Parâmetros:
    filepath (str): caminho do arquivo .csv

    Retorno:
    DataFrame: dados carregados
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"O arquivo {filepath} não foi encontrado. Por favor, verifique se ele está na pasta correta.")
    return pd.read_csv(filepath)

# 2. Pré-processamento
def preprocess_data(df):
    """
    Realiza o pré-processamento dos dados: encoding das variáveis categóricas.

    Parâmetros:
    df (DataFrame): dados brutos

    Retorno:
    DataFrame: dados transformados
    """
    df_encoded = pd.get_dummies(df, columns=['InstanceType', 'Region', 'OperatingSystem'], drop_first=True)
    return df_encoded

# 3. Modelagem
def train_model(X_train, y_train):
    """
    Treina o modelo de regressão linear.

    Parâmetros:
    X_train (DataFrame): variáveis independentes
    y_train (Series): variável dependente

    Retorno:
    modelo treinado
    """
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

# 4. Avaliação
def evaluate_model(model, X_test, y_test, output_dir='outputs'):
    """
    Avalia o modelo, imprime métricas e salva gráfico.

    Parâmetros:
    model: modelo treinado
    X_test (DataFrame): dados de teste
    y_test (Series): valores reais
    output_dir (str): diretório para salvar o gráfico

    Retorno:
    y_pred (array): valores previstos
    """
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print(f"Mean Squared Error: {mse:.4f}")
    print(f"R2 Score: {r2:.4f}")

    # Geração do gráfico
    plt.figure(figsize=(8,6))
    # Scatter plot
    sns.scatterplot(x=y_test, y=y_pred, color='blue', s=70)
    # Linha de referência
    min_val = min(y_test.min(), y_pred.min())
    max_val = max(y_test.max(), y_pred.max())
    plt.plot([min_val, max_val], [min_val, max_val], 'r--', linewidth=2, label='Ideal')

    # Labels e título
    plt.xlabel("Actual Monthly Cost", fontsize=12)
    plt.ylabel("Predicted Monthly Cost", fontsize=12)
    plt.title("Actual vs Predicted Monthly Cost", fontsize=14)
    
    # Grid
    plt.grid(True, linestyle='--', alpha=0.7)

    # Legenda
    plt.legend()

    # Salvar o gráfico
    plt.savefig('outputs/result_plot.png', dpi=300)
    print("Gráfico salvo em: outputs/result_plot.png")
    plt.show()
    
    return y_pred

# 5. Pipeline principal
def run_pipeline():
    """
    Executa todo o pipeline: ingestão, processamento, modelagem, avaliação e exportação.
    """
    data_path = 'data/aws_pricing_raw.csv'
    output_dir = 'outputs'
    os.makedirs(output_dir, exist_ok=True)

    print("Iniciando o pipeline...")

    # Ingestão
    df = load_data(data_path)

    # Feature de custo mensal
    df['MonthlyCost'] = df['PricePerHour'] * df['UsageHoursPerMonth']

    # Pré-processamento
    df_clean = preprocess_data(df)

    # Separação de variáveis
    X = df_clean.drop(['PricePerHour', 'MonthlyCost'], axis=1)
    y = df_clean['MonthlyCost']

    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Modelagem
    model = train_model(X_train, y_train)

    # Avaliação
    evaluate_model(model, X_test, y_test, output_dir=output_dir)

    # Exportação
    output_csv = os.path.join(output_dir, 'aws_pricing_clean.csv')
    df_clean.to_csv(output_csv, index=False)
    print(f"Dados tratados salvos em: {output_csv}")

    print("Pipeline executado com sucesso.")

if __name__ == "__main__":
    run_pipeline()

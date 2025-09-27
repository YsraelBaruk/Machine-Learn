# Machine Learning with Crocodile Dataset

Este projeto contém implementações de algoritmos de aprendizado de máquina aplicados a diferentes datasets, incluindo um dataset personalizado de crocodilo e o dataset Wine do scikit-learn.

## 📋 Descrição do Projeto

O projeto é composto por duas análises principais:
1. **Análise de Regressão Linear** com dataset de crocodilo personalizado
2. **Classificação com Random Forest** usando o dataset Wine do scikit-learn

## 🗂️ Estrutura dos Arquivos

```
Datasets ML/
├── README.md                 # Este arquivo
├── main.py                   # Regressão linear com dataset de crocodilo
├── skit.py                   # Classificação com Random Forest (dataset Wine)
├── crocodile_dataset.csv     # Dataset personalizado com dados de crocodilos
├── Leitura do CSV.pdf        # Documentação sobre leitura de CSV
└── SkitLearn.pdf            # Documentação sobre Scikit-Learn
```

## 🐊 Dataset de Crocodilo

### Características do Dataset
O arquivo `crocodile_dataset.csv` contém **1002 observações** de crocodilos com as seguintes colunas:

- **Observation ID**: ID único da observação
- **Common Name**: Nome comum da espécie
- **Scientific Name**: Nome científico
- **Family**: Família taxonômica
- **Genus**: Gênero taxonônico
- **Observed Length (m)**: Comprimento observado em metros
- **Observed Weight (kg)**: Peso observado em quilogramas
- **Age Class**: Classe etária (Adult, Juvenile, Subadult)
- **Sex**: Sexo (Male, Female, Unknown)
- **Date of Observation**: Data da observação
- **Country/Region**: País/Região da observação
- **Habitat Type**: Tipo de habitat
- **Conservation Status**: Status de conservação
- **Observer Name**: Nome do observador
- **Notes**: Anotações adicionais

### Espécies Representadas
- Crocodilo de Morelet (*Crocodylus moreletii*)
- Crocodilo Americano (*Crocodylus acutus*)
- Crocodilo do Orinoco (*Crocodylus intermedius*)
- Crocodilo Mugger (*Crocodylus palustris*)
- Crocodilo Siamês (*Crocodylus siamensis*)
- Crocodilo Anão do Congo (*Osteolaemus osborni*)
- Crocodilo da África Ocidental (*Crocodylus suchus*)

## 🚀 Como Executar

### Pré-requisitos
```bash
pip install pandas scikit-learn
```

### 1. Análise de Regressão Linear (main.py)

Execute o script principal:
```bash
python main.py
```

**Funcionalidades:**
- Carrega o dataset de crocodilo
- Renomeia colunas para facilitar o uso
- Permite ao usuário escolher variáveis X e Y
- Treina um modelo de regressão linear
- Faz previsões baseadas em entrada do usuário

**Exemplo de uso:**
1. O programa mostra as colunas disponíveis
2. Digite a coluna X (ex: "length")
3. Digite a coluna Y (ex: "weight")
4. Digite um valor para fazer a previsão

### 2. Classificação com Random Forest (skit.py)

Execute a análise de classificação:
```bash
python skit.py
```

**Funcionalidades:**
- Carrega o dataset Wine (interno do scikit-learn)
- Divide os dados em treino (70%) e teste (30%)
- Treina um classificador Random Forest
- Avalia a acurácia do modelo

## 📊 Resultados Esperados

### Regressão Linear
- Permite explorar relações entre diferentes características dos crocodilos
- Útil para entender correlações entre comprimento, peso, idade, etc.
- Fornece previsões baseadas em modelos lineares

### Classificação Random Forest
- Classificação de tipos de vinho com alta precisão
- Demonstra técnicas de divisão de dados e avaliação de modelos
- Acurácia tipicamente superior a 90%

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **pandas**: Manipulação e análise de dados
- **scikit-learn**: Algoritmos de machine learning
  - LinearRegression: Regressão linear
  - RandomForestClassifier: Classificação por floresta aleatória
  - train_test_split: Divisão de dados
  - accuracy_score: Métrica de avaliação

## 📚 Conceitos de Machine Learning Demonstrados

### 1. Regressão Linear
- **Uso**: Previsão de valores contínuos
- **Exemplo**: Prever peso com base no comprimento do crocodilo
- **Métricas**: Pode ser expandido com R², MSE, etc.

### 2. Random Forest
- **Uso**: Classificação multiclasse
- **Exemplo**: Classificar tipos de vinho
- **Vantagens**: Resistente a overfitting, boa performance geral

### 3. Preparação de Dados
- Renomeação de colunas para melhor usabilidade
- Divisão treino/teste
- Seleção de features

## 🔄 Possíveis Expansões

1. **Análise Exploratória de Dados (EDA)**
   - Visualizações com matplotlib/seaborn
   - Estatísticas descritivas
   - Análise de correlação

2. **Modelos Adicionais**
   - Support Vector Machine (SVM)
   - K-Nearest Neighbors (KNN)
   - Neural Networks

3. **Métricas de Avaliação**
   - Matriz de confusão
   - Precision, Recall, F1-Score
   - Cross-validation

4. **Feature Engineering**
   - Criação de novas variáveis
   - Normalização/Padronização
   - Tratamento de valores ausentes

## 👥 Contribuições

Este projeto serve como base para aprendizado de machine learning. Sinta-se à vontade para:
- Adicionar novos algoritmos
- Melhorar a análise exploratória
- Implementar novas métricas de avaliação
- Criar visualizações

## 📄 Licença

Este projeto é destinado para fins educacionais e de aprendizado.

---

**Autor**: [Seu Nome]  
**Data**: Setembro 2025  
**Repositório**: Machine-Learn
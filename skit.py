from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Carregar o dataset Wine
wine = load_wine()
X, y = wine.data, wine.target

# 2. Dividir os dados em treino (70%) e teste (30%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=100
)

# 3. Criar e treinar o modelo Random Forest
clf = RandomForestClassifier(random_state=100)
clf.fit(X_train, y_train)

# 4. Fazer previsões com os dados de teste
y_pred = clf.predict(X_test)

# 5. Avaliar com acurácia
accuracia = accuracy_score(y_test, y_pred)
print(f"Acurácia: {accuracia:.2f}")
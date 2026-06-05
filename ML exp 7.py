from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score
iris = load_iris()
X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("Actual Values:")
print(y_test)
print("\nPredicted Values:")
print(y_pred)
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)
acc = accuracy_score(y_test, y_pred)
print("\nAccuracy:", acc * 100, "%")

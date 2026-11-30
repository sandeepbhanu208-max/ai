
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

# Toy dataset: Study hours and attendance
X = [
    [1, 40], [2, 45], [3, 50], [4, 55],
    [5, 60], [6, 65], [7, 70], [8, 75],
    [9, 80], [10, 85], [2, 40], [8, 90]
]

# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1]

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Create machine learning models
models = {
    "KNN": KNeighborsClassifier(n_neighbors=3),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Naive Bayes": GaussianNB()
}

print("MODEL ACCURACY COMPARISON")

# Train and evaluate each model
for name, model in models.items():
    model.fit(X_train, y_train)

    # Predict test results
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    print(name, "Accuracy:", round(accuracy * 100, 2), "%")

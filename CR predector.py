import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
data = {
    'Study_Hours': [2, 5, 1, 8, 6, 3, 7, 4, 9, 2],
    'Attendace': [40, 75, 30, 90, 80, 50, 85, 60, 95, 35],
    'Result': ['Fail', 'pass', 'Fail', 'pass', 'pass',
               'Fail', 'pass', 'Fail', 'pass', 'Fail']

}
df = pd.DataFrame(data)
print("Original Dataset:")
print(df)
print("\nMissing values:")
print(df.isnull().sum())
df = df.drop_duplicates()
df = df.dropna()
df['Result'] = df['Result'].map({'Fail': 0, 'pass': 1})
print("\nPreprocessed Datasrt:")
print(df)
x = df[['Study_Hours', 'Attendance']]
y = df['Result']
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.30, random_state=42, straitify=y

)
print("\nTraining Data:", len(x_train))
print("Testing Data:", len(x_test))
model = DecisionTreeClassifier(random_state=42)
model.fit(x_train, y_train)
y_pred = model.predict(x_test)
print("\nPredictions")
print(y_pred)

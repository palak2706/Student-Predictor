import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import joblib

# dataset load
df = pd.read_csv("student_data.csv")

# input features
x = df[[
    "Study_Hours",
    "Attendance",
    "Previous_Marks",
    "Assignment_Score"
]]

# target column
y = df["Final_Marks"]

# train test split
x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

# model create
model = LinearRegression()

# training
model.fit(x_train, y_train)

# prediction
y_pred = model.predict(x_test)

# accuracy
score = r2_score(y_test, y_pred)
accuracy = round(score * 100, 2)

print("Model Accuracy :", accuracy, "%")

with open("accuracy.txt", "w") as file:
    file.write(str(accuracy))
    
# save model
joblib.dump(model, "model.pkl")

print("Model Saved Successfully")